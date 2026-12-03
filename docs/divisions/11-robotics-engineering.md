# 11 — Robotics Engineering

Machines that sense, decide and act in the physical world: kinematics, dynamics and control, state estimation, SLAM, planning, middleware, actuation, learning and safety. A robot is only as good as its weakest physical assumption.

| Subdomain | Level | Competency |
|---|---|---|
| `rob.kinematics` | L1 Basic | Describe position, orientation and frames; perform 2D/3D transforms and compute forward kinematics for a simple arm. |
| `rob.kinematics` | L2 Intermediate | Derive DH parameters, solve inverse kinematics, and handle singularities and joint limits. |
| `rob.kinematics` | L3 Advanced | Analyse workspace, redundancy and calibration; implement numerical IK for a real manipulator. |
| `rob.kinematics` | L4 Expert | Develop kinematic formulations or calibration methods with measured accuracy improvements. |
| `rob.dynamics-control` | L1 Basic | Explain PID control, error, stability and feedforward, and tune a controller on a simple plant. |
| `rob.dynamics-control` | L2 Intermediate | Model a robot's dynamics, design state feedback or PID with anti-windup, and validate step/ramp response. |
| `rob.dynamics-control` | L3 Advanced | Design model-predictive, adaptive or robust controllers, and analyse stability margins under real disturbances. |
| `rob.dynamics-control` | L4 Expert | Develop control methods with proven stability and measured performance on physical robots. |
| `rob.sensors-estimation` | L1 Basic | Explain encoders, IMUs, cameras and range sensors, and convert raw readings into calibrated units. |
| `rob.sensors-estimation` | L2 Intermediate | Implement a Kalman filter for a linear system, calibrate sensors, and characterise noise and drift. |
| `rob.sensors-estimation` | L3 Advanced | Design EKF/UKF or factor-graph estimators, handle outliers and latency, and validate against ground truth. |
| `rob.sensors-estimation` | L4 Expert | Develop estimation methods or sensor fusion architectures with measured accuracy/robustness gains. |
| `rob.slam` | L1 Basic | Explain mapping, localisation and loop closure, and run an off-the-shelf SLAM system on a dataset. |
| `rob.slam` | L2 Intermediate | Tune a visual/LiDAR SLAM pipeline, evaluate trajectory error with ATE/RPE, and diagnose tracking loss. |
| `rob.slam` | L3 Advanced | Design a SLAM architecture for a sensor suite and environment, and analyse drift, scale and failure modes. |
| `rob.slam` | L4 Expert | Contribute SLAM algorithms or datasets that improve accuracy/robustness in published benchmarks. |
| `rob.motion-planning` | L1 Basic | Explain configuration space, obstacles and the difference between global and local planning. |
| `rob.motion-planning` | L2 Intermediate | Implement A* and RRT on a grid or arm, and validate paths for collision and feasibility. |
| `rob.motion-planning` | L3 Advanced | Design planning for high-dimensional or dynamic environments, and optimise trajectories under kinodynamic constraints. |
| `rob.motion-planning` | L4 Expert | Develop planners or benchmarks with demonstrated success-rate or latency improvements. |
| `rob.ros-middleware` | L1 Basic | Create a ROS 2 package with nodes, topics and parameters, and launch a multi-node system. |
| `rob.ros-middleware` | L2 Intermediate | Design services/actions, configure QoS, and build a reproducible workspace with tests and launch files. |
| `rob.ros-middleware` | L3 Advanced | Design multi-robot or real-time systems, profile DDS traffic, and harden lifecycle and failure handling. |
| `rob.ros-middleware` | L4 Expert | Contribute middleware or tooling adopted by the ROS community, with measured reliability gains. |
| `rob.actuators` | L1 Basic | Explain how DC motors, steppers and servos produce motion, and read torque/speed/current ratings. |
| `rob.actuators` | L2 Intermediate | Select a motor, gearbox and driver for a load, implement current/torque control, and measure thermal rise. |
| `rob.actuators` | L3 Advanced | Design actuation for backdrivability, efficiency and safety; model transmission compliance and friction. |
| `rob.actuators` | L4 Expert | Develop actuator or drive designs with measured torque-density or efficiency improvements. |
| `rob.robot-learning` | L1 Basic | Explain imitation and reinforcement learning for robots, and run a policy in simulation. |
| `rob.robot-learning` | L2 Intermediate | Train a visuomotor policy on demonstrations, evaluate success rate across seeds, and diagnose distribution shift. |
| `rob.robot-learning` | L3 Advanced | Design sim-to-real pipelines, domain randomisation and data collection strategies; measure real-world transfer. |
| `rob.robot-learning` | L4 Expert | Publish methods or benchmarks that advance real-world manipulation or locomotion capability. |
| `rob.safety-standards` | L1 Basic | Identify pinch, crush, electrical and kinetic hazards, and explain an emergency stop and safety-rated input. |
| `rob.safety-standards` | L2 Intermediate | Perform a risk assessment, implement protective stops and limits, and document residual risk. |
| `rob.safety-standards` | L3 Advanced | Design safety functions to ISO 13849/ISO 10218, choose performance levels, and validate with fault injection. |
| `rob.safety-standards` | L4 Expert | Contribute to safety standards or certification methods with auditable evidence. |

## Prerequisites and sources

### Kinematics (`rob.kinematics`)

- **Prerequisites:** `mech.statics-dynamics`, `ai.math-foundations`
- **Source (textbook):** Introduction to Robotics: Mechanics and Control (Craig)
- **Source (open-textbook):** [Modern Robotics (Lynch, Park)](http://modernrobotics.org/)

### Dynamics and Control (`rob.dynamics-control`)

- **Prerequisites:** `rob.kinematics`, `ee.electric-machines`
- **Source (textbook):** Modern Control Engineering (Ogata)
- **Source (textbook):** Robotics: Modelling, Planning and Control (Siciliano et al.)

### Sensors and State Estimation (`rob.sensors-estimation`)

- **Prerequisites:** `res.statistics`, `ee.measurement`
- **Source (textbook):** Probabilistic Robotics (Thrun, Burgard, Fox)
- **Source (textbook):** State Estimation for Robotics (Barfoot)

### SLAM (`rob.slam`)

- **Prerequisites:** `rob.sensors-estimation`, `cs.algorithms`
- **Source (textbook):** Probabilistic Robotics (Thrun, Burgard, Fox)
- **Source (repository):** [ORB-SLAM3 paper and repository](https://github.com/UZ-SLAMLab/ORB_SLAM3)

### Motion Planning (`rob.motion-planning`)

- **Prerequisites:** `cs.algorithms`, `rob.kinematics`
- **Source (open-textbook):** [Planning Algorithms (LaValle)](http://lavalle.pl/planning/)
- **Source (textbook):** Principles of Robot Motion (Choset et al.)

### ROS 2 and Robot Middleware (`rob.ros-middleware`)

- **Prerequisites:** `sys.linux-administration`, `cs.concurrency`
- **Source (documentation):** [ROS 2 documentation](https://docs.ros.org/en/rolling/)
- **Source (reference):** ROS 2 Design (index.ros.org design papers)

### Actuators and Drives (`rob.actuators`)

- **Prerequisites:** `ee.electric-machines`, `mech.machine-design`
- **Source (textbook):** Electric Motors and Drives (Hughes, Drury)
- **Source (textbook):** Handbook of Modern Sensors (Fraden) — actuation context

### Robot Learning (`rob.robot-learning`)

- **Prerequisites:** `ai.reinforcement-learning`, `rob.dynamics-control`
- **Source (open-textbook):** [Reinforcement Learning: An Introduction (Sutton, Barto)](http://incompleteideas.net/book/the-book-2nd.html)
- **Source (paper):** ACT / ALOHA — Learning Fine-Grained Bimanual Manipulation

### Robot Safety and Standards (`rob.safety-standards`)

- **Prerequisites:** `rob.dynamics-control`, `ee.electrical-safety`
- **Source (standard):** ISO 10218-1/2 — Industrial robots and robot systems safety
- **Source (standard):** ISO 13849-1 — Safety-related parts of control systems
