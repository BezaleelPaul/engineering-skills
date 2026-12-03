# Example: is the new checkpoint better?

```sh
python3 tools/eval.py success --successes 42 --trials 50
# success 0.840  95% CI [0.714, 0.917]  n=50

python3 tools/eval.py compare --a 30/50 --b 42/50
# A 0.600  B 0.840  difference +0.240 [+0.070, +0.410]
# separated
```

The difference interval excludes zero, so B is better at 95% confidence. Note the
phrase: *at this sample size*. With 20 trials each, the same rates would overlap.

## What the interval buys

| Result | Honest sentence |
|---|---|
| 42/50 vs 30/50 | B is better (CI excludes 0) |
| 26/50 vs 25/50 | no difference established |
| 9/10 vs 8/10 | promising, underpowered |

The third row is the common failure of robot-learning papers: a 90% versus 80%
claim from ten trials each. It is not a lie, but it is not evidence either.

## Failures matter more than the rate

Record what happens when the policy fails: does it drop the object, collide, or
stop? A 90% policy that fails by colliding is worse than an 80% policy that fails
by releasing. The rate alone cannot express that.
