# Example: a scan that finds four real problems

```python
# app/crypto.py
from Crypto.Cipher import AES
cipher = AES.new(key, AES.MODE_ECB)          # ECB

# app/auth.py
import random
reset_token = random.choice("abcdef0123456789")  # not a CSPRNG

# app/client.py
requests.get(url, verify=False)                  # TLS off

# app/legacy.py
hashlib.md5(payload).hexdigest()                 # weak hash
```

```sh
python3 tools/crypto_lint.py scan app/
# app/crypto.py:2: error: ecb-mode - ECB leaks plaintext structure; use AEAD
# app/auth.py:3: error: insecure-random - use `secrets` for tokens
# app/client.py:1: error: tls-verify-off - certificate verification disabled
# app/legacy.py:2: warning: weak-hash - MD5/SHA-1 are unsuitable for security
```

Fixes:

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import secrets
AESGCM(key).encrypt(secrets.token_bytes(12), plaintext, None)
reset_token = secrets.token_urlsafe(32)
requests.get(url, verify="/etc/ssl/certs/ca-bundle.crt")
hashlib.sha256(payload).hexdigest()
```

The scan does not prove the protocol is sound; it proves these four specific
mistakes are gone.
