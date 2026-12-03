# 08 — Computer Hardware

The machine itself: instruction-set architecture, CPU and GPU microarchitecture, memory hierarchies, board-level integration, I/O, thermals and bring-up. This is where performance and reliability are decided physically, not in software.

| Subdomain | Level | Competency |
|---|---|---|
| `hw.computer-architecture` | L1 Basic | Explain ISA, registers, pipelining and the memory hierarchy, and trace a program through fetch-decode-execute. |
| `hw.computer-architecture` | L2 Intermediate | Design a simple pipelined processor in RTL, handle hazards, and measure CPI on a benchmark. |
| `hw.computer-architecture` | L3 Advanced | Evaluate out-of-order, superscalar and multi-core designs; reason about Amdahl's law, coherence and consistency models. |
| `hw.computer-architecture` | L4 Expert | Propose new ISA or microarchitectural mechanisms with simulation and silicon evidence. |
| `hw.cpu-microarchitecture` | L1 Basic | Explain pipeline stages, branch prediction, caches and speculative execution at a block-diagram level. |
| `hw.cpu-microarchitecture` | L2 Intermediate | Implement or modify a pipeline with forwarding, branch prediction and cache; verify with unit tests and cycle counts. |
| `hw.cpu-microarchitecture` | L3 Advanced | Design for IPC, power and area targets; analyse critical paths and validate with RTL simulation against reference models. |
| `hw.cpu-microarchitecture` | L4 Expert | Create microarchitectural techniques that improve measured performance or efficiency beyond published designs. |
| `hw.gpu-architecture` | L1 Basic | Explain SIMT execution, warps, threads, blocks and the difference between latency and throughput optimisation. |
| `hw.gpu-architecture` | L2 Intermediate | Write a kernel that achieves good occupancy and memory coalescing, and profile it for bottlenecks. |
| `hw.gpu-architecture` | L3 Advanced | Design accelerator datapaths and memory systems, reason about roofline limits, and optimise for a target workload. |
| `hw.gpu-architecture` | L4 Expert | Propose accelerator architectures with measured gains on real workloads and an analysis of generality limits. |
| `hw.memory-systems` | L1 Basic | Explain SRAM, DRAM, cache levels and virtual memory, and compute effective access time. |
| `hw.memory-systems` | L2 Intermediate | Design a cache with a replacement policy, measure hit/miss behaviour, and reason about DRAM timing and refresh. |
| `hw.memory-systems` | L3 Advanced | Design memory controllers and coherence protocols, and optimise for bandwidth, latency and energy under real traces. |
| `hw.memory-systems` | L4 Expert | Develop memory architectures or protocols with measured improvements adopted in silicon or standards. |
| `hw.motherboard-design` | L1 Basic | Identify major blocks (VRM, chipset, DIMM slots, I/O), read a board block diagram, and explain power sequencing. |
| `hw.motherboard-design` | L2 Intermediate | Design a carrier board or evaluation platform with correct power delivery, decoupling and high-speed routing rules. |
| `hw.motherboard-design` | L3 Advanced | Integrate multi-rail power, high-speed I/O and thermal constraints; debug board bring-up with measurement and firmware. |
| `hw.motherboard-design` | L4 Expert | Define platform architectures or reference designs adopted by other product teams. |
| `hw.io-buses` | L1 Basic | Explain how PCIe, USB, I2C and SPI move data, including lanes, packets, addressing and error handling. |
| `hw.io-buses` | L2 Intermediate | Bring up and debug a device on a bus with a protocol analyser, and implement a driver or firmware endpoint. |
| `hw.io-buses` | L3 Advanced | Design high-bandwidth links with equalisation and signal integrity margins, and analyse protocol-level latency and errors. |
| `hw.io-buses` | L4 Expert | Contribute to interconnect specifications or develop link technology with measured bandwidth/efficiency gains. |
| `hw.thermal-mechanical` | L1 Basic | Explain heat transfer modes, thermal resistance and why airflow and mounting matter. |
| `hw.thermal-mechanical` | L2 Intermediate | Size a heatsink/fan for a power budget, measure junction temperature, and design a chassis that meets thermal limits. |
| `hw.thermal-mechanical` | L3 Advanced | Model thermal paths and mechanical stress, design for shock/vibration and validate with environmental testing. |
| `hw.thermal-mechanical` | L4 Expert | Develop cooling or packaging approaches that set new density or reliability benchmarks. |
| `hw.bring-up-validation` | L1 Basic | Power a board safely, check rails with a multimeter, and connect a debugger to read device IDs. |
| `hw.bring-up-validation` | L2 Intermediate | Bring up clocks, memory and a console from scratch; write a test plan covering power, buses and thermal limits. |
| `hw.bring-up-validation` | L3 Advanced | Debug marginal failures (signal integrity, timing, power sequencing) and design production test coverage. |
| `hw.bring-up-validation` | L4 Expert | Create bring-up methodologies or validation platforms that cut time-to-first-boot and field escapes with measured evidence. |

## Prerequisites and sources

### Computer Architecture (`hw.computer-architecture`)

- **Prerequisites:** `el.digital-logic`, `cs.data-structures`
- **Source (textbook):** Computer Organization and Design (Patterson, Hennessy)
- **Source (textbook):** Computer Architecture: A Quantitative Approach (Hennessy, Patterson)

### CPU Microarchitecture (`hw.cpu-microarchitecture`)

- **Prerequisites:** `hw.computer-architecture`
- **Source (textbook):** Computer Architecture: A Quantitative Approach (Hennessy, Patterson)
- **Source (repository):** [tiny-gpu — minimal GPU/CPU microarchitecture reference](https://github.com/adam-maj/tiny-gpu)

### GPU and Accelerator Architecture (`hw.gpu-architecture`)

- **Prerequisites:** `hw.computer-architecture`, `cs.concurrency`
- **Source (textbook):** Programming Massively Parallel Processors (Kirk, Hwu)
- **Source (documentation):** [CUDA C Programming Guide](https://docs.nvidia.com/cuda/cuda-c-programming-guide/)

### Memory Systems (`hw.memory-systems`)

- **Prerequisites:** `hw.computer-architecture`, `ee.circuit-fundamentals`
- **Source (textbook):** Memory Systems: Cache, DRAM, Disk (Jacobs, Ng, Wang)
- **Source (standard):** JEDEC DDR standards

### Motherboard and System Integration (`hw.motherboard-design`)

- **Prerequisites:** `el.pcb-design`, `hw.memory-systems`, `ee.power-electronics`
- **Source (textbook):** High Speed Digital Design (Johnson, Graham)
- **Source (standard):** PCIe and USB-IF specification overviews

### I/O Buses and Interconnects (`hw.io-buses`)

- **Prerequisites:** `hw.computer-architecture`, `el.signal-integrity`
- **Source (standard):** PCI Express Base Specification
- **Source (standard):** USB 3.2 and USB4 specifications

### Thermal and Mechanical Design (`hw.thermal-mechanical`)

- **Prerequisites:** `mech.thermodynamics`, `mech.fluid-mechanics`
- **Source (textbook):** Fundamentals of Heat and Mass Transfer (Incropera et al.)
- **Source (standard):** JEDEC thermal measurement standards (JESD51)

### Board Bring-Up and Validation (`hw.bring-up-validation`)

- **Prerequisites:** `hw.motherboard-design`, `el.hardware-verification`
- **Source (reference):** Hardware Bring-up and Debug (application notes, TI/NXP)
- **Source (standard):** IPC-A-610 — acceptability of electronic assemblies
