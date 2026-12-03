"""Tests for rtl_lint.py: good RTL is clean, common defects are detected."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "rtl_lint.py"
spec = importlib.util.spec_from_file_location("rtl_lint", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

GOOD = """
module good(input logic clk, input logic rst_n, input logic a, output logic q);
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) q <= 1'b0;
    else q <= a;
  end
endmodule
"""

BLOCKING = """
module bad_blocking(input logic clk, input logic a, output logic q);
  always @(posedge clk) begin
    q = a;
  end
endmodule
"""

CASE_NO_DEFAULT = """
module bad_case(input logic clk, input logic [1:0] sel, output logic y);
  always @(posedge clk) begin
    case (sel)
      2'b00: y <= 1'b0;
      2'b01: y <= 1'b1;
    endcase
  end
endmodule
"""

COMB_LATCH = """
module bad_latch(input logic [1:0] sel, output logic y);
  always @(*) begin
    case (sel)
      2'b00: y = 1'b0;
    endcase
  end
endmodule
"""


class LintTests(unittest.TestCase):
    def test_good_rtl_is_clean(self):
        self.assertEqual(mod.lint_text(GOOD), [])

    def test_blocking_assignment_detected(self):
        findings = mod.lint_text(BLOCKING)
        self.assertTrue(any("blocking" in m for _, _, m in findings), findings)

    def test_missing_case_default_detected(self):
        findings = mod.lint_text(CASE_NO_DEFAULT)
        self.assertTrue(any("case without default" in m for _, _, m in findings), findings)

    def test_comb_latch_detected(self):
        findings = mod.lint_text(COMB_LATCH)
        self.assertTrue(any("latch" in m for _, _, m in findings), findings)

    def test_comments_do_not_trigger(self):
        commented = GOOD.replace("q <= a;", "q <= a; // q = a;")
        self.assertEqual(mod.lint_text(commented), [])


if __name__ == "__main__":
    unittest.main()
