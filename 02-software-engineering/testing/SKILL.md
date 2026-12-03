---
name: testing
description: Build a test suite that can actually fail - assertion quality, vacuous-test detection, test pyramid ratios, and flake control. Use when a suite is green but bugs ship, when reviewing tests that assert nothing, when deciding what to test next, or when CI is slow and flaky.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A test earns its place only if a plausible mistake makes it fail. This skill
measures that property directly and removes the tests that create confidence
without evidence.

Taxonomy subdomain: `se.testing` (prerequisite `se.design-patterns`).

# 2. Prerequisite knowledge

- Arrange / act / assert
- Unit vs integration vs end-to-end
- Assertions, fixtures, mocking
- What a failure message should tell you

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Write a unit test with a real assertion and a clear failure message |
| 2 Intermediate | Design a layered suite, detect vacuous/flaky tests, choose what not to test |
| 3 Advanced | Property-based, mutation and performance testing; risk-based test strategy |
| 4 Expert | New testing methods or tooling with measured defect detection |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/testcheck.py    vacuous tests, sleeps, skipped tests
tests/test_testcheck.py
```

For coverage use `coverage.py`; for mutation testing use `mutmut` or `cosmic-ray`.
Neither replaces the question "what mistake would this test catch?".

# 5. Engineering methodology

1. **Start from a failure mode**, not from a function: "if I swapped these two
   arguments, which test fails?"
2. **One behaviour per test**; the name states the behaviour, not the method.
3. **Assert the contract**, not the implementation. A refactor should not break
   tests unless behaviour changed.
4. **The pyramid is a budget**: many fast unit tests, fewer integration, a thin
   end-to-end layer.
5. **A flaky test is a defect** in the test or the system; quarantine, then fix.

# 6. Practical implementation procedures

1. Scan the suite for tests that cannot fail:

   ```sh
   python3 tools/testcheck.py scan tests
   # 42 test(s) in 7 file(s); 3 vacuous
   # tests/test_api.py:18: test_create -> no assertions: vacuous test
   ```

2. For each vacuous test, either add the missing assertion or delete the test.
3. Fix sleeps: replace with polling on a condition or a fake clock.
4. Skip markers need a reason and a ticket; otherwise delete.
5. Check the pyramid ratio; if end-to-end dominates, push assertions down.
6. Introduce one failure-mode test for the last production bug.
7. Run the suite twice to catch order dependence; run with `-p no:randomly` off
   to catch hidden ordering assumptions.

**Acceptance:** zero vacuous tests, zero unexplained skips, no sleeps in unit
tests, and a regression test for the most recent bug.

**Stop condition:** a test requires production data or a destructive action —
mark it integration and isolate the environment. **Rollback:** a deleted test is
recoverable from history; a lying test is not.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Suite green, bug ships | assertions don't cover the failure mode | write the test from the bug report |
| Test asserts a mock was called | implementation coupling | assert observable outcome |
| Test passes when the body is deleted | no assertion / assertion on setup | run the mutation check |
| CI flaky | sleeps, shared state, real clock | fakes, isolation, deterministic time |
| 1 test, 40 assertions | giant scenario | split by behaviour |
| Coverage 95%, confidence low | coverage measures execution, not checks | mutation testing on critical paths |

# 8. Real-world examples

A "test" that proves nothing:

```python
def test_create_user():
    user = create_user("a@b.c")
    assert user is not None
```

It survives deleting `create_user`'s body if the constructor still returns an
object. Replace it with the contract:

```python
def test_create_user_persists_email():
    user = create_user("a@b.c")
    assert repo.get(user.id).email == "a@b.c"
```

Now removing the write makes it fail. `testcheck.py` flags the first because it
has one weak assertion? No — it has an assertion, so the tool passes it. That is
the limit of static analysis: it finds *vacuous* tests, not *weak* ones. Mutation
testing catches the second class.

# 9. Safety and reliability considerations

- Never point integration tests at production data or shared infrastructure.
- A destructive test must run in a disposable environment with a hard guard.
- Quarantine flaky tests with an owner and a date; do not normalise retries.
- Do not delete a failing test to make CI green; fix the code or the test.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- The learner removes all vacuous tests and adds one regression test that fails
  on the reverted fix.
- A reviewer can run the suite twice and see identical results.

# 11. Sources and attribution

- Myers, *The Art of Software Testing* — the mindset of designing tests to find
  defects.
- Python `unittest` and `pytest` documentation — fixtures, assertions, markers.
- ESR taxonomy: `se.testing`, prerequisite `se.design-patterns`.

# 12. Competency requirements for progression

- **L1:** write one honest unit test per behaviour.
- **L2:** build a layered suite, eliminate vacuous/flaky tests.
- **L3:** property-based and mutation testing for critical paths.
- **L4:** contribute methods or tooling with measured detection rates.
