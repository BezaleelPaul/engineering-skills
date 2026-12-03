# 05 — Systems Engineering

The layer beneath applications: Linux, kernels, drivers, networking, compilers, virtualisation and performance. Systems work is judged by behaviour under load, failure and hardware that does not cooperate.

| Subdomain | Level | Competency |
|---|---|---|
| `sys.linux-administration` | L1 Basic | Navigate the filesystem, manage users, permissions and services, read logs, and install packages safely. |
| `sys.linux-administration` | L2 Intermediate | Configure networking, storage, systemd units and firewalling; troubleshoot boot and resource problems from evidence. |
| `sys.linux-administration` | L3 Advanced | Harden and automate fleets, reason about cgroups/namespaces and SELinux/AppArmor, and design for failure and recovery. |
| `sys.linux-administration` | L4 Expert | Contribute to distribution or platform engineering practices, or build tooling adopted at fleet scale. |
| `sys.kernel-development` | L1 Basic | Explain user vs kernel space, system calls, modules and the scheduler, and build the kernel from source. |
| `sys.kernel-development` | L2 Intermediate | Write and load a kernel module, use kernel APIs safely, and debug with dmesg, ftrace and dynamic debug. |
| `sys.kernel-development` | L3 Advanced | Modify scheduler, memory or filesystem paths with correctness and performance evidence; handle locking, RCU and preemption. |
| `sys.kernel-development` | L4 Expert | Land accepted upstream changes or publish kernel-level research that changes subsystem behaviour. |
| `sys.device-drivers` | L1 Basic | Explain memory-mapped I/O, interrupts and the driver model, and load a simple character driver. |
| `sys.device-drivers` | L2 Intermediate | Write a driver for a real peripheral using the correct subsystem (I2C, SPI, USB, PCI), with DMA and error handling. |
| `sys.device-drivers` | L3 Advanced | Handle concurrency, hotplug, power management and real-time constraints; diagnose with traces and hardware measurement. |
| `sys.device-drivers` | L4 Expert | Author upstream drivers or new subsystem abstractions adopted by maintainers. |
| `sys.networking` | L1 Basic | Explain IP, TCP/UDP, DNS, NAT and ports, and debug connectivity with ping, dig, ss and tcpdump. |
| `sys.networking` | L2 Intermediate | Design and secure a small network, configure routing/firewalls, and diagnose loss, latency and MTU problems from captures. |
| `sys.networking` | L3 Advanced | Tune congestion control, analyse TLS and QUIC behaviour, and design for failure, QoS and high availability. |
| `sys.networking` | L4 Expert | Contribute protocol implementations, congestion-control research or measurement studies that change deployed practice. |
| `sys.compilers` | L1 Basic | Explain lexing, parsing, ASTs, IR and code generation, and build a working expression compiler. |
| `sys.compilers` | L2 Intermediate | Implement a typed front end and optimising back end for a small language, with tests and correct calling conventions. |
| `sys.compilers` | L3 Advanced | Design IRs, implement optimisation passes, and reason about register allocation, instruction selection and ABI stability. |
| `sys.compilers` | L4 Expert | Land upstream compiler changes (LLVM/GCC/Rust) or publish techniques with measured code-quality or performance gains. |
| `sys.virtualization` | L1 Basic | Explain hypervisors, virtual machines versus containers, and create and manage a VM. |
| `sys.virtualization` | L2 Intermediate | Configure CPU/memory/device passthrough, networking and storage for VMs, and measure isolation overhead. |
| `sys.virtualization` | L3 Advanced | Design virtualisation for performance isolation and live migration, and reason about security boundaries and escape risks. |
| `sys.virtualization` | L4 Expert | Develop new virtualisation mechanisms or significantly improve isolation/performance, with measured evidence. |
| `sys.containers` | L1 Basic | Build an image from a Dockerfile, run a container with volumes and ports, and read its logs. |
| `sys.containers` | L2 Intermediate | Write minimal, reproducible multi-stage images, manage secrets and health checks, and run multi-service stacks. |
| `sys.containers` | L3 Advanced | Design Kubernetes workloads with resource limits, autoscaling, and safe rollout; debug scheduling and networking failures. |
| `sys.containers` | L4 Expert | Build runtime or orchestration tooling with measured improvements in density, startup or reliability. |
| `sys.performance-engineering` | L1 Basic | Measure elapsed time and memory, identify an obvious hotspot, and state a baseline. |
| `sys.performance-engineering` | L2 Intermediate | Profile CPU, memory and I/O with real tools, form a bottleneck hypothesis, and show a before/after improvement. |
| `sys.performance-engineering` | L3 Advanced | Model systems with queueing or roofline reasoning, eliminate contention and tail latency, and set performance budgets. |
| `sys.performance-engineering` | L4 Expert | Create measurement methods or optimisations with reproducible, peer-reviewed impact on real systems. |

## Prerequisites and sources

### Linux Administration (`sys.linux-administration`)

- **Prerequisites:** `cs.concurrency`
- **Source (documentation):** [Linux kernel documentation](https://docs.kernel.org/)
- **Source (textbook):** UNIX and Linux System Administration Handbook (Nemeth et al.)

### Kernel Development (`sys.kernel-development`)

- **Prerequisites:** `sys.linux-administration`
- **Source (open-book):** [Linux Device Drivers (3rd ed., Corbet, Rubini, Kroah-Hartman)](https://lwn.net/Kernel/LDD3/)
- **Source (documentation):** [Linux kernel documentation — development process](https://docs.kernel.org/process/development-process.html)

### Device Drivers and Hardware Interfaces (`sys.device-drivers`)

- **Prerequisites:** `sys.kernel-development`, `el.microcontrollers`
- **Source (open-book):** [Linux Device Drivers (3rd ed.)](https://lwn.net/Kernel/LDD3/)
- **Source (documentation):** [Linux kernel documentation — driver API](https://docs.kernel.org/driver-api/)

### Networking (`sys.networking`)

- **Prerequisites:** `sys.linux-administration`
- **Source (textbook):** TCP/IP Illustrated, Volume 1 (Stevens)
- **Source (textbook):** Computer Networking: A Top-Down Approach (Kurose, Ross)

### Compilers and Toolchains (`sys.compilers`)

- **Prerequisites:** `cs.programming-languages`, `cs.data-structures`
- **Source (textbook):** Engineering a Compiler (Cooper, Torczon)
- **Source (documentation):** [LLVM documentation — LangRef and writing an LLVM pass](https://llvm.org/docs/)

### Virtualisation and Emulation (`sys.virtualization`)

- **Prerequisites:** `sys.kernel-development`
- **Source (documentation):** [KVM documentation](https://www.linux-kvm.org/page/Documents)
- **Source (documentation):** [QEMU documentation](https://www.qemu.org/docs/master/)

### Containers and Orchestration (`sys.containers`)

- **Prerequisites:** `sys.virtualization`, `sys.linux-administration`
- **Source (documentation):** [Docker documentation](https://docs.docker.com/)
- **Source (documentation):** [Kubernetes documentation](https://kubernetes.io/docs/home/)

### Performance Engineering (`sys.performance-engineering`)

- **Prerequisites:** `sys.linux-administration`, `cs.algorithms`
- **Source (textbook):** Systems Performance (Gregg, 2nd ed.)
- **Source (reference):** [Brendan Gregg — performance tools and methodology](https://www.brendangregg.com/linuxperf.html)
