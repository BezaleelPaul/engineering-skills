# Example: greedy is not optimal

```sh
python3 tools/or.py assign --cost "9,2,7;6,4,3;5,8,1"
# total cost 9
# row 1 -> column 2
# row 2 -> column 1
# row 3 -> column 3
```

Greedy from row 1 picks column 2 (cost 2), then row 2 picks column 1 (6), leaving
column 3 for row 3 (1) — total 9. That happens to be optimal here, but a different
order gives 12: row 1 → 2, row 2 → 3, row 3 → 1 is 2 + 3 + 5 = 10; the greedy that
takes the global cheapest pair first can do worse. Enumeration settles it.

```sh
python3 tools/or.py knapsack --capacity 10 --items "5:10,4:40,6:30,3:50"
# value 90  weight 7/10
```

The 4 kg and 3 kg items beat the 6 kg item by value and by fit. The DP reports the
chosen set, so the answer can be checked rather than trusted.

## The modelling question

Neither answer says whether the cost matrix is right. The assignment might need a
constraint ("person 1 cannot do job 3") that the numbers alone do not express.
Optimisation is exact about the model and silent about whether the model is true.
