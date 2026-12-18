#!/usr/bin/env python3
import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

from negative_example_utils import (
    classify_example,
    extract_targeted_constraint,
)


FHIR_NS = {"fhir": "http://hl7.org/fhir"}
CONSTRAINT_TEXT_RE = re.compile(
    r"(?:Constraint failed:\s*([A-Za-z][A-Za-z0-9_.-]*)|"
    r"invariant\s+([A-Za-z][A-Za-z0-9_.-]*))",
    re.IGNORECASE,
)


def extract_constraint_key(text):
    if not text:
        return None
    match = CONSTRAINT_TEXT_RE.search(text)
    if match:
        return match.group(1) or match.group(2)
    return None


def issue_severity(issue):
    sev = issue.find("fhir:severity", FHIR_NS)
    if sev is None:
        return None
    return sev.attrib.get("value", "").lower()


def issue_text(issue):
    for details in issue.findall("fhir:details", FHIR_NS):
        text = details.find("fhir:text", FHIR_NS)
        if text is not None:
            return text.attrib.get("value", "")
    return ""


def operationoutcome_filename(outcome):
    for ext in outcome.findall("fhir:extension", FHIR_NS):
        if ext.attrib.get("url") == "http://hl7.org/fhir/StructureDefinition/operationoutcome-file":
            value = ext.find("fhir:valueString", FHIR_NS)
            if value is not None:
                return value.attrib.get("value")
    for expr in outcome.findall("fhir:expression", FHIR_NS):
        value = expr.attrib.get("value", "")
        if "/" in value:
            return value
    return None


def parse_qa_xml(path):
    issues = []
    root = ET.parse(path).getroot()
    for outcome in root.findall(".//fhir:OperationOutcome", FHIR_NS):
        filename = operationoutcome_filename(outcome)
        for issue in outcome.findall("fhir:issue", FHIR_NS):
            severity = issue_severity(issue)
            if severity:
                issues.append({"filename": filename, "severity": severity,
                               "text": issue_text(issue)})
    return issues


def read_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def parse_validation_json(path):
    data = read_json(path)
    issues = []

    def walk(node):
        if isinstance(node, list):
            for item in node:
                walk(item)
        elif isinstance(node, dict):
            resource = node.get("resource")
            filename = (node.get("fileName") or node.get("filename") or node.get("file")
                        or node.get("location"))
            if isinstance(resource, dict) and resource.get("resourceType") == "OperationOutcome":
                filename = filename or resource.get("id")
                for issue in resource.get("issue", []):
                    severity = str(issue.get("severity", "")).lower()
                    details = issue.get("details") or {}
                    text = details.get("text", "") if isinstance(details, dict) else str(details)
                    issues.append({"filename": filename, "severity": severity, "text": text})
            nested = node.get("issue")
            if isinstance(nested, list) and "severity" in node:
                severity = str(node.get("severity", "")).lower()
                details = node.get("details") or {}
                text = details.get("text", "") if isinstance(details, dict) else str(details)
                issues.append({"filename": filename, "severity": severity, "text": text})
            for key, value in node.items():
                if key not in ("issue",):
                    walk(value)

    walk(data)
    return issues


def load_error_constraints(resources_dir):
    constraints = {}
    for filename in os.listdir(resources_dir):
        if not (filename.startswith("StructureDefinition-") and filename.endswith(".json")):
            continue
        try:
            sd = read_json(os.path.join(resources_dir, filename))
        except (OSError, json.JSONDecodeError):
            continue
        sd_name = sd.get("name", "")
        sd_type = sd.get("type", "")
        for element in sd.get("differential", {}).get("element", []):
            for constraint in element.get("constraint", []) or []:
                if str(constraint.get("severity", "")).lower() == "error":
                    key = constraint.get("key")
                    if key:
                        constraints.setdefault(key, {"profiles": set(), "resource_types": set()})
                        constraints[key]["profiles"].add(sd_name)
                        constraints[key]["resource_types"].add(sd_type)
    return constraints


def main():
    parser = argparse.ArgumentParser(description="Prueft negative FHIR-Beispiele gegen QA-Artefakte")
    parser.add_argument("--resources", default="fsh-generated/resources")
    parser.add_argument("--qa", default="output/qa.xml")
    parser.add_argument("--validation-json")
    args = parser.parse_args()

    if not os.path.isdir(args.resources):
        print(f"FEHLER: Ressourcen-Verzeichnis fehlt: {args.resources}", file=sys.stderr)
        return 2

    qa_exists = os.path.isfile(args.qa)
    validation_exists = args.validation_json and os.path.isfile(args.validation_json)
    if not qa_exists and not validation_exists:
        print("FEHLER: Kein QA-Artefakt gefunden (output/qa.xml oder --validation-json).",
              file=sys.stderr)
        return 2

    issues = []
    if qa_exists:
        try:
            issues.extend(parse_qa_xml(args.qa))
        except (OSError, ET.ParseError) as exc:
            print(f"FEHLER: QA-Artefakt ist unlesbar: {args.qa}: {exc}", file=sys.stderr)
            return 2
    if validation_exists:
        try:
            issues.extend(parse_validation_json(args.validation_json))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"FEHLER: Validation-Artefakt ist unlesbar: {args.validation_json}: {exc}",
                  file=sys.stderr)
            return 2

    errors_by_file = {}
    unexpected = set()
    for issue in issues:
        if issue["severity"] != "error":
            continue
        filename = issue["filename"]
        if filename:
            base = os.path.basename(filename)
            errors_by_file.setdefault(base, set()).add(extract_constraint_key(issue["text"]))
            category, _ = classify_example(base)
            if category == "regular":
                unexpected.add(filename)

    missing_targeted_errors = []
    for filename in os.listdir(args.resources):
        if not filename.endswith(".json"):
            continue
        targeted = extract_targeted_constraint(filename)
        if targeted:
            observed = errors_by_file.get(filename, set())
            if targeted["key"] not in observed:
                missing_targeted_errors.append((filename, targeted["key"], sorted(k for k in observed if k)))

    missing_general_errors = []
    for filename in os.listdir(args.resources):
        if not filename.endswith(".json"):
            continue
        category, _ = classify_example(filename)
        if category == "invalid-general" and filename not in errors_by_file:
            missing_general_errors.append(filename)

    constraints = load_error_constraints(args.resources)
    missing_examples = []
    for key in sorted(constraints):
        found = any(
            extract_targeted_constraint(filename)
            and extract_targeted_constraint(filename)["key"] == key
            for filename in os.listdir(args.resources)
            if filename.endswith(".json")
        )
        if not found:
            missing_examples.append(key)

    error_count = sum(1 for issue in issues if issue["severity"] == "error")
    print(f"== Negative Example QA ==")
    print(f"{error_count} Error-Issues in QA-Artefakten")
    if missing_targeted_errors:
        print(f"{len(missing_targeted_errors)} gezielte Negativbeispiele ohne erwarteten Error:")
        for filename, key, observed in sorted(missing_targeted_errors):
            print(f"- {filename}: erwartet {key}, beobachtet {', '.join(observed) or '<keinen Key>'}")
    if missing_general_errors:
        print(f"{len(missing_general_errors)} allgemeine Negativbeispiele ohne Error:")
        for filename in sorted(missing_general_errors):
            print(f"- {filename}")
    if unexpected:
        print(f"{len(unexpected)} unerwartete Errors in regulären Beispielen:")
        for filename in sorted(unexpected):
            print(f"- {filename}")
    if missing_examples:
        print(f"{len(missing_examples)} Error-Constraints ohne Negativbeispiel:")
        for key in missing_examples:
            print(f"- {key}")

    failed = bool(missing_targeted_errors or missing_general_errors or unexpected or missing_examples)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
