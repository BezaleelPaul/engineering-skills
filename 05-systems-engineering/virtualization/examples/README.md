# Example: the exit tax and the table size

```sh
python3 tools/virt.py overhead --exits 50000 --cost-us 2 --workload-ms 1000
# overhead 10.00%
```

50,000 exits per second at 2 µs is 100 ms per second. At 5 µs the same workload
pays 25%, and guest tuning cannot recover it — the exits are the cost. Reducing
them means batching I/O or moving to a paravirtual device.

```sh
python3 tools/virt.py shadow --guest-gb 4 --page-kb 4 --pte-bytes 8 --levels 4
# shadow tables 32.0 MiB for 4 GB guest
```

Four GB with 4 KB pages and four levels. With 2 MB huge pages the entry count
drops by 512×, which is why huge pages help both the TLB and the hypervisor's
memory.

## Which number matters

A CPU-bound guest with few exits is close to native; an I/O-heavy guest with many
small operations is dominated by the device path. The same host can show 2% and
40% overhead for different guests, so "virtualisation costs X%" is not a fact
without the workload attached.
