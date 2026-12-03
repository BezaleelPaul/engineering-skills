# Example: a test that cannot fail

```python
# tests/test_users.py
def test_create_user():
    user = create_user("a@b.c")
    assert user is not None
```

```sh
python3 tools/testcheck.py scan tests
# 1 test(s) in 1 file(s); 0 vacuous
```

The scanner passes it: there *is* an assertion. The assertion is just too weak —
`create_user` could return an empty object and the test stays green. This is the
limit of static analysis, and the reason the procedure also asks for mutation.

Strengthen it to the contract:

```python
def test_create_user_persists_email():
    user = create_user("a@b.c")
    stored = repo.get(user.id)
    assert stored.email == "a@b.c"
```

Now deleting the write inside `create_user` fails the test.

## A genuinely vacuous test

```python
def test_imports():
    import billing  # no assertion at all
```

```sh
python3 tools/testcheck.py scan tests
# 2 test(s) in 1 file(s); 1 vacuous
# tests/test_users.py:14: test_imports -> no assertions: vacuous test
```

Delete it or assert something real (e.g. the public symbol exists).
