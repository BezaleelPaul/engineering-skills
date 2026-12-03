"""Tests for softmax.py: stability, cross-entropy and gradient correctness."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "softmax.py"
spec = importlib.util.spec_from_file_location("softmax", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SoftmaxTests(unittest.TestCase):
    def test_probabilities_sum_to_one(self):
        probs = mod.softmax([1.0, 2.0, 3.0])
        self.assertAlmostEqual(sum(probs), 1.0, places=12)

    def test_shift_invariance(self):
        a = mod.softmax([1.0, 2.0, 3.0])
        b = mod.softmax([101.0, 102.0, 103.0])
        for x, y in zip(a, b):
            self.assertAlmostEqual(x, y, places=12)

    def test_large_logits_do_not_overflow(self):
        probs = mod.softmax([1000.0, 1001.0])
        self.assertAlmostEqual(sum(probs), 1.0, places=12)
        self.assertTrue(all(math.isfinite(p) for p in probs))

    def test_order_preserved(self):
        probs = mod.softmax([0.0, 1.0, 2.0])
        self.assertLess(probs[0], probs[1])
        self.assertLess(probs[1], probs[2])

    def test_cross_entropy_of_uniform(self):
        probs = mod.softmax([0.0, 0.0])
        self.assertAlmostEqual(mod.cross_entropy(probs, 0), math.log(2), places=12)

    def test_confident_prediction_has_low_loss(self):
        probs = mod.softmax([10.0, 0.0])
        self.assertLess(mod.cross_entropy(probs, 0), 1e-3)

    def test_target_out_of_range(self):
        with self.assertRaises(mod.MathError):
            mod.cross_entropy([0.5, 0.5], 2)

    def test_empty_logits_rejected(self):
        with self.assertRaises(mod.MathError):
            mod.softmax([])

    def test_gradient_check_passes(self):
        for logits, target in ([[2.0, 1.0, 0.1], 0], [[0.0, 0.0], 1],
                               [[-3.0, 5.0, 2.0, 0.5], 3]):
            result = mod.gradcheck(logits, target)
            self.assertTrue(result["passed"], result["max_rel_diff"])

    def test_analytic_gradient_sums_to_zero(self):
        grads = mod.ce_grad([1.0, 2.0, 3.0], 1)
        self.assertAlmostEqual(sum(grads), 0.0, places=12)

    def test_parse_logits(self):
        self.assertEqual(mod.parse_logits("1, 2,3"), [1.0, 2.0, 3.0])
        with self.assertRaises(mod.MathError):
            mod.parse_logits("a,b")


if __name__ == "__main__":
    unittest.main()
