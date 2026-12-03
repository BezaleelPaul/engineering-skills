# Procedure: make the suite able to fail

1. Scan for vacuous tests: `tools/testcheck.py scan tests`.
2. Delete or repair each one (add the assertion the test was pretending to make).
3. Replace `sleep` with condition polling or a fake clock.
4. Give every skip a reason and a ticket, or remove it.
5. Pick the most recent production bug; write a test that fails without the fix.
6. Run the suite twice, and in reverse order if the runner supports it.
7. Check the pyramid ratio; move assertions down a layer where possible.

**Acceptance:** zero vacuous tests, no unexplained skips, deterministic runs,
one new regression test.

**Stop:** a test needs production access or a destructive action — isolate and
mark it integration.

**Rollback:** revert the test change; never weaken an assertion to make CI pass.
