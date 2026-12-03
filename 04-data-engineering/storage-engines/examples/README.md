# Example: three numbers for three structures

```sh
python3 tools/store.py btree --rows 1000000000 --fanout 100
# levels 5  reads 6
```

A billion rows, six page reads per lookup, and only the top levels are likely hot
in cache. The fanout is the design knob.

```sh
python3 tools/store.py lsm --rows 1000000000 --level-size 1000000 --fanout 10
# levels 4  read amp 4  write amp 20.0
```

Four levels means four files to check on a miss; a 10:1 ratio means each byte is
rewritten about 20 times over its life. On an SSD with limited endurance, that is
the number that decides the device.

```sh
python3 tools/store.py bloom --items 1000000 --bits-per-item 10
# false positive rate 0.8193%  k 6.93
```

One and a quarter megabytes of filter removes 99.2% of the wasted reads for a
million keys. That is the best bytes-per-query trade in the stack.

## The trade in one sentence

B-trees pay on write (in-place update plus log) and win on read; LSMs pay on read
(levels plus compaction) and win on write. Neither is better; the workload decides.
