# Procedure: add a kernel module path

1. List every resource the probe acquires.
2. Write the release map for each resource.
3. Generate the expected exit order; check it with `tools/module.py`.
4. For every failure point, list the prefix to unwind.
5. Check each call's context: sleeping allowed or not.
6. Copy and validate all user input.
7. Check the ABI surface: syscalls, ioctls, sysfs.
8. Test with lockdep, KASAN and fault injection.
9. Keep the oops trace and the change together.

**Acceptance:** every path unwinds, context documented, user input validated, ABI
unchanged.

**Stop:** the fix needs a cross-subsystem lock order change.

**Rollback:** keep the previous module; a kernel oops is not a rollback.
