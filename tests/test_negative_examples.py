import os
import sys
import unittest
import importlib.util
import tempfile
import subprocess

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import negative_example_utils as utils

spec = importlib.util.spec_from_file_location(
    "check_negative_examples",
    os.path.join(os.path.dirname(__file__), "..", "scripts", "check-negative-examples.py"),
)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class NegativeExampleUtilsTest(unittest.TestCase):
    def test_canonical_targeted_name(self):
        filename = "MedicationDispense-INV-C-workflow-abgabeDatumsFormat-MedicationDispense-01-of-02.json"
        category, target = utils.classify_example(filename)
        self.assertEqual(category, "invalid-targeted")
        self.assertEqual(target["key"], "workflow-abgabeDatumsFormat")
        self.assertEqual(target["resource_type"], "MedicationDispense")
        self.assertFalse(utils.is_regular_example(filename))

    def test_short_resource_type_suffix_is_not_part_of_key(self):
        examples = (
            ("MedicationDispense-INV-C-DosageDoseValueNotNegative-Dispense.json",
             "DosageDoseValueNotNegative", "MedicationDispense"),
            ("MedicationDispense-INV-C-TimingBoundsDurationPositive-Request.json",
             "TimingBoundsDurationPositive", "MedicationRequest"),
        )
        for filename, expected_key, expected_type in examples:
            with self.subTest(filename=filename):
                target = utils.extract_targeted_constraint(filename)
                self.assertEqual(target["key"], expected_key)
                self.assertEqual(target["resource_type"], expected_type)

    def test_legacy_names(self):
        for filename in (
            "INVALID-Communication-DispenseRequest.json",
            "Invalid-MedicationDispense.json",
            "MedicationDispense-INV-MissingName.json",
        ):
            with self.subTest(filename=filename):
                self.assertTrue(utils.is_negative_example(filename))

    def test_warning_and_unsupported_are_separate(self):
        self.assertEqual(utils.classify_example("Warning-workflow-key-Task.json")[0], "warning")
        self.assertEqual(utils.classify_example("Task-Unsupported-Feature.json")[0], "unsupported")
        self.assertTrue(utils.is_regular_example("Task-Example-Regular.json"))

    def test_false_positive_name_not_negative(self):
        self.assertTrue(utils.is_regular_example("Communication-Example-Invalidierungskonzept.json"))

    def test_constraint_key_extraction(self):
        self.assertEqual(
            checker.extract_constraint_key("Constraint failed: workflow-abgabeDatumsFormat: Falsch"),
            "workflow-abgabeDatumsFormat",
        )

    def test_missing_qa_artifact_exit_code(self):
        with tempfile.TemporaryDirectory() as resources:
            os.mkdir(os.path.join(resources, "resources"))
            result = subprocess.run(
                [
                    sys.executable,
                    os.path.join(os.path.dirname(__file__), "..", "scripts", "check-negative-examples.py"),
                    "--resources",
                    os.path.join(resources, "resources"),
                    "--qa",
                    os.path.join(resources, "missing.xml"),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 2)

    def test_qa_xml_with_missing_and_unexpected_errors(self):
        with tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False) as qa:
            qa.write(
                '<?xml version="1.0"?><Bundle xmlns="http://hl7.org/fhir">'
                '<entry><resource><OperationOutcome>'
                '<extension url="http://hl7.org/fhir/StructureDefinition/operationoutcome-file">'
                '<valueString value="fsh-generated/resources/Task-Regular.json"/></extension>'
                '<issue><severity value="error"/><details><text value="Constraint failed: unexpected-key: Falsch"/></details></issue>'
                "</OperationOutcome></resource></entry></Bundle>"
            )
            qa_path = qa.name
        try:
            issues = checker.parse_qa_xml(qa_path)
            self.assertEqual(checker.extract_constraint_key(issues[0]["text"]), "unexpected-key")
            self.assertEqual(issues[0]["severity"], "error")
        finally:
            os.unlink(qa_path)


if __name__ == "__main__":
    unittest.main()
