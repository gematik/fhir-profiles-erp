#!/usr/bin/env python3
"""Prepare FSH fixtures before the Publisher and show its results afterwards."""
import json
import shutil
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTS = ROOT / "tests/profiles"
PAGE = "de/negative-examples.html"


def cases(path):
    for profile in json.loads(path.read_text(encoding="utf-8"))["profiles"]:
        for test in profile["tests"]:
            yield (profile["url"], test["source"]), test


def prepare(work, plan):
    # Compile separately so invalid resources never enter the published package.
    shutil.copytree(ROOT / "input/fsh", work / "input/fsh")
    shutil.copytree(ROOT / "tests/fsh", work / "input/fsh/negative")
    shutil.copy(ROOT / "input/sushi-ignoreWarnings.txt", work / "input")
    shutil.copy(ROOT / "sushi-config.yaml", work)
    subprocess.run(["sushi", "."], cwd=work, check=True)
    resources = {}
    generated = work / "fsh-generated/resources"
    for _, name in plan:
        if Path(name).name != name or not name.endswith(".json"):
            raise ValueError(name)
        source = generated / name
        resources[name] = source.read_text(encoding="utf-8")
        shutil.copy(source, TESTS)
    subprocess.run([
        "java", "-cp", ROOT / "input-cache/publisher.jar", ROOT / "scripts/ProfileXml.java",
        *(generated / name for name in resources),
    ], check=True)
    for name, text in resources.items():
        xml = (generated / (name + ".xml")).read_text(encoding="utf-8")
        resources[name] = {"json": text, "xml": xml}
    data = ROOT / "input/data"
    data.mkdir(exist_ok=True)
    shutil.copy(TESTS / "tests.json", data / "profileTests.json")
    (data / "profileResources.json").write_text(json.dumps(resources), encoding="utf-8")


def results(work, plan):
    report = dict(cases(TESTS / "tests.out.json"))
    if not plan or report.keys() != plan.keys():
        sys.exit("Testplan und Publisher-Ergebnisse stimmen nicht überein.")
    page = ROOT / "output" / PAGE
    html = page.read_text(encoding="utf-8")
    failed = []
    for index, (key, test) in enumerate(plan.items()):
        result = report[key]
        passed = result["valid"] == test["valid"]
        if not passed:
            failed.append(key[1])
        errors = [
            issue.get("details", {}).get("text") or issue.get("diagnostics") or issue["code"]
            for issue in result["outcome"].get("issue", [])
            if issue["severity"] in ("error", "fatal")
        ]
        marker = f'<strong id="test-{index}">Ergebnis ausstehend</strong>'
        issues = f'<div id="issues-{index}"></div>'
        if html.count(marker) != 1 or html.count(issues) != 1:
            sys.exit(f"Fehlender Ergebnisplatzhalter für {key[1]}")
        status = "Bestanden" if passed else "Fehlgeschlagen"
        messages = "".join(f"<li>{escape(text)}</li>" for text in errors)
        details = f"<p>Gemeldete Fehler</p><ul>{messages}</ul>" if errors else "<p>Keine Fehler gemeldet.</p>"
        html = html.replace(marker, f"<strong>{status}</strong>").replace(issues, details)
    page.write_text(html, encoding="utf-8")
    archive = ROOT / "output/full-ig.zip"
    if archive.exists():
        target = work / "site" / PAGE
        target.parent.mkdir(parents=True)
        shutil.copy(page, target)
        subprocess.run(["zip", "-q", archive, "site/" + PAGE], cwd=work, check=True)
    if failed:
        sys.exit("Fehlgeschlagene Profiltests: " + ", ".join(failed))


if __name__ == "__main__":
    commands = {"prepare": prepare, "results": results}
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        sys.exit("Usage: profile-tests.py prepare|results")
    with tempfile.TemporaryDirectory() as directory:
        commands[sys.argv[1]](Path(directory), dict(cases(TESTS / "tests.json")))
