#!/usr/bin/env python3
"""Prepare FSH fixtures before the Publisher and show its results afterwards."""
import json
import shutil
import subprocess
import sys
from html import escape
from pathlib import Path
from uuid import uuid4
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build/profile-tests"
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
    # npm installs a .cmd launcher on Windows. Resolve it before changing cwd.
    sushi = shutil.which("sushi")
    if not sushi:
        sys.exit("SUSHI wurde im PATH nicht gefunden.")
    subprocess.run([sushi, "."], cwd=work, check=True)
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


def update_archive(archive, html):
    # Stage beside the original so replacement stays on the same filesystem.
    # Close all handles before replacing the file (required on Windows).
    entry = "site/" + PAGE
    staged = archive.with_name(f".{archive.name}.{uuid4().hex}.tmp")
    try:
        with ZipFile(archive) as source, ZipFile(staged, "w") as target:
            target.comment = source.comment
            original = source.getinfo(entry)
            for info in source.infolist():
                if info.filename != entry:
                    with source.open(info) as reader, target.open(info, "w") as writer:
                        shutil.copyfileobj(reader, writer)
            target.writestr(original, html.encode("utf-8"))
        staged.replace(archive)
    finally:
        staged.unlink(missing_ok=True)


def results(plan):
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
    archive = ROOT / "output/full-ig.zip"
    if archive.exists():
        update_archive(archive, html)
    page.write_bytes(html.encode("utf-8"))
    if failed:
        sys.exit("Fehlgeschlagene Profiltests: " + ", ".join(failed))


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("prepare", "results"):
        sys.exit("Usage: profile-tests.py prepare|results")
    plan = dict(cases(TESTS / "tests.json"))
    if sys.argv[1] == "prepare":
        # Keep failed builds available for inspection until the next run.
        if BUILD.exists():
            shutil.rmtree(BUILD)
        prepare(BUILD, plan)
        shutil.rmtree(BUILD)
    else:
        results(plan)
