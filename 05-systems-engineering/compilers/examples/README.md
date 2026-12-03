# Example: unary minus and precedence

```sh
python3 tools/exprc.py compile --expr "-3+5*2"
# rpn      3 u- 5 2 * +
# bytecode PUSH 3 NEG PUSH 5 PUSH 2 MUL ADD
# result   7
```

Read the RPN left to right: push 3, negate, push 5, push 2, multiply, add. The
stack machine never needs to know about precedence — the order already encodes it.

## The same expression, parsed wrong

If the leading `-` were treated as binary subtraction, the token stream would be
ill-formed (`op -` with no left operand). If it were folded with the following
term, the result would be `-(3+5*2) = -13`. Both are wrong for the same text, and
both come from not tracking context.

## Left associativity

```sh
python3 tools/exprc.py compile --expr "8/2/2"
# rpn 8 2 / 2 /
```

Left to right, giving 2. A right-associative parser gives 8, and the difference
only shows up for subtraction and division — which is why the associativity table
is explicit rather than inferred.
