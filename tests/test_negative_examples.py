import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import negative_example_utils as utils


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


if __name__ == "__main__":
    unittest.main()
