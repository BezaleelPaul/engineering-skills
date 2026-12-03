"""Tests for dag.py: order, makespan, critical path, cycles and validation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "dag.py"
spec = importlib.util.spec_from_file_location("dag", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def run(jobs_text, deps_text=""):
    jobs = mod.parse_jobs(jobs_text)
    return mod.plan(jobs, mod.parse_deps(deps_text, jobs))


class DagTests(unittest.TestCase):
    def test_chain_order(self):
        r = run("extract:5,transform:3,load:2",
                "transform<-extract,load<-transform")
        self.assertEqual(r["order"], ["extract", "transform", "load"])

    def test_chain_makespan(self):
        r = run("a:5,b:3,c:2", "b<-a,c<-b")
        self.assertEqual(r["makespan"], 10)

    def test_critical_path(self):
        r = run("a:5,b:3,c:4,d:2", "b<-a,c<-a,d<-b,d<-c")
        self.assertEqual(r["makespan"], 11)
        self.assertEqual(r["critical_path"], ["a", "c", "d"])

    def test_parallel_independent(self):
        r = run("a:5,b:3")
        self.assertEqual(r["makespan"], 5)
        self.assertEqual(sorted(r["order"]), ["a", "b"])

    def test_starts_respect_dependencies(self):
        r = run("a:5,b:3,c:2", "b<-a,c<-a")
        self.assertEqual(r["starts"]["a"], 0)
        self.assertEqual(r["starts"]["b"], 5)
        self.assertEqual(r["starts"]["c"], 5)
        self.assertEqual(r["makespan"], 8)

    def test_cycle_detected(self):
        with self.assertRaises(mod.DagError):
            run("a:1,b:1", "b<-a,a<-b")

    def test_unknown_dependency(self):
        with self.assertRaises(mod.DagError):
            mod.parse_deps("b<-x", {"a": 1, "b": 1})

    def test_duplicate_job(self):
        with self.assertRaises(mod.DagError):
            mod.parse_jobs("a:1,a:2")

    def test_validation(self):
        with self.assertRaises(mod.DagError):
            mod.parse_jobs("a")
        with self.assertRaises(mod.DagError):
            mod.parse_jobs("a:-1")
        with self.assertRaises(mod.DagError):
            mod.parse_deps("a-b", {"a": 1, "b": 1})


if __name__ == "__main__":
    unittest.main()
