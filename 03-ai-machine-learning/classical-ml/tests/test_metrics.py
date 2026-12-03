"""Tests for metrics.py: known values, undefined ratios and edge cases."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "metrics.py"
spec = importlib.util.spec_from_file_location("metrics", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class MetricTests(unittest.TestCase):
    def test_known_confusion_matrix(self):
        r = mod.report(tp=40, fp=10, fn=5, tn=45)
        self.assertAlmostEqual(r["precision"], 0.8)
        self.assertAlmostEqual(r["recall"], 40 / 45)
        self.assertAlmostEqual(r["specificity"], 45 / 55)
        self.assertAlmostEqual(r["accuracy"], 85 / 100)
        self.assertAlmostEqual(r["f1"], 2 * 0.8 * (40 / 45) / (0.8 + 40 / 45))

    def test_perfect_classifier(self):
        r = mod.report(10, 0, 0, 10)
        self.assertEqual(r["precision"], 1.0)
        self.assertEqual(r["recall"], 1.0)
        self.assertEqual(r["mcc"], 1.0)
        self.assertEqual(r["f1"], 1.0)

    def test_inverted_classifier_has_negative_mcc(self):
        r = mod.report(0, 10, 10, 0)
        self.assertEqual(r["mcc"], -1.0)
        self.assertEqual(r["accuracy"], 0.0)

    def test_no_predicted_positives(self):
        r = mod.report(0, 0, 5, 5)
        self.assertIsNone(r["precision"])
        self.assertEqual(r["recall"], 0.0)
        self.assertIsNone(r["f1"])

    def test_no_negative_examples_makes_specificity_undefined(self):
        r = mod.report(5, 0, 0, 0)   # only a positive class exists
        self.assertIsNone(r["specificity"])
        self.assertIsNone(r["mcc"])

    def test_zero_true_negatives_is_zero_not_undefined(self):
        r = mod.report(5, 5, 0, 0)   # negatives exist, all misclassified
        self.assertEqual(r["specificity"], 0.0)
        self.assertIsNone(r["mcc"])

    def test_empty_matrix_rejected(self):
        with self.assertRaises(mod.MetricError):
            mod.report(0, 0, 0, 0)

    def test_negative_counts_rejected(self):
        with self.assertRaises(mod.MetricError):
            mod.report(-1, 0, 0, 1)

    def test_mcc_range(self):
        for tp, fp, fn, tn in ((1, 1, 1, 1), (7, 2, 3, 8), (20, 0, 1, 30)):
            mcc = mod.report(tp, fp, fn, tn)["mcc"]
            self.assertGreaterEqual(mcc, -1.0)
            self.assertLessEqual(mcc, 1.0)

    def test_balanced_accuracy_handles_imbalance(self):
        rare = mod.report(1, 0, 9, 90)
        self.assertAlmostEqual(rare["accuracy"], 0.91)
        self.assertAlmostEqual(rare["balanced_accuracy"], 0.55)


if __name__ == "__main__":
    unittest.main()
