# Example: secret found, rotated, prevented

```sh
python3 tools/secrets_scan.py scan .
# src/config.py:12: generic-secret - hard-coded secret-looking value
# deploy/key.pem:1: private-key - private key material committed
# 2 finding(s), exit 1
```

Steps, in order:

1. **Rotate** the API key and revoke the certificate — history, forks and CI logs
   already contain them.
2. Remove the files and add them to `.gitignore`.
3. Load from the environment or a secret manager at startup.
4. Add the scan to CI so the next one fails the build.

## Authorisation, the other half

```python
# route-level auth only: any logged-in user can read any order
@app.get("/orders/{order_id}")
def get_order(order_id, user=Depends(current_user)):
    return db.orders.get(order_id)
```

```python
# object-level check
@app.get("/orders/{order_id}")
def get_order(order_id, user=Depends(current_user)):
    order = db.orders.get(order_id)
    if order is None or order.owner_id != user.id:
        raise HTTPException(404)
    return order
```

The 404 is deliberate: it does not confirm that someone else's order exists.
