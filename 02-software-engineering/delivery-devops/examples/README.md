# Example: lint a workflow before trusting it

```yaml
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pytest -q
      - run: kubectl apply -f k8s/
        env:
          API_TOKEN: abcdef123456
```

```sh
python3 tools/pipeline_lint.py ci.yml --strict
# errors=1 warnings=3
#   warning jobs.test             no timeout-minutes: a hung job can block the queue
#   warning jobs.test.steps[0]    action not pinned to a SHA: actions/checkout@v4
#   error   jobs.test.steps[2].env.API_TOKEN  plaintext secret in workflow env
#   warning jobs.test.steps[2]    deploy step without a protected environment
# exit 1
```

Fixed:

```yaml
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608
      - run: pytest -q
  deploy:
    needs: test
    runs-on: ubuntu-latest
    timeout-minutes: 10
    environment: production
    steps:
      - run: kubectl apply -f k8s/
        env:
          API_TOKEN: ${{ secrets.API_TOKEN }}
```

`--strict` now exits 0, and the deploy requires the protected environment.
