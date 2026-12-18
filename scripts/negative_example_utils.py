import re
import os


TARGET_RESOURCE_TYPES = {
    "communication": "Communication",
    "medicationdispense": "MedicationDispense",
    "dispense": "MedicationDispense",
    "medicationrequest": "MedicationRequest",
    "request": "MedicationRequest",
    "medicationstatement": "MedicationStatement",
    "statement": "MedicationStatement",
    "medication": "Medication",
    "task": "Task",
    "bundle": "Bundle",
    "auditevent": "AuditEvent",
    "device": "Device",
    "composition": "Composition",
    "binary": "Binary",
    "parameters": "Parameters",
    "operationdefinition": "OperationDefinition",
    "md": "MedicationDispense",
    "mr": "MedicationRequest",
    "ms": "MedicationStatement",
}

TARGET_RESOURCE_TYPE_RE = re.compile(
    r"-(Communication|MedicationDispense|MedicationRequest|MedicationStatement|Medication|"
    r"Task|Bundle|AuditEvent|Device|Composition|Binary|Parameters|OperationDefinition|"
    r"Dispense|Request|Statement|MD|MR|MS)$",
    re.IGNORECASE,
)

LEGACY_INVALID_MARKERS = ("INVALID-", "INVALID_", "Invalid-", "Invalid_", "-INV-", "-INV-C")
LEGACY_UNSUPPORTED_MARKERS = ("unsupported-", "unsupported_", "-unsupported-", "_unsupported")
LEGACY_WARNING_MARKERS = ("warning-", "warning_", "-w-", "-warning-", "w-", "W-")


def basename(filename):
    return os.path.basename(str(filename))


def natural_sort_key(filename):
    return tuple(int(p) if p.isdigit() else p.lower()
                 for p in re.split(r"(\d+)", basename(filename)))


def extract_targeted_constraint(filename):
    name = basename(filename)
    if name.lower().endswith(".json"):
        name = name[:-5]

    marker = re.search(r"(?:^|-)INV-C-", name, re.IGNORECASE)
    if not marker:
        return None

    payload = name[marker.end():]
    index = total = None
    numbering = re.search(r"-(\d+)-of-(\d+)$", payload, re.IGNORECASE)
    if numbering:
        index, total = int(numbering.group(1)), int(numbering.group(2))
        payload = payload[:numbering.start()]

    resource_type = None
    type_match = TARGET_RESOURCE_TYPE_RE.search(payload)
    if type_match:
        type_token = type_match.group(1)
        resource_type = TARGET_RESOURCE_TYPES[type_token.lower()]
        payload = payload[:type_match.start()]

    if not payload:
        return None
    return {
        "key": payload,
        "resource_type": resource_type or extract_resource_type(name),
        "index": index,
        "total": total,
    }


def extract_resource_type(filename):
    match = re.match(
        r"(Communication|MedicationDispense|Medication|Task|Bundle|AuditEvent|Device|Composition|Binary|Parameters|OperationDefinition)-",
        basename(filename),
        re.IGNORECASE,
    )
    return match.group(1) if match else None


def classify_example(filename):
    name = basename(filename)
    lower = name.lower()

    targeted = extract_targeted_constraint(name)
    if targeted:
        return "invalid-targeted", targeted

    if lower.startswith("w-") or lower.startswith("warning-") or any(
        marker.lower() in lower for marker in LEGACY_WARNING_MARKERS
    ):
        return "warning", None

    if lower.startswith("unsupported-") or lower.startswith("unsupported_") or any(
        marker.lower() in lower for marker in LEGACY_UNSUPPORTED_MARKERS
    ):
        return "unsupported", None

    if lower.startswith("invalid-") or lower.startswith("invalid_") or lower.startswith("inv-"):
        return "invalid-general", None

    if any(marker in name for marker in LEGACY_INVALID_MARKERS):
        return "invalid-general", None

    return "regular", None


def is_negative_example(filename):
    category, _ = classify_example(filename)
    return category.startswith("invalid")


def is_regular_example(filename):
    return classify_example(filename)[0] == "regular"
