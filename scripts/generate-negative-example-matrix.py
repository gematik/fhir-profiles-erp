#!/usr/bin/env python3
import json
import os
import sys

from negative_example_utils import (
    extract_targeted_constraint,
    natural_sort_key,
)


def load_constraints(resources_dir):
    constraints = {}
    for filename in os.listdir(resources_dir):
        if not (filename.startswith("StructureDefinition-") and filename.endswith(".json")):
            continue
        try:
            with open(os.path.join(resources_dir, filename), "r", encoding="utf-8") as handle:
                sd = json.load(handle)
        except (OSError, json.JSONDecodeError):
            continue
        profile = sd.get("name", "")
        resource_type = sd.get("type", "")
        for element in sd.get("differential", {}).get("element", []):
            for constraint in element.get("constraint", []) or []:
                key = constraint.get("key")
                severity = constraint.get("severity", "error")
                if key:
                    entry = constraints.setdefault(key, {
                        "severity": severity,
                        "profiles": set(),
                        "resource_types": set(),
                        "examples": [],
                    })
                    entry["severity"] = severity
                    entry["profiles"].add(profile)
                    entry["resource_types"].add(resource_type)
    return constraints


def main():
    if len(sys.argv) != 3:
        print("Usage: python3 scripts/generate-negative-example-matrix.py "
              "<resources_dir> <output_dir>", file=sys.stderr)
        return 2

    resources_dir, output_dir = sys.argv[1:]
    if not os.path.isdir(resources_dir):
        print(f"FEHLER: Ressourcen-Verzeichnis fehlt: {resources_dir}", file=sys.stderr)
        return 2

    constraints = load_constraints(resources_dir)
    for filename in os.listdir(resources_dir):
        if not filename.endswith(".json"):
            continue
        target = extract_targeted_constraint(filename)
        if target and target["key"] in constraints:
            constraints[target["key"]]["examples"].append(filename)

    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, "negative-example-matrix.md")
    lines = [
        "# Negative Beispiele und Constraint-Abdeckung",
        "",
        "| Constraint-Key | Severity | Profile | Ressourcentyp | Beispiele |",
        "| --- | --- | --- | --- | --- |",
    ]

    missing = []
    for key in sorted(constraints):
        entry = constraints[key]
        examples = sorted(entry["examples"], key=natural_sort_key)
        if entry["severity"] == "error" and not examples:
            missing.append(key)
        if examples:
            links = "<br>".join(
                f"[{os.path.splitext(example)[0]}](../../fsh-generated/resources/{example})"
                for example in examples
            )
        else:
            links = "_keine_"
        lines.append(
            f"| `{key}` | `{entry['severity']}` | "
            f"{'<br>'.join(sorted(entry['profiles']))} | "
            f"{'<br>'.join(sorted(entry['resource_types']))} | {links} |"
        )

    with open(output_file, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")

    print(f"Matrix geschrieben: {output_file}")
    if missing:
        print("FEHLER: Fehlende Error-Negativbeispiele:", file=sys.stderr)
        for key in missing:
            print(f"- {key}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
