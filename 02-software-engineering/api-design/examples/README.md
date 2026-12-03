# Example: lint a spec before writing code

```json
{
  "openapi": "3.0.3",
  "info": {"title": "Orders"},
  "paths": {
    "/orders": {
      "get": {
        "parameters": [
          {"name": "cursor", "in": "query"},
          {"name": "cursor", "in": "query"}
        ],
        "responses": {"200": {"description": "ok"}}
      }
    }
  }
}
```

```sh
python3 tools/api_lint.py spec.json --strict
# errors=2 warnings=4
#   error info            missing API version
#   error GET /orders     duplicate parameter 'cursor' in 'query'
#   warning GET /orders   no 4xx/default error response
#   warning GET /orders   no security scheme declared
```

Minimum fixes: `info.version`, one `cursor` parameter, an error response, a
security scheme, and a summary. The spec is now implementable, and the duplicate
parameter is caught before it becomes a confusing runtime behaviour.

## After

```sh
python3 tools/api_lint.py spec.json --strict
# errors=0 warnings=0
# exit 0
```
