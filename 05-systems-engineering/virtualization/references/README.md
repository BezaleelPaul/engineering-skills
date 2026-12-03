# References

- Smith & Nair, *Virtual Machines* — architecture and trap-and-emulate.
- Kivity et al., *KVM* — hardware-assisted virtualisation.
- QEMU/KVM and virtio documentation.
- `sys.kernel-development` — the kernel on both sides.
- `sys.containers` — the lighter isolation model.

## Tool limits

`virt.py` computes exit overhead and shadow page-table memory with first-order
models. It does not model cache effects, the device model's batching, nested paging
cost or migration convergence. Use it to identify the dominant term and its
magnitude; the target-host measurement is the evidence.
