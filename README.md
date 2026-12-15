<div align="center">

# Awesome-Mind2Act

### From Intent to Outcome: A Survey of Mind–Act Coordination in Robotic Manipulation

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Papers](https://img.shields.io/badge/Papers-347+-0088CC?style=flat-square)](#domains)
[![Taxonomy](https://img.shields.io/badge/Taxonomy-4%20Domains%20%C2%B7%2012%20Categories-3579B8?style=flat-square)](#overview)
[![Benchmark](https://img.shields.io/badge/Benchmark-Mind2Act%20World-398F77?style=flat-square)](https://arxiv.org/abs/2611.26444)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-D78C30?style=flat-square)](CONTRIBUTING.md)
[![License](https://img.shields.io/badge/License-MIT-526274?style=flat-square)](LICENSE)

A curated, structured reading list covering **347+ works** (1971–2026) on **Mind** (embodied reasoning), **Act** (physical execution), and **Mind–Act coordination** (closed-loop intent grounding and outcome-driven revision) in robotic manipulation.

*Last updated: 2026-12-15*

</div>

<p align="center">
  <img src="assets/mind2act-overview.png" width="96%" alt="Closed-loop capability framework and four-domain, twelve-category taxonomy of Mind-Act coordination"/>
</p>

---

## Table of Contents

- [Overview & Five Operational Findings](#overview)
- [Paradigms, Taxonomy & Corpus Growth](#literature-landscape)
- [Related Surveys (20)](#related-surveys)
- [1. Data (107)](#1-data)
  - [1.1 Collection (11)](#11-collection)
  - [1.2 Generation (73)](#12-generation)
  - [1.3 Supervision (23)](#13-supervision)
- [2. Model (67)](#2-model)
  - [2.1 Architecture & Representation (29)](#21-architecture--representation)
  - [2.2 Training & Adaptation (22)](#22-training--adaptation)
  - [2.3 Inference & Selection (16)](#23-inference--selection)
- [3. Harness (65)](#3-harness)
  - [3.1 Orchestration & Skills (27)](#31-orchestration--skills)
  - [3.2 State, Monitoring & Recovery (20)](#32-state-monitoring--recovery)
  - [3.3 Runtime System (18)](#33-runtime-system)
- [4. Evaluation (61)](#4-evaluation)
  - [4.1 Capability Coverage (30)](#41-capability-coverage)
  - [4.2 Protocols (18)](#42-protocols)
  - [4.3 Metrics & Evidence Ladder (13)](#43-metrics--evidence-ladder)
- [5. Foundational Manipulation Classics (60)](#5-foundational-manipulation-classics)
- [Citation](#citation)
- [Contributing](#contributing)

---

<a id="overview"></a>
## Overview & Five Operational Findings

Robotic manipulation requires turning task intent into physically feasible actions and revising subsequent decisions from realized physical outcomes. We analyze the field along **three functional capabilities** across **four lifecycle domains (Data, Model, Harness, Evaluation)** and **twelve categories**:

| Capability Tag | Scope |
| :--- | :--- |
| 🧠 **Mind** | Embodied reasoning that interprets goals, tracks task history, and selects operations |
| ✋ **Act** | Physical execution under geometric, contact, precision, and timing constraints |
| 🔄 **Mind2Act** | Closed-loop coordination grounding intent into feasible actions and updating decisions from realized physical outcomes |
| 🖥️ **Shared** | Cross-cutting simulation, middleware, or serving infrastructure supporting multiple capabilities |

### Five Operational Findings on Mind–Act Coordination

1. **Verify coordination across every capability boundary:** Whether a system separates reasoning from control across a dual-system interface or fuses them inside one policy, verification must test where intent constrains motion and physical outcomes revise decisions.
2. **Match isolated and composed tasks to test transfer:** Because large robot corpora rarely align episode instructions with subgoal structure, verifying whether stronger reasoners or controllers transfer to composed execution requires paired isolated and composed benchmarks.
3. **Confirm outcome dependence through counterfactual intervention:** Querying a policy on updated observations establishes input access, whereas confirming closed-loop dependence requires showing that alternative physical outcomes after a shared action yield distinct, state-appropriate next decisions (the **Mind2Act Evidence Ladder**).
4. **Ground progress and recovery in physical world state:** Task completion holds when physical goal conditions persist after release, and effective recovery restores feasible continuation while preserving prior work and returning failure traces to supervision.
5. **Deliver fresher observations to executed actions:** Faster model inference strengthens closed-loop control when chunk consistency, adaptive horizons, and asynchronous scheduling ensure outgoing commands reflect fresher physical observations.

---

<a id="literature-landscape"></a>
## Paradigms, Taxonomy & Corpus Growth

### Four Manipulation Paradigms in the Closed Loop

<p align="center">
  <img src="assets/mind2act-paradigms.png" width="96%" alt="Four Manipulation Paradigms Positioned in the Closed Loop"/>
</p>

### Four-Domain, Twelve-Category Taxonomy

<p align="center">
  <img src="assets/mind2act-taxonomy.png" width="96%" alt="Mind2Act Four-Domain Twelve-Category Taxonomy Tree"/>
</p>

### Corpus Growth & Paradigm Trends (2020–2026)

<p align="center">
  <img src="assets/mind2act-growth.png" width="92%" alt="Annual Corpus Composition and Paradigm Trends 2020-2026"/>
</p>

---

## Related Surveys

| Year | Survey | Central Question | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **Grover et al.**: Embodied Foundation Models at the Edge: A Survey of Deployment Constraints and Mitigation Strategies | Which deployment constraints decide whether embodied foundation models run reliably at the edge? | [Paper](https://arxiv.org/abs/2603.16952v2) |
| 2026 | **Wang et al.**: Vision-Language-Action in Robotics: A Survey of Datasets, Benchmarks, and Data Engines | How should datasets, benchmarks, and data engines evolve for VLA research? | [Paper](https://arxiv.org/abs/2604.23001v1) |
| 2026 | **Ma et al.**: Robot Learning from Human Videos: A Survey | How can human videos be turned into robot skills? | [Paper](https://arxiv.org/abs/2604.27621v1) |
| 2026 | **Hou et al.**: World Model for Robot Learning: A Comprehensive Survey | What roles do world models play in robot learning? | [Paper](https://arxiv.org/abs/2605.00080v1) |
| 2026 | **Qin et al.**: Towards Agentic Robots: Model, Data, Environment, and Harness | How can agentic functions be combined into a complete robot system? | [Paper](https://arxiv.org/abs/2610.20442v1) |
| 2025 | **Long et al.**: A Survey: Learning Embodied Intelligence from Physical Simulators and World Models | How do physical simulators and world models jointly support embodied learning? | [Paper](https://arxiv.org/abs/2507.00917v3) |
| 2025 | **Zhong et al.**: A Survey on Vision-Language-Action Models: An Action Tokenization Perspective | How do VLA models differ in the action tokens they produce? | [Paper](https://arxiv.org/abs/2507.01925v1) |
| 2025 | **Liang et al.**: Large Model Empowered Embodied AI: A Survey on Decision-Making and Embodied Learning | How do large models improve embodied decision-making and learning? | [Paper](https://arxiv.org/abs/2508.10399v1) |
| 2025 | **Shao et al.**: Large VLM-based Vision-Language-Action Models for Robotic Manipulation: A Survey | How are VLA models built on large vision–language models (VLMs) structured and extended for manipulation? | [Paper](https://arxiv.org/abs/2508.13073v3) |
| 2025 | **Li et al.**: Survey of Vision-Language-Action Models for Embodied Manipulation | How are VLA models for manipulation built, trained, and evaluated? | [Paper](https://arxiv.org/abs/2508.15201v2) |
| 2025 | **Bai et al. (unified)**: Towards a Unified Understanding of Robot Manipulation: A Comprehensive Survey | How can manipulation methods, data, and bottlenecks be organized in one taxonomy? | [Paper](https://arxiv.org/abs/2510.10903v2) |
| 2025 | **Yu et al.**: A Survey on Efficient Vision-Language-Action Models | How can VLA efficiency be improved across model, training, and data? | [Paper](https://arxiv.org/abs/2510.24795v3) |
| 2025 | **Bai et al. (planning)**: Embodied Robot Manipulation in the Era of Foundation Models: Planning and Learning Perspectives | How do foundation models serve planning and action modeling in manipulation? | [Paper](https://arxiv.org/abs/2512.22983v2) |
| 2024 | **Xu et al.**: A Survey on Robotics with Foundation Models: toward Embodied AI | How do foundation models support manipulation from high-level planning to low-level control? | [Paper](https://arxiv.org/abs/2402.02385v1) |
| 2024 | **Ma et al.**: A Survey on Vision-Language-Action Models for Embodied AI | What are the components, control policies, and task planners of VLA models? | [Paper](https://arxiv.org/abs/2405.14093v8) |
| 2024 | **Liu et al.**: Aligning Cyber Space with Physical World: A Comprehensive Survey on Embodied AI | How do multimodal large models and world models advance embodied AI? | [Paper](https://arxiv.org/abs/2407.06886v8) |
| 2023 | **Firoozi et al.**: Foundation Models in Robotics: Applications, Challenges, and the Future | How do pretrained foundation models improve perception, decision-making, and control? | [Paper](https://arxiv.org/abs/2312.07843v1) |
| 2023 | **Hu et al.**: Toward General-Purpose Robots via Foundation Models: A Survey and Meta-Analysis | How can foundation models make robots general-purpose, and what would a robotics-specific one be? | [Paper](https://arxiv.org/abs/2312.08782v3) |
| 2021 | **Kroemer et al.**: A Review of Robot Learning for Manipulation: Challenges, Representations, and Algorithms | How can manipulation learning be formalized in one framework? | [Paper](https://jmlr.org/papers/v22/19-804.html) |
| 2021 | **Garrett et al.**: Integrated Task and Motion Planning | How can discrete task planning and continuous motion planning be solved together? | [Paper](https://doi.org/10.1146/annurev-control-091420-084139) |

---

<a id="domains"></a>
## 1. Data

Trajectory and intervention collection, synthetic scene, demonstration, and world-model generation, and structured annotation with mixture supervision.

### 1.1 Collection

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2025 | **AgiBot World**: AgiBot World Colosseo: A Large-scale Manipulation Platform for Scalable and Intelligent Embodied Systems *(arXiv:2503.06669)* | ✋ Act | [Paper](https://arxiv.org/abs/2503.06669v5) · [Code](https://github.com/OpenDriveLab/AgiBot-World) |
| 2025 | **RoboMIND: Benchmark on Multi-embodiment Intelligence Normative Data for Robot Manipulation** *(arXiv:2412.13877)* | ✋ Act | [Paper](https://arxiv.org/abs/2412.13877v3) · [Code](https://github.com/Open-X-Humanoid/x-humanoid-training-toolchain) |
| 2024 | **Open X-Embodiment: Robotic Learning Datasets and RT-X Models** *(ICRA)* | ✋ Act | [Paper](https://doi.org/10.1109/ICRA57147.2024.10611477) · [Code](https://github.com/google-deepmind/open_x_embodiment) |
| 2024 | **DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset** *(RSS)* | ✋ Act | [Paper](https://doi.org/10.15607/RSS.2024.XX.120) · [Code](https://github.com/droid-dataset/droid) |
| 2024 | **UMI**: Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots *(arXiv:2402.10329)* | ✋ Act | [Paper](https://arxiv.org/abs/2402.10329v3) · [Code](https://github.com/real-stanford/universal_manipulation_interface) |
| 2024 | **DexCap: Scalable and Portable Mocap Data Collection System for Dexterous Manipulation** *(arXiv:2403.07788)* | ✋ Act | [Paper](https://arxiv.org/abs/2403.07788v2) · [Code](https://github.com/j96w/DexCap) |
| 2023 | **ALOHA**: Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware *(arXiv:2304.13705)* | ✋ Act | [Paper](https://arxiv.org/abs/2304.13705v1) · [Code](https://github.com/tonyzhaozh/act) |
| 2023 | **BridgeData V2: A Dataset for Robot Learning at Scale** *(CoRL)* | ✋ Act | [Paper](https://arxiv.org/abs/2308.12952) |
| 2022 | **Sirius**: Robot Learning on the Job: Human-in-the-Loop Autonomy and Learning During Deployment *(arXiv:2211.08416)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2211.08416v3) · [Code](https://github.com/UT-Austin-RPL/sirius) |
| 2021 | **Ego4D: Around the World in 3,000 Hours of Egocentric Video** *(arXiv:2110.07058)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2110.07058v3) · [Code](https://github.com/facebookresearch/Ego4d) |
| 2018 | **HG-DAgger: Interactive Imitation Learning with Human Experts** *(arXiv:1810.02890)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/1810.02890v2) |

### 1.2 Generation

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **SceneSmith: Agentic Generation of Simulation-Ready Indoor Scenes** *(arXiv:2602.09153)* | ✋ Act | [Paper](https://arxiv.org/abs/2602.09153v2) · [Code](https://github.com/nepfaff/scenesmith) |
| 2026 | **SAGE: Scalable Agentic 3D Scene Generation for Embodied AI** *(arXiv:2602.10116)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2602.10116v2) · [Code](https://github.com/NVlabs/sage) |
| 2026 | **MUSE: Agentic 3D Scene Authoring via Memory-Grounded Incremental Requirement Satisfaction** *(arXiv:2606.14168)* | ✋ Act | [Paper](https://arxiv.org/abs/2606.14168v1) |
| 2026 | **GIF: Agentic Generation of Interactive and Functional Object Compositions for Robot Learning** *(arXiv:2609.05927)* | ✋ Act | [Paper](https://arxiv.org/abs/2609.05927v2) |
| 2026 | **φ-Scene: Physically Grounded Image-to-3D Scene Reconstruction** *(arXiv:2606.21596)* | ✋ Act | [Paper](https://arxiv.org/abs/2606.21596v2) |
| 2026 | **REST3D: Reconstructing Physically Stable 3D Scenes from a Single Image** *(arXiv:2605.30338)* | ✋ Act | [Paper](https://arxiv.org/abs/2605.30338v2) · [Code](https://github.com/ShirleyMaxx/REST3D) |
| 2026 | **SimuScene: Simulation-Ready Compositional 3D Scene Reconstruction from a Single Image** *(arXiv:2606.03994)* | ✋ Act | [Paper](https://arxiv.org/abs/2606.03994v1) |
| 2026 | **VIGA**: Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning *(arXiv:2601.11109)* | ✋ Act | [Paper](https://arxiv.org/abs/2601.11109v3) · [Code](https://github.com/Fugtemypt123/VIGA) |
| 2026 | **Lumera**: Engine-Native Editable 3D World Reconstruction with Objects and Lighting *(arXiv:2607.20889)* | ✋ Act | [Paper](https://arxiv.org/abs/2607.20889v1) |
| 2026 | **CoDimRecon: Agentic Reconstruction of Sim-Ready 3D Scenes with Deformable Curves, Surfaces, and Volumes** *(arXiv:2609.36024)* | ✋ Act | [Paper](https://arxiv.org/abs/2609.36024v3) |
| 2026 | **SimRecon: SimReady Compositional Scene Reconstruction from Real Videos** *(arXiv:2603.02133)* | ✋ Act | [Paper](https://arxiv.org/abs/2603.02133v2) · [Code](https://github.com/xiac20/SimRecon) |
| 2026 | **ReplicateAnyScene: Zero-Shot Video-to-3D Composition via Textual-Visual-Spatial Alignment** *(arXiv:2604.10789)* | ✋ Act | [Paper](https://arxiv.org/abs/2604.10789v1) · [Code](https://github.com/xiac20/ReplicateAnyScene) |
| 2026 | **FIRE3D: Feed-forward Interactive 3D Scene Reconstruction Within A Minute** *(arXiv:2609.08848)* | ✋ Act | [Paper](https://arxiv.org/abs/2609.08848v2) · [Code](https://github.com/xiahongchi/Fire3D) |
| 2026 | **Lucida: Parse, Generate, and Place for Composable Real-to-Sim Scene Modeling** *(arXiv:2608.30821)* | ✋ Act | [Paper](https://arxiv.org/abs/2608.30821v1) |
| 2026 | **MesonGS++: Post-training Compression of 3D Gaussian Splatting with Hyperparameter Searching** *(arXiv:2604.26799)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2604.26799v2) · [Code](https://github.com/mmlab-sigs/mesongs_plus) |
| 2026 | **Barrier-free elastodynamics**: Robust and Efficient Penetration-Free Elastodynamics without Barriers *(ACM Transactions on Graphics)* | 🖥️ Shared | [Paper](https://doi.org/10.1145/3811035) · [Code](https://github.com/wiso-enoji/libuipc/tree/AL-release/apps/AL_examples) |
| 2026 | **B-IPC**: Sharing Structure, Not Decisions: Batched Incremental Potential Contact for Robot Rollouts *(arXiv:2611.39802)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2611.39802v1) |
| 2026 | **GeniWorld: A Generalizable Interactive World Model for Robotic Manipulation via Visual Actions** *(arXiv:2608.06332)* | ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2608.06332v2) |
| 2026 | **DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos** | ✋ Act | [Paper](https://arxiv.org/abs/2602.06949) · [Code](https://github.com/NVIDIA/DreamDojo) |
| 2026 | **EmbodiedSWE: Coding Agents for Long Horizon Dexterous Robotics** *(arXiv:2609.27308)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2609.27308) |
| 2025 | **PAT3D: Physics-Augmented Text-to-3D Scene Generation** *(arXiv:2511.21978)* | ✋ Act | [Paper](https://arxiv.org/abs/2511.21978v2) · [Code](https://github.com/Simulation-Intelligence/PAT3D) |
| 2025 | **SceneMaker: Open-set 3D Scene Generation with Decoupled De-occlusion and Pose Estimation Model** *(arXiv:2512.10957)* | ✋ Act | [Paper](https://arxiv.org/abs/2512.10957v1) · [Code](https://github.com/IDEA-Research/SceneMaker) |
| 2025 | **TabletopGen: Tabletop Scene Generation and Interactive Simulation for Robotic Manipulation** *(arXiv:2512.01204)* | ✋ Act | [Paper](https://arxiv.org/abs/2512.01204v4) · [Code](https://github.com/D-Robotics-AI-Lab/TabletopGen) |
| 2025 | **DP-Recon**: Decompositional Neural Scene Reconstruction with Generative Diffusion Prior *(arXiv:2503.14830)* | ✋ Act | [Paper](https://arxiv.org/abs/2503.14830v1) · [Code](https://github.com/DP-Recon/DP-Recon) |
| 2025 | **InstaScene: Towards Complete 3D Instance Decomposition and Reconstruction from Cluttered Scenes** *(arXiv:2507.08416)* | ✋ Act | [Paper](https://arxiv.org/abs/2507.08416v2) · [Code](https://github.com/zju3dv/InstaScene) |
| 2025 | **HoloScene: Simulation-Ready Interactive 3D Worlds from a Single Video** *(arXiv:2510.05560)* | ✋ Act | [Paper](https://arxiv.org/abs/2510.05560v1) · [Code](https://github.com/xiahongchi/HoloScene) |
| 2025 | **MetaScenes: Towards Automated Replica Creation for Real-world 3D Scans** *(arXiv:2505.02388)* | ✋ Act | [Paper](https://arxiv.org/abs/2505.02388v1) · [Code](https://github.com/meta-scenes/MetaScenes) |
| 2025 | **LiteReality: Graphics-Ready 3D Scene Reconstruction from RGB-D Scans** *(arXiv:2507.02861)* | ✋ Act | [Paper](https://arxiv.org/abs/2507.02861v3) · [Code](https://github.com/LiteReality/LiteReality) |
| 2025 | **MuJoCo Playground** *(arXiv:2502.08844)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2502.08844v1) · [Code](https://github.com/google-deepmind/mujoco_playground) |
| 2025 | **Isaac Sim**: NVIDIA Isaac Sim | 🖥️ Shared | [Paper](https://github.com/isaac-sim/IsaacSim) · [Code](https://github.com/isaac-sim/IsaacSim) |
| 2025 | **Isaac Lab: A GPU-Accelerated Simulation Framework for Multi-Modal Robot Learning** *(arXiv:2511.04831)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2511.04831v1) · [Code](https://github.com/isaac-sim/IsaacLab) |
| 2025 | **Newton: GPU-accelerated physics simulation for robotics and simulation research** | 🖥️ Shared | [Paper](https://github.com/newton-physics/newton) · [Code](https://github.com/newton-physics/newton) |
| 2025 | **MuJoCo Warp**: MuJoCo Warp (MJWarp) | 🖥️ Shared | [Paper](https://github.com/google-deepmind/mujoco_warp) · [Code](https://github.com/google-deepmind/mujoco_warp) |
| 2025 | **RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation** *(arXiv:2506.18088)* | ✋ Act | [Paper](https://arxiv.org/abs/2506.18088v2) · [Code](https://github.com/RoboTwin-Platform/RoboTwin) |
| 2025 | **DemoGen: Synthetic Demonstration Generation for Data-Efficient Visuomotor Policy Learning** *(arXiv:2502.16932)* | ✋ Act | [Paper](https://arxiv.org/abs/2502.16932v1) · [Code](https://github.com/TEA-Lab/DemoGen) |
| 2025 | **Real2Render2Real: Scaling Robot Data Without Dynamics Simulation or Robot Hardware** *(arXiv:2505.09601)* | ✋ Act | [Paper](https://arxiv.org/abs/2505.09601v1) · [Code](https://github.com/uynitsuj/real2render2real) |
| 2025 | **IGen: Scalable Data Generation for Robot Learning from Open-World Images** *(arXiv:2512.01773)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2512.01773v2) |
| 2025 | **Ctrl-World: A Controllable Generative World Model for Robot Manipulation** *(arXiv:2510.10125)* | ✋ Act | [Paper](https://arxiv.org/abs/2510.10125v3) · [Code](https://github.com/Robert-gyj/Ctrl-World) |
| 2025 | **Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation** *(arXiv:2508.05635)* | ✋ Act | [Paper](https://arxiv.org/abs/2508.05635v3) · [Code](https://github.com/AgiBotTech/Genie-Envisioner-V1) |
| 2025 | **DreamGen: Unlocking Generalization in Robot Learning through Video World Models** *(arXiv:2505.12705)* | ✋ Act | [Paper](https://arxiv.org/abs/2505.12705v2) · [Code](https://github.com/NVIDIA/GR00T-Dreams) |
| 2025 | **TesserAct: Learning 4D Embodied World Models** *(arXiv:2504.20995)* | ✋ Act | [Paper](https://arxiv.org/abs/2504.20995v1) · [Code](https://github.com/UMass-Embodied-AGI/TesserAct) |
| 2025 | **Cosmos**: Cosmos World Foundation Model Platform for Physical AI | ✋ Act | [Paper](https://arxiv.org/abs/2501.03575) · [Code](https://github.com/nvidia-cosmos/cosmos-predict1) |
| 2024 | **Holodeck: Language Guided Generation of 3D Embodied AI Environments** *(CVPR)* | ✋ Act | [Paper](https://arxiv.org/abs/2312.09067) · [Code](https://github.com/allenai/Holodeck) |
| 2024 | **Gen3DSR: Generalizable 3D Scene Reconstruction via Divide and Conquer from a Single View** *(arXiv:2404.03421)* | ✋ Act | [Paper](https://arxiv.org/abs/2404.03421v2) · [Code](https://github.com/AndreeaDogaru/Gen3DSR) |
| 2024 | **URDFormer: A Pipeline for Constructing Articulated Simulation Environments from Real-World Images** *(arXiv:2405.11656)* | ✋ Act | [Paper](https://arxiv.org/abs/2405.11656v3) · [Code](https://github.com/WEIRDLabUW/urdformer) |
| 2024 | **ACDC**: Automated Creation of Digital Cousins for Robust Policy Learning *(arXiv:2410.07408)* | ✋ Act | [Paper](https://arxiv.org/abs/2410.07408v3) · [Code](https://github.com/cremebrule/digital-cousins) |
| 2024 | **PhyRecon: Physically Plausible Neural Scene Reconstruction** *(arXiv:2404.16666)* | ✋ Act | [Paper](https://arxiv.org/abs/2404.16666v4) · [Code](https://github.com/PhyRecon/PhyRecon) |
| 2024 | **RialTo**: Reconciling Reality through Simulation: A Real-to-Sim-to-Real Approach for Robust Manipulation *(arXiv:2403.03949)* | ✋ Act | [Paper](https://arxiv.org/abs/2403.03949v3) · [Code](https://github.com/real-to-sim-to-real/RialToPolicyLearning) |
| 2024 | **MesonGS: Post-training Compression of 3D Gaussians via Efficient Attribute Transformation** *(ECCV)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2409.09756) · [Code](https://github.com/ShuzhaoXie/MesonGS) |
| 2024 | **SizeGS: Size-aware Compression of 3D Gaussian Splatting via Mixed Integer Programming** *(arXiv:2412.05808)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2412.05808v2) · [Code](https://github.com/mmlab-sigs/SizeGS) |
| 2024 | **ManiSkill3: GPU Parallelized Robotics Simulation and Rendering for Generalizable Embodied AI** *(arXiv:2410.00425)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2410.00425v2) · [Code](https://github.com/mani-skill/ManiSkill) |
| 2024 | **GIPC: Fast and Stable Gauss-Newton Optimization of IPC Barrier Energy** *(ACM Transactions on Graphics)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2308.09400) · [Code](https://github.com/KemengHuang/GPU_IPC) |
| 2024 | **VBD**: Vertex Block Descent *(ACM Transactions on Graphics)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2403.06321) · [Code](https://github.com/AnkaChan/Gaia) |
| 2024 | **RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots** *(arXiv:2406.02523)* | ✋ Act | [Paper](https://arxiv.org/abs/2406.02523v1) · [Code](https://github.com/robocasa/robocasa) |
| 2024 | **DexMimicGen: Automated Data Generation for Bimanual Dexterous Manipulation via Imitation Learning** *(arXiv:2410.24185)* | ✋ Act | [Paper](https://arxiv.org/abs/2410.24185v2) · [Code](https://github.com/NVlabs/dexmimicgen) |
| 2024 | **SkillMimicGen: Automated Demonstration Generation for Efficient Skill Learning and Deployment** *(arXiv:2410.18907)* | ✋ Act | [Paper](https://arxiv.org/abs/2410.18907v1) · [Code](https://github.com/isaac-sim/IsaacLab) |
| 2024 | **UniSim**: Learning Interactive Real-World Simulators *(ICLR)* | ✋ Act | [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/file/c4d66eae503694424123b93ac0fbaf17-Paper-Conference.pdf) |
| 2024 | **IRASim: A Fine-Grained World Model for Robot Manipulation** *(arXiv:2406.14540)* | ✋ Act | [Paper](https://arxiv.org/abs/2406.14540v2) · [Code](https://github.com/bytedance/IRASim) |
| 2023 | **ObjectSDF++: Improved Object-Compositional Neural Implicit Surfaces** *(arXiv:2308.07868)* | ✋ Act | [Paper](https://arxiv.org/abs/2308.07868v2) · [Code](https://github.com/QianyiWu/objectsdf_plus) |
| 2023 | **3D Gaussian Splatting**: 3D Gaussian Splatting for Real-Time Radiance Field Rendering *(ACM Transactions on Graphics)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2308.04079) · [Code](https://github.com/graphdeco-inria/gaussian-splatting) |
| 2023 | **Orbit: A Unified Simulation Framework for Interactive Robot Learning Environments** *(ICRA)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2301.04195) · [Code](https://github.com/isaac-sim/IsaacLab) |
| 2023 | **GenSim: Generating Robotic Simulation Tasks via Large Language Models** *(arXiv:2310.01361)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2310.01361v2) · [Code](https://github.com/liruiw/GenSim) |
| 2023 | **RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation** *(arXiv:2311.01455)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2311.01455v3) · [Code](https://github.com/Genesis-Embodied-AI/RoboGen) |
| 2023 | **MimicGen: A Data Generation System for Scalable Robot Learning using Human Demonstrations** *(CoRL)* | ✋ Act | [Paper](https://proceedings.mlr.press/v229/mandlekar23a.html) · [Code](https://github.com/NVlabs/mimicgen) |
| 2023 | **ROSIE**: Scaling Robot Learning with Semantically Imagined Experience *(arXiv:2302.11550)* | ✋ Act | [Paper](https://arxiv.org/abs/2302.11550v1) |
| 2023 | **GenAug: Retargeting behaviors to unseen situations via Generative Augmentation** *(arXiv:2302.06671)* | ✋ Act | [Paper](https://arxiv.org/abs/2302.06671v2) · [Code](https://github.com/genaug/genaug) |
| 2022 | **ABD**: Affine Body Dynamics: Fast, Stable and Intersection-Free Simulation of Stiff Materials *(ACM Transactions on Graphics)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2201.10022) |
| 2022 | **Warp: A High-performance Python Framework for GPU Simulation and Graphics** | 🖥️ Shared | [Paper](https://github.com/NVIDIA/warp) · [Code](https://github.com/NVIDIA/warp) |
| 2022 | **CoACD**: Approximate Convex Decomposition for 3D Meshes with Collision-Aware Concavity and Tree Search *(ACM Transactions on Graphics)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2205.02961) · [Code](https://github.com/SarahWeiii/CoACD) |
| 2021 | **Isaac Gym: High Performance GPU-Based Physics Simulation For Robot Learning** *(arXiv:2108.10470)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2108.10470v2) · [Code](https://github.com/isaac-sim/IsaacGymEnvs) |
| 2021 | **C-IPC**: Codimensional Incremental Potential Contact *(ACM Transactions on Graphics)* | 🖥️ Shared | [Paper](https://doi.org/10.1145/3450626.3459767) · [Code](https://github.com/ipc-sim/Codim-IPC) |
| 2020 | **IPC**: Incremental Potential Contact: Intersection- and Inversion-Free, Large-Deformation Dynamics *(ACM Transactions on Graphics)* | 🖥️ Shared | [Paper](https://doi.org/10.1145/3386569.3392425) · [Code](https://github.com/ipc-sim/IPC) |
| 2012 | **MuJoCo: A Physics Engine for Model-Based Control** *(IROS)* | 🖥️ Shared | [Paper](https://doi.org/10.1109/IROS.2012.6386109) · [Code](https://github.com/google-deepmind/mujoco) |

### 1.3 Supervision

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **LeRobot: An Open-Source Library for End-to-End Robot Learning** *(arXiv:2602.22818)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2602.22818v1) · [Code](https://github.com/huggingface/lerobot) |
| 2025 | **ECoT**: Robotic Control via Embodied Chain-of-Thought Reasoning *(CoRL)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://proceedings.mlr.press/v270/zawalski25a.html) · [Code](https://github.com/MichalZawalski/embodied-CoT) |
| 2025 | **DemInf**: Robot Data Curation with Mutual Information Estimators *(arXiv:2502.08623)* | ✋ Act | [Paper](https://arxiv.org/abs/2502.08623v3) · [Code](https://github.com/jhejna/demonstration-information) |
| 2025 | **CUPID: Curating Data your Robot Loves with Influence Functions** *(arXiv:2506.19121)* | ✋ Act | [Paper](https://arxiv.org/abs/2506.19121v2) · [Code](https://github.com/agiachris/cupid) |
| 2025 | **DataMIL: Selecting Data for Robot Imitation Learning with Datamodels** *(arXiv:2505.09603)* | ✋ Act | [Paper](https://arxiv.org/abs/2505.09603v2) · [Code](https://github.com/UT-Austin-RobIn/datamil) |
| 2024 | **LAPA**: Latent Action Pretraining from Videos *(arXiv:2410.11758)* | ✋ Act | [Paper](https://arxiv.org/abs/2410.11758v2) · [Code](https://github.com/LatentActionPretraining/LAPA) |
| 2024 | **AHA: A Vision-Language-Model for Detecting and Reasoning Over Failures in Robotic Manipulation** *(arXiv:2410.00371)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2410.00371v1) · [Code](https://github.com/NVlabs/AHA) |
| 2024 | **Re-Mix: Optimizing Data Mixtures for Large Scale Imitation Learning** *(arXiv:2408.14037)* | ✋ Act | [Paper](https://arxiv.org/abs/2408.14037v1) · [Code](https://github.com/jhejna/remix) |
| 2024 | **SOAR**: Autonomous Improvement of Instruction Following Skills via Foundation Models *(arXiv:2407.20635)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2407.20635v2) · [Code](https://github.com/rail-berkeley/soar) |
| 2023 | **RoboVQA: Multimodal Long-Horizon Reasoning for Robotics** *(arXiv:2311.00899)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2311.00899v1) · [Code](https://github.com/google-deepmind/robovqa) |
| 2023 | **SuccessVQA**: Vision-Language Models as Success Detectors *(arXiv:2303.07280)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2303.07280v1) |
| 2023 | **REFLECT: Summarizing Robot Experiences for Failure Explanation and Correction** *(CoRL)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://proceedings.mlr.press/v229/liu23g.html) · [Code](https://github.com/real-stanford/reflect) |
| 2022 | **DIAL**: Robotic Skill Acquisition via Instruction Augmentation with Vision-Language Models *(arXiv:2211.11736)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2211.11736v3) |
| 2022 | **Sirius**: Robot Learning on the Job: Human-in-the-Loop Autonomy and Learning During Deployment *(arXiv:2211.08416)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2211.08416v3) · [Code](https://github.com/UT-Austin-RPL/sirius) |
| 2021 | **RLDS: an Ecosystem to Generate, Share and Use Datasets in Reinforcement Learning** *(arXiv:2111.02767)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2111.02767v1) · [Code](https://github.com/google-research/rlds) |
| 2017 | **HER**: Hindsight Experience Replay *(arXiv:1707.01495)* | 🧠 Mind | [Paper](https://arxiv.org/abs/1707.01495v3) · [Code](https://github.com/openai/baselines/tree/master/baselines/her) |
| — | **RoboAnnotatorX** | 🧠 Mind | [Paper](https://roboannotatex.github.io/) |
| — | **TREAD** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2606.10918) |
| — | **RoboInter** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2602.09973) |
| — | **ATHENA** | ✋ Act | [Paper](https://arxiv.org/abs/2606.16208) |
| — | **SCIZOR** | ✋ Act | [Paper](https://ut-austin-rpl.github.io/SCIZOR/) |
| — | **SiMDex** | ✋ Act | [Paper](https://arxiv.org/abs/2608.04196) |
| — | **RoboDrop** | ✋ Act | [Paper](https://arxiv.org/abs/2609.10021) |

---

## 2. Model

Architectures and state/action representations, demonstration/outcome training and adaptation, and real-time inference and rollout selection.

### 2.1 Architecture & Representation

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **Robometer: Scaling General-Purpose Robotic Reward Models via Trajectory Comparisons** *(arXiv:2603.02115)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2603.02115v2) · [Code](https://github.com/robometer/robometer) |
| 2026 | **Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning** | ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2601.16163) · [Code](https://github.com/NVlabs/cosmos-policy) |
| 2026 | **MEM: Multi-Scale Embodied Memory for Vision Language Action Models** | 🧠 Mind | [Paper](https://arxiv.org/abs/2603.03596) |
| 2026 | **RoboStream: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics** *(arXiv:2603.12939)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2603.12939v2) · [Code](https://github.com/yu2hi13/RoboStream) |
| 2026 | **ChainVLA: Chaining Vision-Language-Action Queries through a Unified Execution State for Long-Horizon Manipulation** *(arXiv:2608.02326)* | 🧠 Mind · ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/html/2608.02326v2) |
| 2025 | **Helix: A Vision-Language-Action Model for Generalist Humanoid Control** | 🧠 Mind · ✋ Act | [Paper](https://www.figure.ai/news/helix) |
| 2025 | **π0.5: a Vision-Language-Action Model with Open-World Generalization** *(arXiv:2504.16054)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2504.16054v1) · [Code](https://github.com/Physical-Intelligence/openpi) |
| 2025 | **Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models** *(arXiv:2502.19417)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2502.19417v2) |
| 2025 | **GR00T N1: An Open Foundation Model for Generalist Humanoid Robots** *(arXiv:2503.14734)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2503.14734v2) · [Code](https://github.com/NVIDIA/Isaac-GR00T) |
| 2025 | **SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2506.01844) |
| 2025 | **Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer** | 🧠 Mind · ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2510.03342) |
| 2025 | **WorldVLA: Towards Autoregressive Action World Model** *(arXiv:2506.21539)* | 🧠 Mind · ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2506.21539) |
| 2025 | **FAST: Efficient Action Tokenization for Vision-Language-Action Models** *(arXiv:2501.09747)* | ✋ Act | [Paper](https://arxiv.org/abs/2501.09747v1) · [Code](https://huggingface.co/physical-intelligence/fast) |
| 2025 | **MemoryVLA: Perceptual-Cognitive Memory in Vision-Language-Action Models for Robotic Manipulation** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2508.19236) |
| 2024 | **OpenVLA: An Open-Source Vision-Language-Action Model** *(arXiv:2406.09246)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2406.09246v3) · [Code](https://github.com/openvla/openvla) |
| 2024 | **Octo: An Open-Source Generalist Robot Policy** *(arXiv:2405.12213)* | ✋ Act · 🧠 Mind | [Paper](https://arxiv.org/abs/2405.12213v2) · [Code](https://github.com/octo-models/octo) |
| 2024 | **π0: A Vision-Language-Action Flow Model for General Robot Control** *(arXiv:2410.24164)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2410.24164v4) · [Code](https://github.com/Physical-Intelligence/openpi) |
| 2024 | **DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning** *(arXiv:2411.04983)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2411.04983v2) · [Code](https://github.com/gaoyuezhou/dino_wm) |
| 2024 | **CogACT: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2411.19650) |
| 2024 | **RDT-1B: a Diffusion Foundation Model for Bimanual Manipulation** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2410.07864) |
| 2024 | **ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation** *(arXiv:2409.01652)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2409.01652v2) · [Code](https://github.com/huangwl18/ReKep) |
| 2024 | **HiRT: Enhancing Robotic Control with Hierarchical Robot Transformers** *(arXiv:2410.05273)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2410.05273) |
| 2023 | **VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models** *(arXiv:2307.05973)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2307.05973v2) · [Code](https://github.com/huangwl18/VoxPoser) |
| — | **RT-2** | 🧠 Mind · ✋ Act | [Paper](https://proceedings.mlr.press/v229/zitkovich23a.html) |
| — | **VQ-BeT** | ✋ Act | [Paper](https://arxiv.org/abs/2403.03181) |
| — | **CoT-VLA** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2503.22020) |
| — | **PerAct** | ✋ Act | [Paper](https://proceedings.mlr.press/v205/shridhar23a.html) |
| — | **HPT** | ✋ Act | [Paper](https://arxiv.org/abs/2409.20537) |
| — | **DP3** | ✋ Act | [Paper](https://arxiv.org/abs/2403.03954) |

### 2.2 Training & Adaptation

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **RoboReward: General-Purpose Vision-Language Reward Models for Robotics** *(arXiv:2601.00675)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2601.00675v2) |
| 2026 | **Robometer: Scaling General-Purpose Robotic Reward Models via Trajectory Comparisons** *(arXiv:2603.02115)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2603.02115v2) · [Code](https://github.com/robometer/robometer) |
| 2026 | **eVTA_0**: Demonstration-Free Success-Probability Reward Learning for Generalist Robot Policies *(arXiv:2609.33653)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2609.33653v1) · [Code](https://github.com/duowuyms/eVTA0) |
| 2025 | **RECAP**: π*0.6: a VLA That Learns From Experience *(arXiv:2511.14759)* | ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2511.14759v2) |
| 2025 | **π0.5: a Vision-Language-Action Model with Open-World Generalization** *(arXiv:2504.16054)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2504.16054v1) · [Code](https://github.com/Physical-Intelligence/openpi) |
| 2025 | **TS-DP: Reinforcement Speculative Decoding For Temporal Adaptive Diffusion Policy Acceleration** *(arXiv:2512.15773)* | ✋ Act | [Paper](https://arxiv.org/abs/2512.15773v1) · [Code](https://github.com/ChildTang/TS-DP) |
| 2025 | **OpenVLA-OFT**: Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success *(arXiv:2502.19645)* | ✋ Act | [Paper](https://arxiv.org/abs/2502.19645v2) · [Code](https://github.com/moojink/openvla-oft) |
| 2024 | **DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning** *(arXiv:2411.04983)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2411.04983v2) · [Code](https://github.com/gaoyuezhou/dino_wm) |
| 2024 | **SERL: A Software Suite for Sample-Efficient Robotic Reinforcement Learning** *(arXiv:2401.16013)* | ✋ Act | [Paper](https://arxiv.org/abs/2401.16013v4) · [Code](https://github.com/rail-berkeley/serl) |
| 2024 | **Octo: An Open-Source Generalist Robot Policy** *(arXiv:2405.12213)* | ✋ Act | [Paper](https://arxiv.org/abs/2405.12213v2) · [Code](https://github.com/octo-models/octo) |
| 2024 | **ICRT**: In-Context Imitation Learning via Next-Token Prediction *(arXiv:2408.15980)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2408.15980v2) · [Code](https://github.com/Max-Fu/icrt) |
| 2023 | **ACT**: Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware *(arXiv:2304.13705)* | ✋ Act | [Paper](https://arxiv.org/abs/2304.13705v1) · [Code](https://github.com/tonyzhaozh/act) |
| 2023 | **Diffusion Policy: Visuomotor Policy Learning via Action Diffusion** *(arXiv:2303.04137)* | ✋ Act | [Paper](https://arxiv.org/abs/2303.04137v5) · [Code](https://github.com/real-stanford/diffusion_policy) |
| 2023 | **VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models** *(arXiv:2307.05973)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2307.05973v2) · [Code](https://github.com/huangwl18/VoxPoser) |
| 2023 | **LIBERO baselines**: LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning *(arXiv:2306.03310)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2306.03310v2) · [Code](https://github.com/Lifelong-Robot-Learning/LIBERO) |
| 2023 | **RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation** *(arXiv:2306.11706)* | ✋ Act | [Paper](https://arxiv.org/abs/2306.11706v2) |
| — | **HIL-SERL** | ✋ Act | [Paper](https://arxiv.org/abs/2410.21845) |
| — | **ConRFT** | ✋ Act | [Paper](https://arxiv.org/abs/2502.05450) |
| — | **TT-VLA** | ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2601.06748) |
| — | **TAIL** | ✋ Act | [Paper](https://arxiv.org/abs/2310.05905) |
| — | **ReVLA** | ✋ Act | [Paper](https://arxiv.org/abs/2409.15250) |
| — | **X-VLA** | ✋ Act | [Paper](https://arxiv.org/abs/2510.10274) |

### 2.3 Inference & Selection

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **Robometer: Scaling General-Purpose Robotic Reward Models via Trajectory Comparisons** *(arXiv:2603.02115)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2603.02115v2) · [Code](https://github.com/robometer/robometer) |
| 2026 | **Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning** | ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2601.16163) · [Code](https://github.com/NVlabs/cosmos-policy) |
| 2026 | **ChunkTrust: Adapting Execution Horizons for Robot Policies with Action-Expert Evidence** *(arXiv:2609.39754)* | ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/html/2609.39754v2) |
| 2026 | **DreamZero**: World Action Models are Zero-shot Policies | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2602.15922) |
| 2026 | **Test-time Sparsity**: Test-time Sparsity for Extreme Fast Action Diffusion *(arXiv:2605.13316)* | ✋ Act | [Paper](https://arxiv.org/abs/2605.13316) |
| 2025 | **OpenVLA-OFT**: Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success *(arXiv:2502.19645)* | ✋ Act | [Paper](https://arxiv.org/abs/2502.19645v2) · [Code](https://github.com/moojink/openvla-oft) |
| 2025 | **RTC**: Real-Time Execution of Action Chunking Flow Policies *(NeurIPS)* | ✋ Act | [Paper](https://papers.nips.cc/paper_files/paper/2025/hash/300ccb2187dedd4edcc07f7e76d8e553-Abstract-Conference.html) · [Code](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) |
| 2025 | **TS-DP: Reinforcement Speculative Decoding For Temporal Adaptive Diffusion Policy Acceleration** *(arXiv:2512.15773)* | ✋ Act | [Paper](https://arxiv.org/abs/2512.15773v1) · [Code](https://github.com/ChildTang/TS-DP) |
| 2025 | **SP-VLA: A Joint Model Scheduling and Token Pruning Approach for VLA Model Acceleration** *(arXiv:2506.12723)* | ✋ Act | [Paper](https://arxiv.org/abs/2506.12723v3) · [Code](https://github.com/ChildTang/SP-VLA) |
| 2025 | **BAC**: Block-wise Adaptive Caching for Accelerating Diffusion Policy *(arXiv:2506.13456)* | ✋ Act | [Paper](https://arxiv.org/html/2506.13456v2) |
| 2025 | **V-JEPA 2-AC**: V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2506.09985) |
| 2024 | **ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation** *(arXiv:2409.01652)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2409.01652v2) · [Code](https://github.com/huangwl18/ReKep) |
| 2024 | **DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning** *(arXiv:2411.04983)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2411.04983v2) · [Code](https://github.com/gaoyuezhou/dino_wm) |
| 2024 | **OpenVLA: An Open-Source Vision-Language-Action Model** *(arXiv:2406.09246)* | ✋ Act | [Paper](https://arxiv.org/abs/2406.09246v3) · [Code](https://github.com/openvla/openvla) |
| 2024 | **π0: A Vision-Language-Action Flow Model for General Robot Control** *(arXiv:2410.24164)* | ✋ Act | [Paper](https://arxiv.org/abs/2410.24164v4) · [Code](https://github.com/Physical-Intelligence/openpi) |
| 2023 | **Diffusion Policy: Visuomotor Policy Learning via Action Diffusion** *(arXiv:2303.04137)* | ✋ Act | [Paper](https://arxiv.org/abs/2303.04137v5) · [Code](https://github.com/real-stanford/diffusion_policy) |

---

## 3. Harness

Capability orchestration and skill contracts, external state tracking with monitoring and recovery, and runtime serving systems.

### 3.1 Orchestration & Skills

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents** *(arXiv:2607.08448)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2607.08448) |
| 2026 | **RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning** *(arXiv:2607.18060)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2607.18060) |
| 2026 | **AGP**: Agent as Policy for Robotic Manipulation *(arXiv:2609.12541)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2609.12541) |
| 2026 | **Show-Harness: Just a VLM Agent Can Play Robots** *(arXiv:2609.10522)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2609.10522) |
| 2026 | **AMP1**: On Agentic Manipulation Policies *(arXiv:2611.09892)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2611.09892) |
| 2026 | **CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation** *(arXiv:2603.22435)* | 🧠 Mind · ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2603.22435) |
| 2026 | **ASPIRE: Agentic Skills Discovery for Robotics** *(arXiv:2607.00272)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2607.00272) |
| 2025 | **CoBel-World: Harnessing LLM Reasoning to Build a Collaborative Belief World for Optimizing Embodied Multi-Agent Collaboration** *(arXiv:2509.21981)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2509.21981v1) · [Code](https://anonymous.4open.science/r/CoBel_World) |
| 2025 | **CATP-LLM: Empowering Large Language Models for Cost-Aware Tool Planning** *(ICCV)* | 🖥️ Shared | [Paper](https://openaccess.thecvf.com/content/ICCV2025/papers/Wu_CATP-LLM_Empowering_Large_Language_Models_for_Cost-Aware_Tool_Planning_ICCV_2025_paper.pdf) · [Code](https://github.com/duowuyms/OpenCATP-LLM) |
| 2025 | **SP-VLA: A Joint Model Scheduling and Token Pruning Approach for VLA Model Acceleration** *(arXiv:2506.12723)* | ✋ Act | [Paper](https://arxiv.org/abs/2506.12723v3) · [Code](https://github.com/ChildTang/SP-VLA) |
| 2025 | **Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models** *(arXiv:2502.19417)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2502.19417v2) |
| 2025 | **HAMSTER: Hierarchical Action Models For Open-World Robot Manipulation** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2502.05485) · [Code](https://github.com/liyi14/HAMSTER_beta) |
| 2023 | **SayCan**: Do As I Can, Not As I Say: Grounding Language in Robotic Affordances *(CoRL)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://proceedings.mlr.press/v205/ichter23a.html) · [Code](https://github.com/google-research/google-research/tree/master/saycan) |
| 2023 | **ProgPrompt: Generating Situated Robot Task Plans using Large Language Models** *(ICRA)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://doi.org/10.1109/ICRA48891.2023.10161317) · [Code](https://github.com/NVlabs/progprompt-vh) |
| 2023 | **Code as Policies: Language Model Programs for Embodied Control** *(ICRA)* | 🧠 Mind · 🔄 Mind2Act · ✋ Act | [Paper](https://code-as-policies.github.io/) · [Code](https://github.com/google-research/google-research/tree/master/code_as_policies) |
| 2023 | **VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models** *(arXiv:2307.05973)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2307.05973v2) · [Code](https://github.com/huangwl18/VoxPoser) |
| 2020 | **PDDLStream: Integrating Symbolic Planners and Blackbox Samplers via Optimistic Adaptive Planning** *(Proceedings of the Internation...)* | 🧠 Mind · ✋ Act | [Paper](https://doi.org/10.1609/icaps.v30i1.6739) · [Code](https://github.com/caelan/pddlstream) |
| — | **RoCo** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2307.04738) |
| — | **SayPlan** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2307.06135) |
| — | **RoboScript** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2402.14623) |
| — | **RoboHarness** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2607.18060) |
| — | **Inner Monologue** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2207.05608) |
| — | **MALMM** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2411.17636) |
| — | **CoPa** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2403.08248) |
| — | **MOKA** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2403.03174) |
| — | **OK-Robot** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2401.12202) |
| — | **PIVOT** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2402.07872) |

### 3.2 State, Monitoring & Recovery

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **RoboStream: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics** *(arXiv:2603.12939)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2603.12939v2) · [Code](https://github.com/yu2hi13/RoboStream) |
| 2026 | **RoboHarn-Evo: Evolving Hierarchical Physical Knowledge for Self-Improving Robotic Manipulation** *(arXiv:2609.37583)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/html/2609.37583v2) |
| 2025 | **Code-as-Monitor: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection** *(CVPR)* | 🔄 Mind2Act | [Paper](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhou_Code-as-Monitor_Constraint-aware_Visual_Programming_for_Reactive_and_Proactive_Robotic_Failure_CVPR_2025_paper.pdf) |
| 2024 | **Statler: State-Maintaining Language Models for Embodied Reasoning** *(ICRA)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2306.17840v4) · [Code](https://github.com/ripl/statler) |
| 2024 | **ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning** *(ICRA)* | 🧠 Mind | [Paper](https://concept-graphs.github.io/) · [Code](https://github.com/concept-graphs/concept-graphs) |
| 2024 | **DROC**: Distilling and Retrieving Generalizable Knowledge for Robot Manipulation via Language Corrections *(ICRA)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2311.10678v2) · [Code](https://github.com/Stanford-ILIAD/droc) |
| 2024 | **DoReMi: Grounding Language Model by Detecting and Recovering from Plan-Execution Misalignment** *(IROS)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2307.00329v4) |
| 2024 | **ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation** *(arXiv:2409.01652)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2409.01652v2) · [Code](https://github.com/huangwl18/ReKep) |
| 2023 | **Inner Monologue: Embodied Reasoning through Planning with Language Models** *(CoRL)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://proceedings.mlr.press/v205/huang23c.html) |
| 2023 | **SuccessVQA**: Vision-Language Models as Success Detectors *(arXiv:2303.07280)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2303.07280v1) |
| 2023 | **REFLECT: Summarizing Robot Experiences for Failure Explanation and Correction** *(CoRL)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://proceedings.mlr.press/v229/liu23g.html) · [Code](https://github.com/real-stanford/reflect) |
| 2023 | **KnowNo**: Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners *(CoRL)* | 🧠 Mind | [Paper](https://proceedings.mlr.press/v229/ren23a.html) · [Code](https://github.com/google-research/google-research/tree/master/language_model_uncertainty) |
| 2013 | **KnowRob: A Knowledge Processing Infrastructure for Cognition-Enabled Robots** *(IJRR)* | 🧠 Mind | [Paper](https://journals.sagepub.com/doi/10.1177/0278364913481635) · [Code](https://github.com/knowrob/knowrob) |
| — | **MemER** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2510.20328) |
| — | **RoboEXP** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2402.15487) |
| — | **EmbodiedRAG** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2410.23968) |
| — | **RoboMemory** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2508.01415) |
| — | **FailSafe** | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2510.01642) |
| — | **SAFE** | ✋ Act | [Paper](https://arxiv.org/abs/2506.09937) |
| — | **Sentinel** | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2410.04640) |

### 3.3 Runtime System

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **RoboECC: Multi-Factor-Aware Edge-Cloud Collaborative Deployment for VLA Models** *(arXiv:2603.20711)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2603.20711v2) · [Code](https://github.com/zhengzihaoPKU/RoboECC) |
| 2026 | **ROSA: A Robotics Foundation Model Serving System for Robot Factories** *(arXiv:2607.01088)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2607.01088v1) |
| 2026 | **OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies** *(arXiv:2610.02459)* | 🧠 Mind · ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2610.02459) |
| 2025 | **SkyML: A MLaaS Federation Design for Multicloud-Based Multimedia Analytics** *(IEEE Transactions on Multimedia)* | 🖥️ Shared | [Paper](https://doi.org/10.1109/TMM.2024.3521768) · [Code](https://github.com/ShuzhaoXie/Armol) |
| 2025 | **RTC**: Real-Time Execution of Action Chunking Flow Policies *(NeurIPS)* | ✋ Act | [Paper](https://papers.nips.cc/paper_files/paper/2025/hash/300ccb2187dedd4edcc07f7e76d8e553-Abstract-Conference.html) · [Code](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) |
| 2025 | **DICE: Staleness-Centric Optimizations for Parallel Diffusion MoE Inference** *(ICCV)* | 🖥️ Shared | [Paper](https://openaccess.thecvf.com/content/ICCV2025/papers/Luo_DICE_Staleness-Centric_Optimizations_for_Parallel_Diffusion_MoE_Inference_ICCV_2025_paper.pdf) · [Code](https://github.com/Cobalt-27/DICE) |
| 2025 | **CompactFusion**: Accelerating Parallel Diffusion Model Serving with Residual Compression *(NeurIPS)* | 🖥️ Shared | [Paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c1397359f98b2f6b4e6b980dc7e935f8-Abstract-Conference.html) · [Code](https://github.com/Cobalt-27/CompactFusion) |
| 2024 | **FogROS2-FT: Fault Tolerant Cloud Robotics** *(IROS)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2412.05408v1) · [Code](https://github.com/KeplerC/FogROS2-FT) |
| 2024 | **AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents** | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2401.12963) |
| 2024 | **JointConfig**: Adaptive Joint Configuration Optimization for Collaborative Inference in Edge-Cloud Systems *(Science China Information Sciences)* | 🖥️ Shared | [Paper](https://link.springer.com/article/10.1007/s11432-023-3957-4) |
| 2023 | **FogROS2: An Adaptive Platform for Cloud and Fog Robotics Using ROS 2** *(ICRA)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2205.09778v3) · [Code](https://github.com/BerkeleyAutomation/FogROS2) |
| 2023 | **JAVP: Joint-Aware Video Processing with Edge-Cloud Collaboration for DNN Inference** *(ACM MM)* | 🖥️ Shared | [Paper](https://pages.mmlab.top/publications/mm23-JAVP.pdf) |
| 2022 | **ROS 2**: Robot Operating System 2: Design, Architecture, and Uses in the Wild *(Science Robotics)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2211.07752) |
| 2022 | **ARMOL**: Cost Effective MLaaS Federation: A Combinatorial Reinforcement Learning Approach *(IEEE INFOCOM)* | 🖥️ Shared | [Paper](https://doi.org/10.1109/INFOCOM48880.2022.9796701) |
| 2021 | **A2**: Joint Model and Data Adaptation for Cloud Inference Serving *(IEEE RTSS)* | 🖥️ Shared | [Paper](https://hub.hku.hk/handle/10722/317992) |
| 2018 | **JALAD: Joint Accuracy- and Latency-Aware Deep Structure Decoupling for Edge-Cloud Execution** *(arXiv:1812.10027)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/1812.10027) |
| — | **CloudGripper** | 🖥️ Shared | [Paper](https://arxiv.org/abs/2309.12786) |
| — | **XPolicyLab** | 🖥️ Shared | [Paper](https://arxiv.org/abs/2608.09892v3) |

---

## 4. Evaluation

Capability coverage suites, dynamic and counterfactual protocols, and progress/recovery metrics anchored by the Mind2Act Evidence Ladder.

### 4.1 Capability Coverage

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **LIBERO-CF**: When Vision Overrides Language: Evaluating and Mitigating Counterfactual Failures in VLAs *(arXiv:2602.17659)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2602.17659v2) · [Code](https://github.com/yuffish/VLA-CF) |
| 2026 | **Spa-Bench: A Real-Robot Benchmark for Spatial Grounding in Vision-Language-Action Models** *(arXiv:2610.12696)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2610.12696v1) · [Code](https://github.com/justintiensmith/Spa-Bench) |
| 2026 | **GeoMIND: A Benchmark for Spatial Understanding in Robotic Manipulation** *(arXiv:2611.12175)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2611.12175v1) |
| 2026 | **RoboMME: Benchmarking and Understanding Memory for Robotic Generalist Policies** *(arXiv:2603.04639)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2603.04639v3) · [Code](https://github.com/RoboMME/robomme_benchmark) |
| 2026 | **MIKASA-Robo-VLA: Benchmarking Memory in VLA Models for Long-Horizon Manipulation** *(arXiv:2610.00604)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2610.00604v1) · [Code](https://github.com/CognitiveAISystems/MIKASA-Robo) |
| 2026 | **Bench2Dex: Benchmarking Visuo-Tactile Bimanual Dexterous Manipulation Across Dexterous Hands** *(arXiv:2609.15726)* | ✋ Act | [Paper](https://arxiv.org/abs/2609.15726v1) · [Code](https://github.com/Bench2Dex/Bench2Dex) |
| 2026 | **RoboDyna**: Benchmarking Robotic Manipulation under Physically Realistic Dynamics | ✋ Act | [Paper](https://robodyna.github.io/robodyna/paper/robodyna_neurips2026_workshop.pdf) · [Code](https://github.com/RoboDyna/robodyna) |
| 2026 | **LIBERO-MAX: Do Robot Policies Adapt When the World Changes?** *(arXiv:2609.36518)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2609.36518v1) · [Code](https://github.com/liberomax/LIBERO-MAX) |
| 2026 | **Embodied Playground: A Long-Horizon Agentic Robotics Benchmark for Physical, Strategic, and Spatial Reasoning** *(arXiv:2610.27039)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2610.27039v1) · [Code](https://github.com/Winniechen2002/Embodied-Playground) |
| 2026 | **RoboCasa365: A Large-Scale Simulation Framework for Training and Benchmarking Generalist Robots** *(arXiv:2603.04356)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2603.04356) |
| 2026 | **Mind2Act World: A Diagnostic Benchmark for Embodied Mind, Physical Action, and Mind-Action Composition in Robotic Manipulation** *(arXiv:2611.26444)* | 🧠 Mind · ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2611.26444v1) · [Code](https://github.com/Mind2Act-Benchmark/Mind2Act_World) |
| 2026 | **RMBench: Memory-Dependent Robotic Manipulation Benchmark with Insights into Policy Design** *(arXiv:2603.01229)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2603.01229v4) |
| 2026 | **RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies** *(arXiv:2607.04434)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2607.04434) |
| 2026 | **RoboColiseum**: Frontier LLMs Enter the World of Robotics: A Cross-Model Evaluation on RoboColiseum *(arXiv:2610.27865)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2610.27865) |
| 2026 | **IMBench: A Benchmark for Intuitive Robotic Manipulation** *(arXiv:2607.15641)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2607.15641) |
| 2026 | **LIBERO-Plus: A Progressive Robustness Benchmark for Visual-Language-Action Models** *(CVPR)* | 🔄 Mind2Act | [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBERO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Models_CVPR_2026_paper.html) |
| 2026 | **EBench: Elemental Diagnosis of Generalist Mobile Manipulation Policies** *(arXiv:2606.18239)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2606.18239) |
| 2026 | **LongBench: Evaluating Robotic Manipulation Policies on Real-World Long-Horizon Tasks** *(arXiv:2604.16788)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2604.16788) |
| 2026 | **RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies** *(arXiv:2604.09860)* | ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2604.09860) |
| 2026 | **Embodied First Exam: An Agentic Robotics Benchmark for Coding Agents** *(Benchmark)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://www.embodied-first-exam.ai) |
| 2025 | **EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents** *(arXiv:2502.09560)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2502.09560) · [Code](https://github.com/EmbodiedBench/EmbodiedBench) |
| 2025 | **RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation** *(arXiv:2506.18088)* | ✋ Act | [Paper](https://arxiv.org/abs/2506.18088) |
| 2025 | **MoDeSuite: Robot Learning Task Suite for Benchmarking Mobile Manipulation with Deformable Objects** *(arXiv:2507.21796)* | ✋ Act | [Paper](https://arxiv.org/abs/2507.21796) |
| 2025 | **GENMANIP: LLM-driven Simulation for Generalizable Instruction-Following Manipulation** *(arXiv:2506.10966)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2506.10966) |
| 2025 | **RoboCerebra: A Large-scale Benchmark for Long-horizon Robotic Manipulation Evaluation** *(arXiv:2506.06677)* | 🧠 Mind · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2506.06677) |
| 2024 | **VLABench: A Large-Scale Benchmark for Language-Conditioned Robotics Manipulation with Long-Horizon Reasoning Tasks** *(arXiv:2412.18194)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2412.18194) |
| 2024 | **BEHAVIOR-1K: A Human-Centered, Embodied AI Benchmark with 1,000 Everyday Activities and Realistic Simulation** *(arXiv:2403.09227)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2403.09227) |
| 2023 | **LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning** *(arXiv:2306.03310)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2306.03310v2) · [Code](https://github.com/Lifelong-Robot-Learning/LIBERO) |
| 2021 | **CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks** *(arXiv:2112.03227)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2112.03227) |
| 2019 | **RLBench: The Robot Learning Benchmark & Learning Environment** *(RA-L)* | ✋ Act | [Paper](https://arxiv.org/abs/1909.12271) |

### 4.2 Protocols

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **ATOM-Bench: A Real-World Benchmark for Atomic Skills and Compositional Generalization in Manipulation Policies** *(arXiv:2606.16826)* | ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2606.16826v1) |
| 2026 | **RoboDyna**: Benchmarking Robotic Manipulation under Physically Realistic Dynamics | ✋ Act · 🔄 Mind2Act | [Paper](https://robodyna.github.io/robodyna/paper/robodyna_neurips2026_workshop.pdf) · [Code](https://github.com/RoboDyna/robodyna) |
| 2026 | **Embodied Playground: A Long-Horizon Agentic Robotics Benchmark for Physical, Strategic, and Spatial Reasoning** *(arXiv:2610.27039)* | 🧠 Mind · ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2610.27039v1) · [Code](https://github.com/Winniechen2002/Embodied-Playground) |
| 2026 | **RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments** *(arXiv:2610.10409)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2610.10409v1) · [Code](https://github.com/robotworldai/robotworld) |
| 2026 | **X2Real: an eXtensive simulation benchmark for real-world generalist policies** *(arXiv:2609.27449)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2609.27449v2) · [Code](https://github.com/X-Square-Robot/x2real) |
| 2026 | **Mind2Act World: A Diagnostic Benchmark for Embodied Mind, Physical Action, and Mind-Action Composition in Robotic Manipulation** *(arXiv:2611.26444)* | 🧠 Mind · ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2611.26444v1) · [Code](https://github.com/Mind2Act-Benchmark/Mind2Act_World) |
| 2026 | **ManipulationNet: An Infrastructure for Benchmarking Real-World Robot Manipulation with Physical Skill Challenges and Embodied Multimodal Reasoning** *(arXiv:2603.04363)* | 🖥️ Shared | [Paper](https://arxiv.org/abs/2603.04363) |
| 2026 | **LIBERO-CF**: When Vision Overrides Language: Evaluating and Mitigating Counterfactual Failures in VLAs *(arXiv:2602.17659)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2602.17659) · [Code](https://github.com/yuffish/VLA-CF) |
| 2026 | **Faster and Better?**: Faster and Better? Benchmark Bugs and Design Limitations Distort the Evaluation of Vision-Language-Action Acceleration *(arXiv:2609.37771)* | 🖥️ Shared · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2609.37771) |
| 2026 | **PhAIL: A Real-Robot VLA Benchmark and Distributional Methodology** *(arXiv:2605.29710)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2605.29710) |
| 2026 | **Colosseum V2: Benchmarking Generalization for Vision-Language-Action Models** *(arXiv:2605.27759)* | ✋ Act · 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2605.27759) |
| 2026 | **VLA-REPLICA: A Low-Cost, Reproducible Benchmark for Real-World Evaluation of Vision-Language-Action Models** *(arXiv:2605.20774)* | ✋ Act | [Paper](https://arxiv.org/abs/2605.20774) |
| 2025 | **LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization** *(arXiv:2510.03827)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2510.03827) |
| 2025 | **RoboChallenge: Large-scale Real-robot Evaluation of Embodied Policies** *(arXiv:2510.17950)* | ✋ Act | [Paper](https://arxiv.org/abs/2510.17950) |
| 2025 | **REALM: A Real-to-Sim Validated Benchmark for Generalization in Robotic Manipulation** *(arXiv:2512.19562)* | ✋ Act | [Paper](https://arxiv.org/abs/2512.19562) |
| 2024 | **SimplerEnv**: Evaluating Real-World Robot Manipulation Policies in Simulation *(arXiv:2405.05941)* | ✋ Act | [Paper](https://arxiv.org/abs/2405.05941) |
| 2024 | **THE COLOSSEUM: A Benchmark for Evaluating Generalization for Robotic Manipulation** *(RSS)* | ✋ Act | [Paper](https://arxiv.org/abs/2402.08191) |
| — | **RoboWM-Bench** | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2604.19092) |

### 4.3 Metrics & Evidence Ladder

| Year | Work & Title | Focus | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments** *(arXiv:2610.10409)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2610.10409v1) · [Code](https://github.com/robotworldai/robotworld) |
| 2026 | **SoftVTBench: A Deformation-Aware Visuo-Tactile Dataset and Benchmark for Deformable-Object Manipulation** *(arXiv:2608.18701)* | ✋ Act | [Paper](https://arxiv.org/abs/2608.18701v1) · [Code](https://github.com/TuojingAI/SoftVTBench) |
| 2026 | **X2Real: an eXtensive simulation benchmark for real-world generalist policies** *(arXiv:2609.27449)* | 🧠 Mind · ✋ Act | [Paper](https://arxiv.org/abs/2609.27449v2) · [Code](https://github.com/X-Square-Robot/x2real) |
| 2026 | **PRM-as-a-Judge: A Dense Evaluation Paradigm for Fine-Grained Robotic Auditing** *(arXiv:2603.21669)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2603.21669v1) · [Code](https://github.com/YuyangLiu2003/PRM-as-a-Judge) |
| 2026 | **PRM-as-a-Judge 1.5: A Toolkit for Robot Process Assessment** *(arXiv:2608.14284)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2608.14284v1) · [Code](https://github.com/YuyangLiu2003/PRM-as-a-Judge) |
| 2026 | **Robo2Process: Benchmarking and Learning Process-Aware Understanding in Vision-Language Robotic Manipulation** *(arXiv:2606.13040)* | 🧠 Mind | [Paper](https://arxiv.org/abs/2606.13040v4) · [Code](https://github.com/ProcessBench-2026/RoboProcessBench) |
| 2026 | **VLA-FixBench**: Can VLMs Diagnose and Recover from VLA Manipulation Faults? *(ICML)* | 🔄 Mind2Act | [Paper](https://proceedings.mlr.press/v306/yan26r.html) |
| 2026 | **LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models** *(arXiv:2609.05178)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2609.05178v3) · [Code](https://github.com/liulin815/LIBERO-Recovery) |
| 2026 | **RoboReward: General-Purpose Vision-Language Reward Models for Robotics** *(arXiv:2601.00675)* | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2601.00675) |
| 2025 | **RoboEval: Where Robotic Manipulation Meets Structured and Scalable Evaluation** *(arXiv:2507.00435)* | ✋ Act | [Paper](https://arxiv.org/html/2507.00435v2) |
| 2025 | **RoboArena: Distributed Real-World Evaluation of Generalist Robot Policies** *(arXiv:2506.18123)* | ✋ Act | [Paper](https://arxiv.org/abs/2506.18123) |
| — | **D&A** | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2611.03622) |
| — | **TOPReward** | 🔄 Mind2Act | [Paper](https://arxiv.org/abs/2602.19313) |

---

## 5. Foundational Manipulation Classics

Classical planning, control, visuomotor policy learning, and world-model milestones traced in Section 2 (*Background and Evolution of Manipulation Paradigms*).

<details>
<summary><strong>Expand 60 foundational and historical works</strong></summary>

| Year | Paper | Venue | Links |
| :---: | :--- | :--- | :---: |
| 2026 | **Visual Verification Enables Inference-time Steering and Autonomous Policy Improvement** | RSS | [Paper](https://www.roboticsproceedings.org/rss22/p079.html) |
| 2026 | **Sparse ActionGen: Accelerating Diffusion Policy with Real-time Pruning** | arXiv:2601.12894 | [Paper](https://arxiv.org/abs/2601.12894v2) |
| 2025 | **VLA-Cache: Efficient Vision-Language-Action Manipulation via Adaptive Token Caching** | arXiv:2502.02175 | [Paper](https://arxiv.org/abs/2502.02175v2) |
| 2025 | **Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets** | — | [Paper](https://arxiv.org/abs/2504.02792) |
| 2025 | **Unified Video Action Model** | — | [Paper](https://arxiv.org/abs/2503.00200) |
| 2025 | **UP-VLA: A Unified Understanding and Prediction Model for Embodied Agent** | ICML | [Paper](https://proceedings.mlr.press/v267/zhang25w.html) |
| 2025 | **RoboBrain 2.0 Technical Report** | arXiv:2507.02029 | [Paper](https://arxiv.org/abs/2507.02029v5) |
| 2025 | **OneTwoVLA: A Unified Vision-Language-Action Model with Adaptive Reasoning** | — | [Paper](https://arxiv.org/abs/2505.11917) |
| 2025 | **Motus: A Unified Latent Action World Model** | — | [Paper](https://arxiv.org/abs/2512.13030) |
| 2025 | **Mastering diverse control tasks through world models** | Nature | [Paper](https://doi.org/10.1038/s41586-025-08744-2) |
| 2025 | **Gemini Robotics: Bringing AI into the Physical World** | arXiv:2503.20020 | [Paper](https://arxiv.org/abs/2503.20020v1) |
| 2025 | **Galaxea Open-World Dataset and G0 Dual-System VLA Model** | arXiv:2509.00576 | [Paper](https://arxiv.org/abs/2509.00576v1) |
| 2025 | **FLARE: Robot Learning with Implicit World Modeling** | — | [Paper](https://arxiv.org/abs/2505.15659) |
| 2025 | **DexVLA: Vision-Language Model with Plug-In Diffusion Expert for General Robot Control** | CoRL | [Paper](https://proceedings.mlr.press/v305/wen25b.html) |
| 2025 | **CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models** | CVPR | [Paper](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_CoT-VLA_Visual_Chain-of-Thought_Reasoning_for_Vision-Language-Action_Models_CVPR_2025_paper.html) |
| 2024 | **Vision-Language Foundation Models as Effective Robot Imitators** | ICLR | [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/file/71639c317fb0bf398835627b4418693e-Paper-Conference.pdf) |
| 2024 | **Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation** | ICLR | [Paper](https://proceedings.iclr.cc/paper_files/paper/2024/file/2c37c5bcef24b9541550261dcd63261b-Paper-Conference.pdf) |
| 2024 | **TinyVLA: Towards Fast, Data-Efficient Vision-Language-Action Models for Robotic Manipulation** | — | [Paper](https://arxiv.org/abs/2409.12514) |
| 2024 | **RoboDreamer: Learning Compositional World Models for Robot Imagination** | — | [Paper](https://arxiv.org/abs/2404.12377) |
| 2024 | **RVT-2: Learning Precise Manipulation from Few Demonstrations** | RSS | [Paper](https://doi.org/10.15607/RSS.2024.XX.055) |
| 2024 | **RT-H: Action Hierarchies using Language** | RSS | [Paper](https://doi.org/10.15607/RSS.2024.XX.049) |
| 2024 | **GR-2: A Generative Video-Language-Action Model with Web-Scale Knowledge for Robot Manipulation** | — | [Paper](https://arxiv.org/abs/2410.06158) |
| 2024 | **3D Diffusion Policy: Generalizable Visuomotor Policy Learning via Simple 3D Representations** | RSS | [Paper](https://doi.org/10.15607/RSS.2024.XX.067) |
| 2024 | **3D Diffuser Actor: Policy Diffusion with 3D Scene Representations** | — | [Paper](https://arxiv.org/abs/2402.10885) |
| 2023 | **Where are we in the search for an Artificial Visual Cortex for Embodied Intelligence?** | — | [Paper](https://arxiv.org/abs/2303.18240) |
| 2023 | **VIMA: Robot Manipulation with Multimodal Prompts** | ICML | [Paper](https://proceedings.mlr.press/v202/jiang23b.html) |
| 2023 | **TidyBot: Personalized Robot Assistance with Large Language Models** | IROS | [Paper](https://doi.org/10.1109/IROS55552.2023.10341577) |
| 2023 | **TD-MPC2: Scalable, Robust World Models for Continuous Control** | — | [Paper](https://arxiv.org/abs/2310.16828) |
| 2023 | **SayPlan: Grounding Large Language Models using 3D Scene Graphs for Scalable Robot Task Planning** | CoRL | [Paper](https://proceedings.mlr.press/v229/rana23a.html) |
| 2023 | **RVT: Robotic View Transformer for 3D Object Manipulation** | CoRL | [Paper](https://proceedings.mlr.press/v229/goyal23a.html) |
| 2023 | **RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control** | CoRL | [Paper](https://proceedings.mlr.press/v229/zitkovich23a.html) |
| 2023 | **RT-1: Robotics Transformer for Real-World Control at Scale** | RSS | [Paper](https://doi.org/10.15607/RSS.2023.XIX.025) |
| 2023 | **R3M: A Universal Visual Representation for Robot Manipulation** | CoRL | [Paper](https://proceedings.mlr.press/v205/nair23a.html) |
| 2023 | **Perceiver-Actor: A Multi-Task Transformer for Robotic Manipulation** | CoRL | [Paper](https://proceedings.mlr.press/v205/shridhar23a.html) |
| 2023 | **PaLM-E: An Embodied Multimodal Language Model** | ICML | [Paper](https://proceedings.mlr.press/v202/driess23a.html) |
| 2023 | **Learning Universal Policies via Text-Guided Video Generation** | NeurIPS | [Paper](https://proceedings.neurips.cc/paper_files/paper/2023/file/1d5b9233ad716a43be5c0d3023cb82d0-Paper-Conference.pdf) |
| 2023 | **Eureka: Human-Level Reward Design via Coding Large Language Models** | — | [Paper](https://arxiv.org/abs/2310.12931) |
| 2023 | **Act3D: 3D Feature Field Transformers for Multi-Task Robotic Manipulation** | CoRL | [Paper](https://proceedings.mlr.press/v229/gervet23a.html) |
| 2022 | **What Matters in Learning from Offline Human Demonstrations for Robot Manipulation** | CoRL | [Paper](https://proceedings.mlr.press/v164/mandlekar22a.html) |
| 2022 | **VIP: Towards Universal Visual Reward and Representation via Value-Implicit Pre-Training** | — | [Paper](https://arxiv.org/abs/2210.00030) |
| 2022 | **CLIPort: What and Where Pathways for Robotic Manipulation** | CoRL | [Paper](https://proceedings.mlr.press/v164/shridhar22a.html) |
| 2022 | **BC-Z: Zero-Shot Task Generalization with Robotic Imitation Learning** | CoRL | [Paper](https://proceedings.mlr.press/v164/jang22a.html) |
| 2022 | **A Generalist Agent** | Transactions on Machine Learni... | [Paper](https://openreview.net/forum?id=1ikK0kHjvj) |
| 2021 | **Transporter Networks: Rearranging the Visual World for Robotic Manipulation** | CoRL | [Paper](https://proceedings.mlr.press/v155/zeng21a.html) |
| 2019 | **Residual Reinforcement Learning for Robot Control** | ICRA | [Paper](https://doi.org/10.1109/ICRA.2019.8794127) |
| 2018 | **Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control** | arXiv:1812.00568 | [Paper](https://arxiv.org/abs/1812.00568) |
| 2018 | **Scalable Deep Reinforcement Learning for Vision-Based Robotic Manipulation** | CoRL | [Paper](https://proceedings.mlr.press/v87/kalashnikov18a.html) |
| 2016 | **End-to-End Training of Deep Visuomotor Policies** | Journal of Machine Learning Re... | [Paper](http://jmlr.org/papers/v17/15-522.html) |
| 2015 | **Logic-Geometric Programming: An Optimization-Based Approach to Combined Task and Motion Planning** | Proceedings of the Twenty-Four... | [Paper](https://www.ijcai.org/Proceedings/15/Papers/274.pdf) |
| 2013 | **Integrated task and motion planning in belief space** | IJRR | [Paper](https://doi.org/10.1177/0278364913484072) |
| 2013 | **Finding Locally Optimal, Collision-Free Trajectories with Sequential Convex Optimization** | RSS | [Paper](https://doi.org/10.15607/RSS.2013.IX.031) |
| 2011 | **Thinking, Fast and Slow** | — | — |
| 2011 | **A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning** | Proceedings of the Fourteenth... | [Paper](https://proceedings.mlr.press/v15/ross11a.html) |
| 2009 | **CHOMP: Gradient optimization techniques for efficient motion planning** | ICRA | [Paper](https://doi.org/10.1109/ROBOT.2009.5152817) |
| 2006 | **Visual servo control. I. Basic approaches** | IEEE Robotics & Automation Mag... | [Paper](https://doi.org/10.1109/MRA.2006.250573) |
| 2000 | **RRT-connect: An efficient approach to single-query path planning** | ICRA | [Paper](https://doi.org/10.1109/ROBOT.2000.844730) |
| 1996 | **Probabilistic roadmaps for path planning in high-dimensional configuration spaces** | ICRA | [Paper](https://doi.org/10.1109/70.508439) |
| 1985 | **Impedance Control: An Approach to Manipulation: Part III—Applications** | IEEE T-RO | [Paper](https://doi.org/10.1115/1.3140701) |
| 1981 | **Hybrid Position/Force Control of Manipulators** | IEEE T-RO | [Paper](https://doi.org/10.1115/1.3139652) |
| 1971 | **Strips: A new approach to the application of theorem proving to problem solving** | Artificial Intelligence | [Paper](https://doi.org/10.1016/0004-3702(71)90010-5) |

</details>

---

## Citation

If you find this survey or paper list useful in your research, please consider citing our work and companion benchmark:

```bibtex
@article{mind2act2026survey,
  title   = {From Intent to Outcome: A Survey of Mind--Act Coordination in Robotic Manipulation},
  author  = {Mind2Act Survey Team},
  year    = {2026},
  note    = {ACM Computing Surveys manuscript; companion repository: https://github.com/SinceTodayL/Awesome-Mind2Act}
}

@misc{huang2026mind2actworld,
  title         = {Mind2Act World: Benchmarking Closed-Loop Mind--Act Coordination in Robotic Manipulation},
  author        = {Mind2Act World Team},
  year          = {2026},
  eprint        = {2611.26444},
  archivePrefix = {arXiv},
  url           = {https://arxiv.org/abs/2611.26444}
}
```

## Contributing

We welcome pull requests and issues adding missing or newly released works on VLA models, world-action models, embodied harnesses, manipulation data, and closed-loop evaluation. Please see [CONTRIBUTING.md](CONTRIBUTING.md) for instructions on updating `data/papers.json` and regenerating `README.md`.

## License

This repository is released under the [MIT License](LICENSE).
