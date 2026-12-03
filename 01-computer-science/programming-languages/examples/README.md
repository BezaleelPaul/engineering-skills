# Example: precedence, associativity and scope

```sh
python3 tools/mini.py eval "1 + 2 * 3"
# 7

python3 tools/mini.py eval "(1 + 2) * 3"
# 9

python3 tools/mini.py eval "8 / 4 / 2"
# 1

python3 tools/mini.py eval "let x = 4 in x * x"
# 16
```

The AST for the first case:

```sh
python3 tools/mini.py ast "1 + 2 * 3"
# {"type":"bin","op":"+","left":{"type":"num","value":1.0},
#  "right":{"type":"bin","op":"*","left":{"type":"num","value":2.0},
#           "right":{"type":"num","value":3.0}}}
```

`+` at the root, `*` on the right: precedence is a property of the tree, not of a
special case in the evaluator.

## Errors are different results

```sh
python3 tools/mini.py eval "1 / 0"     # error: division by zero
python3 tools/mini.py eval "y + 1"     # error: unknown variable 'y'
python3 tools/mini.py eval "1 +"       # error: unexpected end of expression
```

Three distinct classes, three distinct messages. A single "parse error" would
erase the information a user needs.
