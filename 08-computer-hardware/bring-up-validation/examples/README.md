# Example: coverage is a purchasing decision

```sh
python3 tools/bringup.py coverage --stages "0.5:10,0.8:20,0.9:30"
# coverage 99.00%  escape 1.00%  time 60 min
```

Three stages cover 99% of the modelled faults in an hour. The stages are not
independent in reality, but the product rule is a useful estimate and, more
importantly, a way to price the plan.

```sh
python3 tools/bringup.py residual --units 10000 --defect-rate 0.01 \
  --coverage 0.99
# residual 1.00 units  (100 DPPM)
```

At a 1% defect rate, 10,000 units leave about one escape. Drop coverage to 95% and
five escape. The difference is five field returns, five RMAs and the reputation
cost — which is usually more than the extra test minute.

```sh
python3 tools/bringup.py dppm --escapes 2 --units 1000000
# 2.00 DPPM
```

Two escapes per million is a comparable number across lines and suppliers, unlike
"we test a lot".
