# Awesome-Mind2Act [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Papers and code for *From Intent to Outcome: A Survey of Mind-Act Coordination in Robotic Manipulation*.

[Mind2Act World](https://arxiv.org/abs/2611.26444) · [Related surveys](#related-surveys) · [Foundations](#foundations) · [BibTeX](#citation) · [Contribute](CONTRIBUTING.md)

<a id="domains"></a>

| Domain | Topics |
| :--- | :--- |
| **[Data](#data)** | [Collection](#data-collection) · [Generation](#data-generation) · [Supervision](#data-supervision) |
| **[Model](#model)** | [Architecture & Representation](#model-architecture-representation) · [Training & Adaptation](#model-training-adaptation) · [Inference & Selection](#model-inference-selection) |
| **[Harness](#harness)** | [Orchestration & Skills](#harness-orchestration-skills) · [State, Monitoring & Recovery](#harness-state-monitoring-recovery) · [Runtime System](#harness-runtime-system) |
| **[Evaluation](#evaluation)** | [Capability Coverage](#evaluation-capability-coverage) · [Protocols](#evaluation-protocols) · [Metrics & Evidence Ladder](#evaluation-metrics-evidence-ladder) |

<a id="overview"></a>
<a id="literature-landscape"></a>
<details>
<summary>Survey overview and figures</summary>

**Mind** selects an operation. **Act** carries it out. **Mind2Act** links the decision to the motion and the observed outcome to the next decision. **Shared** marks infrastructure.

![Mind-Act coordination and the four domains](assets/mind2act-overview.png)

![Approaches to robotic manipulation](assets/mind2act-paradigms.png)

![Mind2Act Evidence Ladder. L4 is a proposed test of how available corrections affect the first move.](assets/evaluation-ladder.png)

L3 asks whether different outcomes of the same action change the next decision. The proposed L4 test asks whether the corrections available later change the first move.

[Taxonomy](assets/mind2act-taxonomy.png) · [Literature growth in the survey sample](assets/mind2act-growth.png)

</details>

<a id="1-data"></a>
## Data

<a id="11-collection"></a>
<a id="data-collection"></a>
### Collection

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**AgiBot World** Colosseo: A Large-scale Manipulation Platform for Scalable and Intelligent Embodied Systems](https://arxiv.org/abs/2503.06669v5) *(arXiv 2025)* | Act | [Code](https://github.com/OpenDriveLab/AgiBot-World) |
| [**RoboMIND**: Benchmark on Multi-embodiment Intelligence Normative Data for Robot Manipulation](https://arxiv.org/abs/2412.13877v3) *(arXiv 2025)* | Act | [Code](https://github.com/Open-X-Humanoid/x-humanoid-training-toolchain) |
| [**Open X-Embodiment**: Robotic Learning Datasets and RT-X Models](https://doi.org/10.1109/ICRA57147.2024.10611477) *(ICRA 2024)* | Act | [Code](https://github.com/google-deepmind/open_x_embodiment) |
| [**DROID**: A Large-Scale In-The-Wild Robot Manipulation Dataset](https://doi.org/10.15607/RSS.2024.XX.120) *(RSS 2024)* | Act | [Code](https://github.com/droid-dataset/droid) |
| [**UMI** · Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots](https://arxiv.org/abs/2402.10329v3) *(arXiv 2024)* | Act | [Code](https://github.com/real-stanford/universal_manipulation_interface) |
| [**DexCap**: Scalable and Portable Mocap Data Collection System for Dexterous Manipulation](https://arxiv.org/abs/2403.07788v2) *(arXiv 2024)* | Act | [Code](https://github.com/j96w/DexCap) |
| [**ALOHA** · Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705v1) *(arXiv 2023)* | Act | [Code](https://github.com/tonyzhaozh/act) |
| [**BridgeData V2**: A Dataset for Robot Learning at Scale](https://arxiv.org/abs/2308.12952) *(CoRL 2023)* | Act |  |
| [**Sirius** · Robot Learning on the Job: Human-in-the-Loop Autonomy and Learning During Deployment](https://arxiv.org/abs/2211.08416v3) *(arXiv 2022)* | Mind2Act | [Code](https://github.com/UT-Austin-RPL/sirius) |
| [**Ego4D**: Around the World in 3,000 Hours of Egocentric Video](https://arxiv.org/abs/2110.07058v3) *(arXiv 2021)* | Mind | [Code](https://github.com/facebookresearch/Ego4d) |
| [**HG-DAgger**: Interactive Imitation Learning with Human Experts](https://arxiv.org/abs/1810.02890v2) *(arXiv 2018)* | Mind2Act |  |

<a id="12-generation"></a>
<a id="data-generation"></a>
### Generation

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**SceneSmith**: Agentic Generation of Simulation-Ready Indoor Scenes](https://arxiv.org/abs/2602.09153v2) *(arXiv 2026)* | Act | [Code](https://github.com/nepfaff/scenesmith) |
| [**SAGE**: Scalable Agentic 3D Scene Generation for Embodied AI](https://arxiv.org/abs/2602.10116v2) *(arXiv 2026)* | Mind, Act | [Code](https://github.com/NVlabs/sage) |
| [**MUSE**: Agentic 3D Scene Authoring via Memory-Grounded Incremental Requirement Satisfaction](https://arxiv.org/abs/2606.14168v1) *(arXiv 2026)* | Act |  |
| [**GIF**: Agentic Generation of Interactive and Functional Object Compositions for Robot Learning](https://arxiv.org/abs/2609.05927v2) *(arXiv 2026)* | Act |  |
| [**φ-Scene**: Physically Grounded Image-to-3D Scene Reconstruction](https://arxiv.org/abs/2606.21596v2) *(arXiv 2026)* | Act |  |
| [**REST3D**: Reconstructing Physically Stable 3D Scenes from a Single Image](https://arxiv.org/abs/2605.30338v2) *(arXiv 2026)* | Act | [Code](https://github.com/ShirleyMaxx/REST3D) |
| [**SimuScene**: Simulation-Ready Compositional 3D Scene Reconstruction from a Single Image](https://arxiv.org/abs/2606.03994v1) *(arXiv 2026)* | Act |  |
| [**VIGA** · Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning](https://arxiv.org/abs/2601.11109v3) *(arXiv 2026)* | Act | [Code](https://github.com/Fugtemypt123/VIGA) |
| [**Lumera** · Engine-Native Editable 3D World Reconstruction with Objects and Lighting](https://arxiv.org/abs/2607.20889v1) *(arXiv 2026)* | Act |  |
| [**CoDimRecon**: Agentic Reconstruction of Sim-Ready 3D Scenes with Deformable Curves, Surfaces, and Volumes](https://arxiv.org/abs/2609.36024v3) *(arXiv 2026)* | Act |  |
| [**SimRecon**: SimReady Compositional Scene Reconstruction from Real Videos](https://arxiv.org/abs/2603.02133v2) *(arXiv 2026)* | Act | [Code](https://github.com/xiac20/SimRecon) |
| [**ReplicateAnyScene**: Zero-Shot Video-to-3D Composition via Textual-Visual-Spatial Alignment](https://arxiv.org/abs/2604.10789v1) *(arXiv 2026)* | Act | [Code](https://github.com/xiac20/ReplicateAnyScene) |
| [**FIRE3D**: Feed-forward Interactive 3D Scene Reconstruction Within A Minute](https://arxiv.org/abs/2609.08848v2) *(arXiv 2026)* | Act | [Code](https://github.com/xiahongchi/Fire3D) |
| [**Lucida**: Parse, Generate, and Place for Composable Real-to-Sim Scene Modeling](https://arxiv.org/abs/2608.30821v1) *(arXiv 2026)* | Act |  |
| [**MesonGS++**: Post-training Compression of 3D Gaussian Splatting with Hyperparameter Searching](https://arxiv.org/abs/2604.26799v2) *(arXiv 2026)* | Shared | [Code](https://github.com/mmlab-sigs/mesongs_plus) |
| [**Barrier-free elastodynamics** · Robust and Efficient Penetration-Free Elastodynamics without Barriers](https://doi.org/10.1145/3811035) *(ACM Transactions on Graphics 2026)* | Shared | [Code](https://github.com/wiso-enoji/libuipc/tree/AL-release/apps/AL_examples) |
| [**B-IPC** · Sharing Structure, Not Decisions: Batched Incremental Potential Contact for Robot Rollouts](https://arxiv.org/abs/2611.39802v1) *(arXiv 2026)* | Shared |  |
| [**GeniWorld**: A Generalizable Interactive World Model for Robotic Manipulation via Visual Actions](https://arxiv.org/abs/2608.06332v2) *(arXiv 2026)* | Act, Mind2Act |  |
| [**DreamDojo**: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) *(2026)* | Act | [Code](https://github.com/NVIDIA/DreamDojo) |
| [**EmbodiedSWE**: Coding Agents for Long Horizon Dexterous Robotics](https://arxiv.org/abs/2609.27308) *(arXiv 2026)* | Mind, Act |  |
| [**PAT3D**: Physics-Augmented Text-to-3D Scene Generation](https://arxiv.org/abs/2511.21978v2) *(arXiv 2025)* | Act | [Code](https://github.com/Simulation-Intelligence/PAT3D) |
| [**SceneMaker**: Open-set 3D Scene Generation with Decoupled De-occlusion and Pose Estimation Model](https://arxiv.org/abs/2512.10957v1) *(arXiv 2025)* | Act | [Code](https://github.com/IDEA-Research/SceneMaker) |
| [**TabletopGen**: Tabletop Scene Generation and Interactive Simulation for Robotic Manipulation](https://arxiv.org/abs/2512.01204v4) *(arXiv 2025)* | Act | [Code](https://github.com/D-Robotics-AI-Lab/TabletopGen) |
| [**DP-Recon** · Decompositional Neural Scene Reconstruction with Generative Diffusion Prior](https://arxiv.org/abs/2503.14830v1) *(arXiv 2025)* | Act | [Code](https://github.com/DP-Recon/DP-Recon) |
| [**InstaScene**: Towards Complete 3D Instance Decomposition and Reconstruction from Cluttered Scenes](https://arxiv.org/abs/2507.08416v2) *(arXiv 2025)* | Act | [Code](https://github.com/zju3dv/InstaScene) |
| [**HoloScene**: Simulation-Ready Interactive 3D Worlds from a Single Video](https://arxiv.org/abs/2510.05560v1) *(arXiv 2025)* | Act | [Code](https://github.com/xiahongchi/HoloScene) |
| [**MetaScenes**: Towards Automated Replica Creation for Real-world 3D Scans](https://arxiv.org/abs/2505.02388v1) *(arXiv 2025)* | Act | [Code](https://github.com/meta-scenes/MetaScenes) |
| [**LiteReality**: Graphics-Ready 3D Scene Reconstruction from RGB-D Scans](https://arxiv.org/abs/2507.02861v3) *(arXiv 2025)* | Act | [Code](https://github.com/LiteReality/LiteReality) |
| [**MuJoCo Playground**](https://arxiv.org/abs/2502.08844v1) *(arXiv 2025)* | Shared | [Code](https://github.com/google-deepmind/mujoco_playground) |
| [**Isaac Sim** · NVIDIA Isaac Sim](https://github.com/isaac-sim/IsaacSim) *(2025)* | Shared | [Code](https://github.com/isaac-sim/IsaacSim) |
| [**Isaac Lab**: A GPU-Accelerated Simulation Framework for Multi-Modal Robot Learning](https://arxiv.org/abs/2511.04831v1) *(arXiv 2025)* | Shared | [Code](https://github.com/isaac-sim/IsaacLab) |
| [**Newton**: GPU-accelerated physics simulation for robotics and simulation research](https://github.com/newton-physics/newton) *(2025)* | Shared | [Code](https://github.com/newton-physics/newton) |
| [**MuJoCo Warp** (MJWarp)](https://github.com/google-deepmind/mujoco_warp) *(2025)* | Shared | [Code](https://github.com/google-deepmind/mujoco_warp) |
| [**RoboTwin 2.0**: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://arxiv.org/abs/2506.18088v2) *(arXiv 2025)* | Act | [Code](https://github.com/RoboTwin-Platform/RoboTwin) |
| [**DemoGen**: Synthetic Demonstration Generation for Data-Efficient Visuomotor Policy Learning](https://arxiv.org/abs/2502.16932v1) *(arXiv 2025)* | Act | [Code](https://github.com/TEA-Lab/DemoGen) |
| [**Real2Render2Real**: Scaling Robot Data Without Dynamics Simulation or Robot Hardware](https://arxiv.org/abs/2505.09601v1) *(arXiv 2025)* | Act | [Code](https://github.com/uynitsuj/real2render2real) |
| [**IGen**: Scalable Data Generation for Robot Learning from Open-World Images](https://arxiv.org/abs/2512.01773v2) *(arXiv 2025)* | Mind, Act |  |
| [**Ctrl-World**: A Controllable Generative World Model for Robot Manipulation](https://arxiv.org/abs/2510.10125v3) *(arXiv 2025)* | Act | [Code](https://github.com/Robert-gyj/Ctrl-World) |
| [**Genie Envisioner**: A Unified World Foundation Platform for Robotic Manipulation](https://arxiv.org/abs/2508.05635v3) *(arXiv 2025)* | Act | [Code](https://github.com/AgiBotTech/Genie-Envisioner-V1) |
| [**DreamGen**: Unlocking Generalization in Robot Learning through Video World Models](https://arxiv.org/abs/2505.12705v2) *(arXiv 2025)* | Act | [Code](https://github.com/NVIDIA/GR00T-Dreams) |
| [**TesserAct**: Learning 4D Embodied World Models](https://arxiv.org/abs/2504.20995v1) *(arXiv 2025)* | Act | [Code](https://github.com/UMass-Embodied-AGI/TesserAct) |
| [**Cosmos** World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) *(2025)* | Act | [Code](https://github.com/nvidia-cosmos/cosmos-predict1) |
| [**Holodeck**: Language Guided Generation of 3D Embodied AI Environments](https://arxiv.org/abs/2312.09067) *(CVPR 2024)* | Act | [Code](https://github.com/allenai/Holodeck) |
| [**Gen3DSR**: Generalizable 3D Scene Reconstruction via Divide and Conquer from a Single View](https://arxiv.org/abs/2404.03421v2) *(arXiv 2024)* | Act | [Code](https://github.com/AndreeaDogaru/Gen3DSR) |
| [**URDFormer**: A Pipeline for Constructing Articulated Simulation Environments from Real-World Images](https://arxiv.org/abs/2405.11656v3) *(arXiv 2024)* | Act | [Code](https://github.com/WEIRDLabUW/urdformer) |
| [**ACDC** · Automated Creation of Digital Cousins for Robust Policy Learning](https://arxiv.org/abs/2410.07408v3) *(arXiv 2024)* | Act | [Code](https://github.com/cremebrule/digital-cousins) |
| [**PhyRecon**: Physically Plausible Neural Scene Reconstruction](https://arxiv.org/abs/2404.16666v4) *(arXiv 2024)* | Act | [Code](https://github.com/PhyRecon/PhyRecon) |
| [**RialTo** · Reconciling Reality through Simulation: A Real-to-Sim-to-Real Approach for Robust Manipulation](https://arxiv.org/abs/2403.03949v3) *(arXiv 2024)* | Act | [Code](https://github.com/real-to-sim-to-real/RialToPolicyLearning) |
| [**MesonGS**: Post-training Compression of 3D Gaussians via Efficient Attribute Transformation](https://arxiv.org/abs/2409.09756) *(ECCV 2024)* | Shared | [Code](https://github.com/ShuzhaoXie/MesonGS) |
| [**SizeGS**: Size-aware Compression of 3D Gaussian Splatting via Mixed Integer Programming](https://arxiv.org/abs/2412.05808v2) *(arXiv 2024)* | Shared | [Code](https://github.com/mmlab-sigs/SizeGS) |
| [**ManiSkill3**: GPU Parallelized Robotics Simulation and Rendering for Generalizable Embodied AI](https://arxiv.org/abs/2410.00425v2) *(arXiv 2024)* | Shared | [Code](https://github.com/mani-skill/ManiSkill) |
| [**GIPC**: Fast and Stable Gauss-Newton Optimization of IPC Barrier Energy](https://arxiv.org/abs/2308.09400) *(ACM Transactions on Graphics 2024)* | Shared | [Code](https://github.com/KemengHuang/GPU_IPC) |
| [**VBD** · Vertex Block Descent](https://arxiv.org/abs/2403.06321) *(ACM Transactions on Graphics 2024)* | Shared | [Code](https://github.com/AnkaChan/Gaia) |
| [**RoboCasa**: Large-Scale Simulation of Everyday Tasks for Generalist Robots](https://arxiv.org/abs/2406.02523v1) *(arXiv 2024)* | Act | [Code](https://github.com/robocasa/robocasa) |
| [**DexMimicGen**: Automated Data Generation for Bimanual Dexterous Manipulation via Imitation Learning](https://arxiv.org/abs/2410.24185v2) *(arXiv 2024)* | Act | [Code](https://github.com/NVlabs/dexmimicgen) |
| [**SkillMimicGen**: Automated Demonstration Generation for Efficient Skill Learning and Deployment](https://arxiv.org/abs/2410.18907v1) *(arXiv 2024)* | Act | [Code](https://github.com/isaac-sim/IsaacLab) |
| [**UniSim** · Learning Interactive Real-World Simulators](https://proceedings.iclr.cc/paper_files/paper/2024/file/c4d66eae503694424123b93ac0fbaf17-Paper-Conference.pdf) *(ICLR 2024)* | Act |  |
| [**IRASim**: A Fine-Grained World Model for Robot Manipulation](https://arxiv.org/abs/2406.14540v2) *(arXiv 2024)* | Act | [Code](https://github.com/bytedance/IRASim) |
| [**ObjectSDF++**: Improved Object-Compositional Neural Implicit Surfaces](https://arxiv.org/abs/2308.07868v2) *(arXiv 2023)* | Act | [Code](https://github.com/QianyiWu/objectsdf_plus) |
| [**3D Gaussian Splatting** for Real-Time Radiance Field Rendering](https://arxiv.org/abs/2308.04079) *(ACM Transactions on Graphics 2023)* | Shared | [Code](https://github.com/graphdeco-inria/gaussian-splatting) |
| [**Orbit**: A Unified Simulation Framework for Interactive Robot Learning Environments](https://arxiv.org/abs/2301.04195) *(ICRA 2023)* | Shared | [Code](https://github.com/isaac-sim/IsaacLab) |
| [**GenSim**: Generating Robotic Simulation Tasks via Large Language Models](https://arxiv.org/abs/2310.01361v2) *(arXiv 2023)* | Mind, Act | [Code](https://github.com/liruiw/GenSim) |
| [**RoboGen**: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation](https://arxiv.org/abs/2311.01455v3) *(arXiv 2023)* | Mind, Act | [Code](https://github.com/Genesis-Embodied-AI/RoboGen) |
| [**MimicGen**: A Data Generation System for Scalable Robot Learning using Human Demonstrations](https://proceedings.mlr.press/v229/mandlekar23a.html) *(CoRL 2023)* | Act | [Code](https://github.com/NVlabs/mimicgen) |
| [**ROSIE** · Scaling Robot Learning with Semantically Imagined Experience](https://arxiv.org/abs/2302.11550v1) *(arXiv 2023)* | Act |  |
| [**GenAug**: Retargeting behaviors to unseen situations via Generative Augmentation](https://arxiv.org/abs/2302.06671v2) *(arXiv 2023)* | Act | [Code](https://github.com/genaug/genaug) |
| [**ABD** · Affine Body Dynamics: Fast, Stable and Intersection-Free Simulation of Stiff Materials](https://arxiv.org/abs/2201.10022) *(ACM Transactions on Graphics 2022)* | Shared |  |
| [**Warp**: A High-performance Python Framework for GPU Simulation and Graphics](https://github.com/NVIDIA/warp) *(2022)* | Shared | [Code](https://github.com/NVIDIA/warp) |
| [**CoACD** · Approximate Convex Decomposition for 3D Meshes with Collision-Aware Concavity and Tree Search](https://arxiv.org/abs/2205.02961) *(ACM Transactions on Graphics 2022)* | Shared | [Code](https://github.com/SarahWeiii/CoACD) |
| [**Isaac Gym**: High Performance GPU-Based Physics Simulation For Robot Learning](https://arxiv.org/abs/2108.10470v2) *(arXiv 2021)* | Shared | [Code](https://github.com/isaac-sim/IsaacGymEnvs) |
| [**C-IPC** · Codimensional Incremental Potential Contact](https://doi.org/10.1145/3450626.3459767) *(ACM Transactions on Graphics 2021)* | Shared | [Code](https://github.com/ipc-sim/Codim-IPC) |
| [**IPC** · Incremental Potential Contact: Intersection- and Inversion-Free, Large-Deformation Dynamics](https://doi.org/10.1145/3386569.3392425) *(ACM Transactions on Graphics 2020)* | Shared | [Code](https://github.com/ipc-sim/IPC) |
| [**MuJoCo**: A Physics Engine for Model-Based Control](https://doi.org/10.1109/IROS.2012.6386109) *(IROS 2012)* | Shared | [Code](https://github.com/google-deepmind/mujoco) |

<a id="13-supervision"></a>
<a id="data-supervision"></a>
### Supervision

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**LeRobot**: An Open-Source Library for End-to-End Robot Learning](https://arxiv.org/abs/2602.22818v1) *(arXiv 2026)* | Shared | [Code](https://github.com/huggingface/lerobot) |
| [**ECoT** · Robotic Control via Embodied Chain-of-Thought Reasoning](https://proceedings.mlr.press/v270/zawalski25a.html) *(CoRL 2025)* | Mind, Mind2Act | [Code](https://github.com/MichalZawalski/embodied-CoT) |
| [**DemInf** · Robot Data Curation with Mutual Information Estimators](https://arxiv.org/abs/2502.08623v3) *(arXiv 2025)* | Act | [Code](https://github.com/jhejna/demonstration-information) |
| [**CUPID**: Curating Data your Robot Loves with Influence Functions](https://arxiv.org/abs/2506.19121v2) *(arXiv 2025)* | Act | [Code](https://github.com/agiachris/cupid) |
| [**DataMIL**: Selecting Data for Robot Imitation Learning with Datamodels](https://arxiv.org/abs/2505.09603v2) *(arXiv 2025)* | Act | [Code](https://github.com/UT-Austin-RobIn/datamil) |
| [**LAPA** · Latent Action Pretraining from Videos](https://arxiv.org/abs/2410.11758v2) *(arXiv 2024)* | Act | [Code](https://github.com/LatentActionPretraining/LAPA) |
| [**AHA**: A Vision-Language-Model for Detecting and Reasoning Over Failures in Robotic Manipulation](https://arxiv.org/abs/2410.00371v1) *(arXiv 2024)* | Mind, Mind2Act | [Code](https://github.com/NVlabs/AHA) |
| [**Re-Mix**: Optimizing Data Mixtures for Large Scale Imitation Learning](https://arxiv.org/abs/2408.14037v1) *(arXiv 2024)* | Act | [Code](https://github.com/jhejna/remix) |
| [**SOAR** · Autonomous Improvement of Instruction Following Skills via Foundation Models](https://arxiv.org/abs/2407.20635v2) *(arXiv 2024)* | Mind2Act | [Code](https://github.com/rail-berkeley/soar) |
| [**RoboVQA**: Multimodal Long-Horizon Reasoning for Robotics](https://arxiv.org/abs/2311.00899v1) *(arXiv 2023)* | Mind | [Code](https://github.com/google-deepmind/robovqa) |
| [**SuccessVQA** · Vision-Language Models as Success Detectors](https://arxiv.org/abs/2303.07280v1) *(arXiv 2023)* | Mind2Act |  |
| [**REFLECT**: Summarizing Robot Experiences for Failure Explanation and Correction](https://proceedings.mlr.press/v229/liu23g.html) *(CoRL 2023)* | Mind, Mind2Act | [Code](https://github.com/real-stanford/reflect) |
| [**DIAL** · Robotic Skill Acquisition via Instruction Augmentation with Vision-Language Models](https://arxiv.org/abs/2211.11736v3) *(arXiv 2022)* | Mind |  |
| [**Sirius** · Robot Learning on the Job: Human-in-the-Loop Autonomy and Learning During Deployment](https://arxiv.org/abs/2211.08416v3) *(arXiv 2022)* | Mind2Act | [Code](https://github.com/UT-Austin-RPL/sirius) |
| [**RLDS**: an Ecosystem to Generate, Share and Use Datasets in Reinforcement Learning](https://arxiv.org/abs/2111.02767v1) *(arXiv 2021)* | Shared | [Code](https://github.com/google-research/rlds) |
| [**HER** · Hindsight Experience Replay](https://arxiv.org/abs/1707.01495v3) *(arXiv 2017)* | Mind | [Code](https://github.com/openai/baselines/tree/master/baselines/her) |
| [**RoboAnnotatorX**](https://roboannotatex.github.io/) | Mind |  |
| [**TREAD**](https://arxiv.org/abs/2606.10918) | Mind, Mind2Act |  |
| [**RoboInter**](https://arxiv.org/abs/2602.09973) | Mind, Mind2Act |  |
| [**ATHENA**](https://arxiv.org/abs/2606.16208) | Act |  |
| [**SCIZOR**](https://ut-austin-rpl.github.io/SCIZOR/) | Act |  |
| [**SiMDex**](https://arxiv.org/abs/2608.04196) | Act |  |
| [**RoboDrop**](https://arxiv.org/abs/2609.10021) | Act |  |

[Back to topics](#domains)

<a id="2-model"></a>
## Model

<a id="21-architecture--representation"></a>
<a id="model-architecture-representation"></a>
### Architecture & Representation

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**Robometer**: Scaling General-Purpose Robotic Reward Models via Trajectory Comparisons](https://arxiv.org/abs/2603.02115v2) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/robometer/robometer) |
| [**Cosmos Policy**: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) *(2026)* | Act, Mind2Act | [Code](https://github.com/NVlabs/cosmos-policy) |
| [**MEM**: Multi-Scale Embodied Memory for Vision Language Action Models](https://arxiv.org/abs/2603.03596) *(2026)* | Mind |  |
| [**RoboStream**: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics](https://arxiv.org/abs/2603.12939v2) *(arXiv 2026)* | Mind | [Code](https://github.com/yu2hi13/RoboStream) |
| [**ChainVLA**: Chaining Vision-Language-Action Queries through a Unified Execution State for Long-Horizon Manipulation](https://arxiv.org/html/2608.02326v2) *(arXiv 2026)* | Mind, Act, Mind2Act |  |
| [**Helix**: A Vision-Language-Action Model for Generalist Humanoid Control](https://www.figure.ai/news/helix) *(2025)* | Mind, Act |  |
| [**π0.5**: a Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054v1) *(arXiv 2025)* | Mind, Act | [Code](https://github.com/Physical-Intelligence/openpi) |
| [**Hi Robot**: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models](https://arxiv.org/abs/2502.19417v2) *(arXiv 2025)* | Mind, Mind2Act |  |
| [**GR00T N1**: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734v2) *(arXiv 2025)* | Mind, Act | [Code](https://github.com/NVIDIA/Isaac-GR00T) |
| [**SmolVLA**: A Vision-Language-Action Model for Affordable and Efficient Robotics](https://arxiv.org/abs/2506.01844) *(2025)* | Mind, Act |  |
| [**Gemini Robotics 1.5**: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) *(2025)* | Mind, Act, Mind2Act |  |
| [**WorldVLA**: Towards Autoregressive Action World Model](https://arxiv.org/abs/2506.21539) *(arXiv 2025)* | Mind, Act, Mind2Act |  |
| [**FAST**: Efficient Action Tokenization for Vision-Language-Action Models](https://arxiv.org/abs/2501.09747v1) *(arXiv 2025)* | Act | [Code](https://huggingface.co/physical-intelligence/fast) |
| [**MemoryVLA**: Perceptual-Cognitive Memory in Vision-Language-Action Models for Robotic Manipulation](https://arxiv.org/abs/2508.19236) *(2025)* | Mind, Mind2Act |  |
| [**OpenVLA**: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246v3) *(arXiv 2024)* | Mind, Act | [Code](https://github.com/openvla/openvla) |
| [**Octo**: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213v2) *(arXiv 2024)* | Act, Mind | [Code](https://github.com/octo-models/octo) |
| [**π0**: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164v4) *(arXiv 2024)* | Mind, Act | [Code](https://github.com/Physical-Intelligence/openpi) |
| [**DINO-WM**: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/abs/2411.04983v2) *(arXiv 2024)* | Mind, Mind2Act | [Code](https://github.com/gaoyuezhou/dino_wm) |
| [**CogACT**: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation](https://arxiv.org/abs/2411.19650) *(2024)* | Mind, Act |  |
| [**RDT-1B**: a Diffusion Foundation Model for Bimanual Manipulation](https://arxiv.org/abs/2410.07864) *(2024)* | Mind, Act |  |
| [**ReKep**: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652v2) *(arXiv 2024)* | Mind, Act | [Code](https://github.com/huangwl18/ReKep) |
| [**HiRT**: Enhancing Robotic Control with Hierarchical Robot Transformers](https://arxiv.org/abs/2410.05273) *(arXiv 2024)* | Mind2Act |  |
| [**VoxPoser**: Composable 3D Value Maps for Robotic Manipulation with Language Models](https://arxiv.org/abs/2307.05973v2) *(arXiv 2023)* | Mind, Act | [Code](https://github.com/huangwl18/VoxPoser) |
| [**RT-2**](https://proceedings.mlr.press/v229/zitkovich23a.html) | Mind, Act |  |
| [**VQ-BeT**](https://arxiv.org/abs/2403.03181) | Act |  |
| [**CoT-VLA**](https://arxiv.org/abs/2503.22020) | Mind, Act |  |
| [**PerAct**](https://proceedings.mlr.press/v205/shridhar23a.html) | Act |  |
| [**HPT**](https://arxiv.org/abs/2409.20537) | Act |  |
| [**DP3**](https://arxiv.org/abs/2403.03954) | Act |  |

<a id="22-training--adaptation"></a>
<a id="model-training-adaptation"></a>
### Training & Adaptation

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**RoboReward**: General-Purpose Vision-Language Reward Models for Robotics](https://arxiv.org/abs/2601.00675v2) *(arXiv 2026)* | Mind2Act |  |
| [**Robometer**: Scaling General-Purpose Robotic Reward Models via Trajectory Comparisons](https://arxiv.org/abs/2603.02115v2) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/robometer/robometer) |
| [**eVTA_0** · Demonstration-Free Success-Probability Reward Learning for Generalist Robot Policies](https://arxiv.org/abs/2609.33653v1) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/duowuyms/eVTA0) |
| [**RECAP** · π*0.6: a VLA That Learns From Experience](https://arxiv.org/abs/2511.14759v2) *(arXiv 2025)* | Act, Mind2Act |  |
| [**π0.5**: a Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054v1) *(arXiv 2025)* | Mind, Act | [Code](https://github.com/Physical-Intelligence/openpi) |
| [**TS-DP**: Reinforcement Speculative Decoding For Temporal Adaptive Diffusion Policy Acceleration](https://arxiv.org/abs/2512.15773v1) *(arXiv 2025)* | Act | [Code](https://github.com/ChildTang/TS-DP) |
| [**OpenVLA-OFT** · Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success](https://arxiv.org/abs/2502.19645v2) *(arXiv 2025)* | Act | [Code](https://github.com/moojink/openvla-oft) |
| [**DINO-WM**: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/abs/2411.04983v2) *(arXiv 2024)* | Mind2Act | [Code](https://github.com/gaoyuezhou/dino_wm) |
| [**SERL**: A Software Suite for Sample-Efficient Robotic Reinforcement Learning](https://arxiv.org/abs/2401.16013v4) *(arXiv 2024)* | Act | [Code](https://github.com/rail-berkeley/serl) |
| [**Octo**: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213v2) *(arXiv 2024)* | Act | [Code](https://github.com/octo-models/octo) |
| [**ICRT** · In-Context Imitation Learning via Next-Token Prediction](https://arxiv.org/abs/2408.15980v2) *(arXiv 2024)* | Mind, Act | [Code](https://github.com/Max-Fu/icrt) |
| [**ACT** · Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](https://arxiv.org/abs/2304.13705v1) *(arXiv 2023)* | Act | [Code](https://github.com/tonyzhaozh/act) |
| [**Diffusion Policy**: Visuomotor Policy Learning via Action Diffusion](https://arxiv.org/abs/2303.04137v5) *(arXiv 2023)* | Act | [Code](https://github.com/real-stanford/diffusion_policy) |
| [**VoxPoser**: Composable 3D Value Maps for Robotic Manipulation with Language Models](https://arxiv.org/abs/2307.05973v2) *(arXiv 2023)* | Mind2Act | [Code](https://github.com/huangwl18/VoxPoser) |
| [**LIBERO baselines** · LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310v2) *(arXiv 2023)* | Mind, Act | [Code](https://github.com/Lifelong-Robot-Learning/LIBERO) |
| [**RoboCat**: A Self-Improving Generalist Agent for Robotic Manipulation](https://arxiv.org/abs/2306.11706v2) *(arXiv 2023)* | Act |  |
| [**HIL-SERL**](https://arxiv.org/abs/2410.21845) | Act |  |
| [**ConRFT**](https://arxiv.org/abs/2502.05450) | Act |  |
| [**TT-VLA**](https://arxiv.org/abs/2601.06748) | Act, Mind2Act |  |
| [**TAIL**](https://arxiv.org/abs/2310.05905) | Act |  |
| [**ReVLA**](https://arxiv.org/abs/2409.15250) | Act |  |
| [**X-VLA**](https://arxiv.org/abs/2510.10274) | Act |  |

<a id="23-inference--selection"></a>
<a id="model-inference-selection"></a>
### Inference & Selection

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**Robometer**: Scaling General-Purpose Robotic Reward Models via Trajectory Comparisons](https://arxiv.org/abs/2603.02115v2) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/robometer/robometer) |
| [**Cosmos Policy**: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) *(2026)* | Act, Mind2Act | [Code](https://github.com/NVlabs/cosmos-policy) |
| [**ChunkTrust**: Adapting Execution Horizons for Robot Policies with Action-Expert Evidence](https://arxiv.org/html/2609.39754v2) *(arXiv 2026)* | Act, Mind2Act |  |
| [**DreamZero** · World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) *(2026)* | Mind, Act |  |
| [**Test-time Sparsity** for Extreme Fast Action Diffusion](https://arxiv.org/abs/2605.13316) *(arXiv 2026)* | Act |  |
| [**OpenVLA-OFT** · Fine-Tuning Vision-Language-Action Models: Optimizing Speed and Success](https://arxiv.org/abs/2502.19645v2) *(arXiv 2025)* | Act | [Code](https://github.com/moojink/openvla-oft) |
| [**RTC** · Real-Time Execution of Action Chunking Flow Policies](https://papers.nips.cc/paper_files/paper/2025/hash/300ccb2187dedd4edcc07f7e76d8e553-Abstract-Conference.html) *(NeurIPS 2025)* | Act | [Code](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) |
| [**TS-DP**: Reinforcement Speculative Decoding For Temporal Adaptive Diffusion Policy Acceleration](https://arxiv.org/abs/2512.15773v1) *(arXiv 2025)* | Act | [Code](https://github.com/ChildTang/TS-DP) |
| [**SP-VLA**: A Joint Model Scheduling and Token Pruning Approach for VLA Model Acceleration](https://arxiv.org/abs/2506.12723v3) *(arXiv 2025)* | Act | [Code](https://github.com/ChildTang/SP-VLA) |
| [**BAC** · Block-wise Adaptive Caching for Accelerating Diffusion Policy](https://arxiv.org/html/2506.13456v2) *(arXiv 2025)* | Act |  |
| [**V-JEPA 2-AC** · V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) *(2025)* | Mind, Mind2Act |  |
| [**ReKep**: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652v2) *(arXiv 2024)* | Mind, Act | [Code](https://github.com/huangwl18/ReKep) |
| [**DINO-WM**: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://arxiv.org/abs/2411.04983v2) *(arXiv 2024)* | Mind, Mind2Act | [Code](https://github.com/gaoyuezhou/dino_wm) |
| [**OpenVLA**: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246v3) *(arXiv 2024)* | Act | [Code](https://github.com/openvla/openvla) |
| [**π0**: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164v4) *(arXiv 2024)* | Act | [Code](https://github.com/Physical-Intelligence/openpi) |
| [**Diffusion Policy**: Visuomotor Policy Learning via Action Diffusion](https://arxiv.org/abs/2303.04137v5) *(arXiv 2023)* | Act | [Code](https://github.com/real-stanford/diffusion_policy) |

[Back to topics](#domains)

<a id="3-harness"></a>
## Harness

<a id="31-orchestration--skills"></a>
<a id="harness-orchestration-skills"></a>
### Orchestration & Skills

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**Harness VLA**: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents](https://arxiv.org/abs/2607.08448) *(arXiv 2026)* | Mind, Mind2Act |  |
| [**RoboHarness**: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning](https://arxiv.org/abs/2607.18060) *(arXiv 2026)* | Mind, Mind2Act |  |
| [**AGP** · Agent as Policy for Robotic Manipulation](https://arxiv.org/abs/2609.12541) *(arXiv 2026)* | Mind, Mind2Act |  |
| [**Show-Harness**: Just a VLM Agent Can Play Robots](https://arxiv.org/abs/2609.10522) *(arXiv 2026)* | Mind, Mind2Act |  |
| [**AMP1** · On Agentic Manipulation Policies](https://arxiv.org/abs/2611.09892) *(arXiv 2026)* | Mind, Mind2Act |  |
| [**CaP-X**: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation](https://arxiv.org/abs/2603.22435) *(arXiv 2026)* | Mind, Act, Mind2Act |  |
| [**ASPIRE**: Agentic Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) *(arXiv 2026)* | Mind, Mind2Act |  |
| [**CoBel-World**: Harnessing LLM Reasoning to Build a Collaborative Belief World for Optimizing Embodied Multi-Agent Collaboration](https://arxiv.org/abs/2509.21981v1) *(arXiv 2025)* | Mind, Mind2Act | [Code](https://anonymous.4open.science/r/CoBel_World) |
| [**CATP-LLM**: Empowering Large Language Models for Cost-Aware Tool Planning](https://openaccess.thecvf.com/content/ICCV2025/papers/Wu_CATP-LLM_Empowering_Large_Language_Models_for_Cost-Aware_Tool_Planning_ICCV_2025_paper.pdf) *(ICCV 2025)* | Shared | [Code](https://github.com/duowuyms/OpenCATP-LLM) |
| [**SP-VLA**: A Joint Model Scheduling and Token Pruning Approach for VLA Model Acceleration](https://arxiv.org/abs/2506.12723v3) *(arXiv 2025)* | Act | [Code](https://github.com/ChildTang/SP-VLA) |
| [**Hi Robot**: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models](https://arxiv.org/abs/2502.19417v2) *(arXiv 2025)* | Mind, Act |  |
| [**HAMSTER**: Hierarchical Action Models For Open-World Robot Manipulation](https://arxiv.org/abs/2502.05485) *(2025)* | Mind, Act | [Code](https://github.com/liyi14/HAMSTER_beta) |
| [**SayCan** · Do As I Can, Not As I Say: Grounding Language in Robotic Affordances](https://proceedings.mlr.press/v205/ichter23a.html) *(CoRL 2023)* | Mind, Mind2Act | [Code](https://github.com/google-research/google-research/tree/master/saycan) |
| [**ProgPrompt**: Generating Situated Robot Task Plans using Large Language Models](https://doi.org/10.1109/ICRA48891.2023.10161317) *(ICRA 2023)* | Mind, Mind2Act | [Code](https://github.com/NVlabs/progprompt-vh) |
| [**Code as Policies**: Language Model Programs for Embodied Control](https://code-as-policies.github.io/) *(ICRA 2023)* | Mind, Mind2Act, Act | [Code](https://github.com/google-research/google-research/tree/master/code_as_policies) |
| [**VoxPoser**: Composable 3D Value Maps for Robotic Manipulation with Language Models](https://arxiv.org/abs/2307.05973v2) *(arXiv 2023)* | Mind, Act | [Code](https://github.com/huangwl18/VoxPoser) |
| [**PDDLStream**: Integrating Symbolic Planners and Blackbox Samplers via Optimistic Adaptive Planning](https://doi.org/10.1609/icaps.v30i1.6739) *(2020)* | Mind, Act | [Code](https://github.com/caelan/pddlstream) |
| [**RoCo**](https://arxiv.org/abs/2307.04738) | Mind, Mind2Act |  |
| [**SayPlan**](https://arxiv.org/abs/2307.06135) | Mind, Mind2Act |  |
| [**RoboScript**](https://arxiv.org/abs/2402.14623) | Mind, Mind2Act |  |
| [**RoboHarness**](https://arxiv.org/abs/2607.18060) | Mind, Mind2Act |  |
| [**Inner Monologue**](https://arxiv.org/abs/2207.05608) | Mind, Mind2Act |  |
| [**MALMM**](https://arxiv.org/abs/2411.17636) | Mind, Mind2Act |  |
| [**CoPa**](https://arxiv.org/abs/2403.08248) | Mind, Act |  |
| [**MOKA**](https://arxiv.org/abs/2403.03174) | Mind, Act |  |
| [**OK-Robot**](https://arxiv.org/abs/2401.12202) | Mind, Act |  |
| [**PIVOT**](https://arxiv.org/abs/2402.07872) | Mind, Act |  |

<a id="32-state-monitoring--recovery"></a>
<a id="harness-state-monitoring-recovery"></a>
### State, Monitoring & Recovery

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**RoboStream**: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics](https://arxiv.org/abs/2603.12939v2) *(arXiv 2026)* | Mind, Mind2Act | [Code](https://github.com/yu2hi13/RoboStream) |
| [**RoboHarn-Evo**: Evolving Hierarchical Physical Knowledge for Self-Improving Robotic Manipulation](https://arxiv.org/html/2609.37583v2) *(arXiv 2026)* | Mind, Mind2Act |  |
| [**Code-as-Monitor**: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhou_Code-as-Monitor_Constraint-aware_Visual_Programming_for_Reactive_and_Proactive_Robotic_Failure_CVPR_2025_paper.pdf) *(CVPR 2025)* | Mind2Act |  |
| [**Statler**: State-Maintaining Language Models for Embodied Reasoning](https://arxiv.org/abs/2306.17840v4) *(ICRA 2024)* | Mind | [Code](https://github.com/ripl/statler) |
| [**ConceptGraphs**: Open-Vocabulary 3D Scene Graphs for Perception and Planning](https://concept-graphs.github.io/) *(ICRA 2024)* | Mind | [Code](https://github.com/concept-graphs/concept-graphs) |
| [**DROC** · Distilling and Retrieving Generalizable Knowledge for Robot Manipulation via Language Corrections](https://arxiv.org/abs/2311.10678v2) *(ICRA 2024)* | Mind, Mind2Act | [Code](https://github.com/Stanford-ILIAD/droc) |
| [**DoReMi**: Grounding Language Model by Detecting and Recovering from Plan-Execution Misalignment](https://arxiv.org/abs/2307.00329v4) *(IROS 2024)* | Mind2Act |  |
| [**ReKep**: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/abs/2409.01652v2) *(arXiv 2024)* | Mind2Act | [Code](https://github.com/huangwl18/ReKep) |
| [**Inner Monologue**: Embodied Reasoning through Planning with Language Models](https://proceedings.mlr.press/v205/huang23c.html) *(CoRL 2023)* | Mind, Mind2Act |  |
| [**SuccessVQA** · Vision-Language Models as Success Detectors](https://arxiv.org/abs/2303.07280v1) *(arXiv 2023)* | Mind2Act |  |
| [**REFLECT**: Summarizing Robot Experiences for Failure Explanation and Correction](https://proceedings.mlr.press/v229/liu23g.html) *(CoRL 2023)* | Mind, Mind2Act | [Code](https://github.com/real-stanford/reflect) |
| [**KnowNo** · Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners](https://proceedings.mlr.press/v229/ren23a.html) *(CoRL 2023)* | Mind | [Code](https://github.com/google-research/google-research/tree/master/language_model_uncertainty) |
| [**KnowRob**: A Knowledge Processing Infrastructure for Cognition-Enabled Robots](https://journals.sagepub.com/doi/10.1177/0278364913481635) *(IJRR 2013)* | Mind | [Code](https://github.com/knowrob/knowrob) |
| [**MemER**](https://arxiv.org/abs/2510.20328) | Mind, Mind2Act |  |
| [**RoboEXP**](https://arxiv.org/abs/2402.15487) | Mind, Mind2Act |  |
| [**EmbodiedRAG**](https://arxiv.org/abs/2410.23968) | Mind, Mind2Act |  |
| [**RoboMemory**](https://arxiv.org/abs/2508.01415) | Mind, Mind2Act |  |
| [**FailSafe**](https://arxiv.org/abs/2510.01642) | Mind2Act |  |
| [**SAFE**](https://arxiv.org/abs/2506.09937) | Act |  |
| [**Sentinel**](https://arxiv.org/abs/2410.04640) | Mind, Act |  |

<a id="33-runtime-system"></a>
<a id="harness-runtime-system"></a>
### Runtime System

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**RoboECC**: Multi-Factor-Aware Edge-Cloud Collaborative Deployment for VLA Models](https://arxiv.org/abs/2603.20711v2) *(arXiv 2026)* | Shared | [Code](https://github.com/zhengzihaoPKU/RoboECC) |
| [**ROSA**: A Robotics Foundation Model Serving System for Robot Factories](https://arxiv.org/abs/2607.01088v1) *(arXiv 2026)* | Shared |  |
| [**OpenRUA**: Robot-Use Agents Are Zero-Shot Visuomotor Policies](https://arxiv.org/abs/2610.02459) *(arXiv 2026)* | Mind, Act, Mind2Act |  |
| [**SkyML**: A MLaaS Federation Design for Multicloud-Based Multimedia Analytics](https://doi.org/10.1109/TMM.2024.3521768) *(IEEE Transactions on Multimedia 2025)* | Shared | [Code](https://github.com/ShuzhaoXie/Armol) |
| [**RTC** · Real-Time Execution of Action Chunking Flow Policies](https://papers.nips.cc/paper_files/paper/2025/hash/300ccb2187dedd4edcc07f7e76d8e553-Abstract-Conference.html) *(NeurIPS 2025)* | Act | [Code](https://github.com/Physical-Intelligence/real-time-chunking-kinetix) |
| [**DICE**: Staleness-Centric Optimizations for Parallel Diffusion MoE Inference](https://openaccess.thecvf.com/content/ICCV2025/papers/Luo_DICE_Staleness-Centric_Optimizations_for_Parallel_Diffusion_MoE_Inference_ICCV_2025_paper.pdf) *(ICCV 2025)* | Shared | [Code](https://github.com/Cobalt-27/DICE) |
| [**CompactFusion** · Accelerating Parallel Diffusion Model Serving with Residual Compression](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c1397359f98b2f6b4e6b980dc7e935f8-Abstract-Conference.html) *(NeurIPS 2025)* | Shared | [Code](https://github.com/Cobalt-27/CompactFusion) |
| [**FogROS2-FT**: Fault Tolerant Cloud Robotics](https://arxiv.org/abs/2412.05408v1) *(IROS 2024)* | Shared | [Code](https://github.com/KeplerC/FogROS2-FT) |
| [**AutoRT**: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents](https://arxiv.org/abs/2401.12963) *(2024)* | Mind, Mind2Act |  |
| [**JointConfig** · Adaptive Joint Configuration Optimization for Collaborative Inference in Edge-Cloud Systems](https://link.springer.com/article/10.1007/s11432-023-3957-4) *(Science China Information Sciences 2024)* | Shared |  |
| [**FogROS2**: An Adaptive Platform for Cloud and Fog Robotics Using ROS 2](https://arxiv.org/abs/2205.09778v3) *(ICRA 2023)* | Shared | [Code](https://github.com/BerkeleyAutomation/FogROS2) |
| [**JAVP**: Joint-Aware Video Processing with Edge-Cloud Collaboration for DNN Inference](https://pages.mmlab.top/publications/mm23-JAVP.pdf) *(ACM MM 2023)* | Shared |  |
| [**ROS 2** · Robot Operating System 2: Design, Architecture, and Uses in the Wild](https://arxiv.org/abs/2211.07752) *(Science Robotics 2022)* | Shared |  |
| [**ARMOL** · Cost Effective MLaaS Federation: A Combinatorial Reinforcement Learning Approach](https://doi.org/10.1109/INFOCOM48880.2022.9796701) *(IEEE INFOCOM 2022)* | Shared |  |
| [**A2** · Joint Model and Data Adaptation for Cloud Inference Serving](https://hub.hku.hk/handle/10722/317992) *(IEEE RTSS 2021)* | Shared |  |
| [**JALAD**: Joint Accuracy- and Latency-Aware Deep Structure Decoupling for Edge-Cloud Execution](https://arxiv.org/abs/1812.10027) *(arXiv 2018)* | Shared |  |
| [**CloudGripper**](https://arxiv.org/abs/2309.12786) | Shared |  |
| [**XPolicyLab**](https://arxiv.org/abs/2608.09892v3) | Shared |  |

[Back to topics](#domains)

<a id="4-evaluation"></a>
## Evaluation

<a id="41-capability-coverage"></a>
<a id="evaluation-capability-coverage"></a>
### Capability Coverage

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**LIBERO-CF** · When Vision Overrides Language: Evaluating and Mitigating Counterfactual Failures in VLAs](https://arxiv.org/abs/2602.17659v2) *(arXiv 2026)* | Mind | [Code](https://github.com/yuffish/VLA-CF) |
| [**Spa-Bench**: A Real-Robot Benchmark for Spatial Grounding in Vision-Language-Action Models](https://arxiv.org/abs/2610.12696v1) *(arXiv 2026)* | Mind | [Code](https://github.com/justintiensmith/Spa-Bench) |
| [**GeoMIND**: A Benchmark for Spatial Understanding in Robotic Manipulation](https://arxiv.org/abs/2611.12175v1) *(arXiv 2026)* | Mind |  |
| [**RoboMME**: Benchmarking and Understanding Memory for Robotic Generalist Policies](https://arxiv.org/abs/2603.04639v3) *(arXiv 2026)* | Mind | [Code](https://github.com/RoboMME/robomme_benchmark) |
| [**MIKASA-Robo-VLA**: Benchmarking Memory in VLA Models for Long-Horizon Manipulation](https://arxiv.org/abs/2610.00604v1) *(arXiv 2026)* | Mind | [Code](https://github.com/CognitiveAISystems/MIKASA-Robo) |
| [**Bench2Dex**: Benchmarking Visuo-Tactile Bimanual Dexterous Manipulation Across Dexterous Hands](https://arxiv.org/abs/2609.15726v1) *(arXiv 2026)* | Act | [Code](https://github.com/Bench2Dex/Bench2Dex) |
| [**RoboDyna** · Benchmarking Robotic Manipulation under Physically Realistic Dynamics](https://robodyna.github.io/robodyna/paper/robodyna_neurips2026_workshop.pdf) *(2026)* | Act | [Code](https://github.com/RoboDyna/robodyna) |
| [**LIBERO-MAX**: Do Robot Policies Adapt When the World Changes?](https://arxiv.org/abs/2609.36518v1) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/liberomax/LIBERO-MAX) |
| [**Embodied Playground**: A Long-Horizon Agentic Robotics Benchmark for Physical, Strategic, and Spatial Reasoning](https://arxiv.org/abs/2610.27039v1) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/Winniechen2002/Embodied-Playground) |
| [**RoboCasa365**: A Large-Scale Simulation Framework for Training and Benchmarking Generalist Robots](https://arxiv.org/abs/2603.04356) *(arXiv 2026)* | Mind, Act |  |
| [**Mind2Act World**: A Diagnostic Benchmark for Embodied Mind, Physical Action, and Mind-Action Composition in Robotic Manipulation](https://arxiv.org/abs/2611.26444v1) *(arXiv 2026)* | Mind, Act, Mind2Act | [Code](https://github.com/Mind2Act-Benchmark/Mind2Act_World) |
| [**RMBench**: Memory-Dependent Robotic Manipulation Benchmark with Insights into Policy Design](https://arxiv.org/abs/2603.01229v4) *(arXiv 2026)* | Mind, Mind2Act |  |
| [**RoboDojo**: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) *(arXiv 2026)* | Mind, Act |  |
| [**RoboColiseum** · Frontier LLMs Enter the World of Robotics: A Cross-Model Evaluation on RoboColiseum](https://arxiv.org/abs/2610.27865) *(arXiv 2026)* | Mind, Mind2Act |  |
| [**IMBench**: A Benchmark for Intuitive Robotic Manipulation](https://arxiv.org/abs/2607.15641) *(arXiv 2026)* | Mind2Act |  |
| [**LIBERO-Plus**: A Progressive Robustness Benchmark for Visual-Language-Action Models](https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBERO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Models_CVPR_2026_paper.html) *(CVPR 2026)* | Mind2Act |  |
| [**EBench**: Elemental Diagnosis of Generalist Mobile Manipulation Policies](https://arxiv.org/abs/2606.18239) *(arXiv 2026)* | Mind, Act |  |
| [**LongBench**: Evaluating Robotic Manipulation Policies on Real-World Long-Horizon Tasks](https://arxiv.org/abs/2604.16788) *(arXiv 2026)* | Mind2Act |  |
| [**RoboLab**: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://arxiv.org/abs/2604.09860) *(arXiv 2026)* | Act, Mind2Act |  |
| [**Embodied First Exam**: An Agentic Robotics Benchmark for Coding Agents](https://www.embodied-first-exam.ai) *(Benchmark 2026)* | Mind, Mind2Act |  |
| [**EmbodiedBench**: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents](https://arxiv.org/abs/2502.09560) *(arXiv 2025)* | Mind, Act | [Code](https://github.com/EmbodiedBench/EmbodiedBench) |
| [**RoboTwin 2.0**: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://arxiv.org/abs/2506.18088) *(arXiv 2025)* | Act |  |
| [**MoDeSuite**: Robot Learning Task Suite for Benchmarking Mobile Manipulation with Deformable Objects](https://arxiv.org/abs/2507.21796) *(arXiv 2025)* | Act |  |
| [**GENMANIP**: LLM-driven Simulation for Generalizable Instruction-Following Manipulation](https://arxiv.org/abs/2506.10966) *(arXiv 2025)* | Mind2Act |  |
| [**RoboCerebra**: A Large-scale Benchmark for Long-horizon Robotic Manipulation Evaluation](https://arxiv.org/abs/2506.06677) *(arXiv 2025)* | Mind, Mind2Act |  |
| [**VLABench**: A Large-Scale Benchmark for Language-Conditioned Robotics Manipulation with Long-Horizon Reasoning Tasks](https://arxiv.org/abs/2412.18194) *(arXiv 2024)* | Mind, Act |  |
| [**BEHAVIOR-1K**: A Human-Centered, Embodied AI Benchmark with 1,000 Everyday Activities and Realistic Simulation](https://arxiv.org/abs/2403.09227) *(arXiv 2024)* | Mind, Act |  |
| [**LIBERO**: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310v2) *(arXiv 2023)* | Mind, Act | [Code](https://github.com/Lifelong-Robot-Learning/LIBERO) |
| [**CALVIN**: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks](https://arxiv.org/abs/2112.03227) *(arXiv 2021)* | Mind, Act |  |
| [**RLBench**: The Robot Learning Benchmark & Learning Environment](https://arxiv.org/abs/1909.12271) *(RA-L 2019)* | Act |  |

<a id="42-protocols"></a>
<a id="evaluation-protocols"></a>
### Protocols

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**ATOM-Bench**: A Real-World Benchmark for Atomic Skills and Compositional Generalization in Manipulation Policies](https://arxiv.org/abs/2606.16826v1) *(arXiv 2026)* | Act, Mind2Act |  |
| [**RoboDyna** · Benchmarking Robotic Manipulation under Physically Realistic Dynamics](https://robodyna.github.io/robodyna/paper/robodyna_neurips2026_workshop.pdf) *(2026)* | Act, Mind2Act | [Code](https://github.com/RoboDyna/robodyna) |
| [**Embodied Playground**: A Long-Horizon Agentic Robotics Benchmark for Physical, Strategic, and Spatial Reasoning](https://arxiv.org/abs/2610.27039v1) *(arXiv 2026)* | Mind, Act, Mind2Act | [Code](https://github.com/Winniechen2002/Embodied-Playground) |
| [**RobotWorld**: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments](https://arxiv.org/abs/2610.10409v1) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/robotworldai/robotworld) |
| [**X2Real**: an eXtensive simulation benchmark for real-world generalist policies](https://arxiv.org/abs/2609.27449v2) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/X-Square-Robot/x2real) |
| [**Mind2Act World**: A Diagnostic Benchmark for Embodied Mind, Physical Action, and Mind-Action Composition in Robotic Manipulation](https://arxiv.org/abs/2611.26444v1) *(arXiv 2026)* | Mind, Act, Mind2Act | [Code](https://github.com/Mind2Act-Benchmark/Mind2Act_World) |
| [**ManipulationNet**: An Infrastructure for Benchmarking Real-World Robot Manipulation with Physical Skill Challenges and Embodied Multimodal Reasoning](https://arxiv.org/abs/2603.04363) *(arXiv 2026)* | Shared |  |
| [**LIBERO-CF** · When Vision Overrides Language: Evaluating and Mitigating Counterfactual Failures in VLAs](https://arxiv.org/abs/2602.17659) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/yuffish/VLA-CF) |
| [**Faster and Better?** Benchmark Bugs and Design Limitations Distort the Evaluation of Vision-Language-Action Acceleration](https://arxiv.org/abs/2609.37771) *(arXiv 2026)* | Shared, Mind2Act |  |
| [**PhAIL**: A Real-Robot VLA Benchmark and Distributional Methodology](https://arxiv.org/abs/2605.29710) *(arXiv 2026)* | Mind2Act |  |
| [**Colosseum V2**: Benchmarking Generalization for Vision-Language-Action Models](https://arxiv.org/abs/2605.27759) *(arXiv 2026)* | Act, Mind2Act |  |
| [**VLA-REPLICA**: A Low-Cost, Reproducible Benchmark for Real-World Evaluation of Vision-Language-Action Models](https://arxiv.org/abs/2605.20774) *(arXiv 2026)* | Act |  |
| [**LIBERO-PRO**: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization](https://arxiv.org/abs/2510.03827) *(arXiv 2025)* | Mind2Act |  |
| [**RoboChallenge**: Large-scale Real-robot Evaluation of Embodied Policies](https://arxiv.org/abs/2510.17950) *(arXiv 2025)* | Act |  |
| [**REALM**: A Real-to-Sim Validated Benchmark for Generalization in Robotic Manipulation](https://arxiv.org/abs/2512.19562) *(arXiv 2025)* | Act |  |
| [**SimplerEnv** · Evaluating Real-World Robot Manipulation Policies in Simulation](https://arxiv.org/abs/2405.05941) *(arXiv 2024)* | Act |  |
| [**THE COLOSSEUM**: A Benchmark for Evaluating Generalization for Robotic Manipulation](https://arxiv.org/abs/2402.08191) *(RSS 2024)* | Act |  |
| [**RoboWM-Bench**](https://arxiv.org/abs/2604.19092) | Mind2Act |  |

<a id="43-metrics--evidence-ladder"></a>
<a id="evaluation-metrics-evidence-ladder"></a>
### Metrics & Evidence Ladder

| Paper | Focus | Code |
| :--- | :--- | :---: |
| [**RobotWorld**: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments](https://arxiv.org/abs/2610.10409v1) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/robotworldai/robotworld) |
| [**SoftVTBench**: A Deformation-Aware Visuo-Tactile Dataset and Benchmark for Deformable-Object Manipulation](https://arxiv.org/abs/2608.18701v1) *(arXiv 2026)* | Act | [Code](https://github.com/TuojingAI/SoftVTBench) |
| [**X2Real**: an eXtensive simulation benchmark for real-world generalist policies](https://arxiv.org/abs/2609.27449v2) *(arXiv 2026)* | Mind, Act | [Code](https://github.com/X-Square-Robot/x2real) |
| [**PRM-as-a-Judge**: A Dense Evaluation Paradigm for Fine-Grained Robotic Auditing](https://arxiv.org/abs/2603.21669v1) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/YuyangLiu2003/PRM-as-a-Judge) |
| [**PRM-as-a-Judge 1.5**: A Toolkit for Robot Process Assessment](https://arxiv.org/abs/2608.14284v1) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/YuyangLiu2003/PRM-as-a-Judge) |
| [**Robo2Process**: Benchmarking and Learning Process-Aware Understanding in Vision-Language Robotic Manipulation](https://arxiv.org/abs/2606.13040v4) *(arXiv 2026)* | Mind | [Code](https://github.com/ProcessBench-2026/RoboProcessBench) |
| [**VLA-FixBench** · Can VLMs Diagnose and Recover from VLA Manipulation Faults?](https://proceedings.mlr.press/v306/yan26r.html) *(ICML 2026)* | Mind2Act |  |
| [**LIBERO-RECOVER**: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models](https://arxiv.org/abs/2609.05178v3) *(arXiv 2026)* | Mind2Act | [Code](https://github.com/liulin815/LIBERO-Recovery) |
| [**RoboReward**: General-Purpose Vision-Language Reward Models for Robotics](https://arxiv.org/abs/2601.00675) *(arXiv 2026)* | Mind2Act |  |
| [**RoboEval**: Where Robotic Manipulation Meets Structured and Scalable Evaluation](https://arxiv.org/html/2507.00435v2) *(arXiv 2025)* | Act |  |
| [**RoboArena**: Distributed Real-World Evaluation of Generalist Robot Policies](https://arxiv.org/abs/2506.18123) *(arXiv 2025)* | Act |  |
| [**D&A**](https://arxiv.org/abs/2611.03622) | Mind2Act |  |
| [**TOPReward**](https://arxiv.org/abs/2602.19313) | Mind2Act |  |

[Back to topics](#domains)

## Related Surveys

| Year | Survey | Central question |
| :---: | :--- | :--- |
| 2026 | [**Grover et al.** · Embodied Foundation Models at the Edge: A Survey of Deployment Constraints and Mitigation Strategies](https://arxiv.org/abs/2603.16952v2) | Which deployment constraints decide whether embodied foundation models run reliably at the edge? |
| 2026 | [**Wang et al.** · Vision-Language-Action in Robotics: A Survey of Datasets, Benchmarks, and Data Engines](https://arxiv.org/abs/2604.23001v1) | How should datasets, benchmarks, and data engines evolve for VLA research? |
| 2026 | [**Ma et al.** · Robot Learning from Human Videos: A Survey](https://arxiv.org/abs/2604.27621v1) | How can human videos be turned into robot skills? |
| 2026 | [**Hou et al.** · World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080v1) | What roles do world models play in robot learning? |
| 2026 | [**Qin et al.** · Towards Agentic Robots: Model, Data, Environment, and Harness](https://arxiv.org/abs/2610.20442v1) | How can agentic functions be combined into a complete robot system? |
| 2025 | [**Long et al.** · A Survey: Learning Embodied Intelligence from Physical Simulators and World Models](https://arxiv.org/abs/2507.00917v3) | How do physical simulators and world models jointly support embodied learning? |
| 2025 | [**Zhong et al.** · A Survey on Vision-Language-Action Models: An Action Tokenization Perspective](https://arxiv.org/abs/2507.01925v1) | How do VLA models differ in the action tokens they produce? |
| 2025 | [**Liang et al.** · Large Model Empowered Embodied AI: A Survey on Decision-Making and Embodied Learning](https://arxiv.org/abs/2508.10399v1) | How do large models improve embodied decision-making and learning? |
| 2025 | [**Shao et al.** · Large VLM-based Vision-Language-Action Models for Robotic Manipulation: A Survey](https://arxiv.org/abs/2508.13073v3) | How are VLA models built on large vision–language models (VLMs) structured and extended for manipulation? |
| 2025 | [**Li et al.** · Survey of Vision-Language-Action Models for Embodied Manipulation](https://arxiv.org/abs/2508.15201v2) | How are VLA models for manipulation built, trained, and evaluated? |
| 2025 | [**Bai et al. (unified)** · Towards a Unified Understanding of Robot Manipulation: A Comprehensive Survey](https://arxiv.org/abs/2510.10903v2) | How can manipulation methods, data, and bottlenecks be organized in one taxonomy? |
| 2025 | [**Yu et al.** · A Survey on Efficient Vision-Language-Action Models](https://arxiv.org/abs/2510.24795v3) | How can VLA efficiency be improved across model, training, and data? |
| 2025 | [**Bai et al. (planning)** · Embodied Robot Manipulation in the Era of Foundation Models: Planning and Learning Perspectives](https://arxiv.org/abs/2512.22983v2) | How do foundation models serve planning and action modeling in manipulation? |
| 2024 | [**Xu et al.** · A Survey on Robotics with Foundation Models: toward Embodied AI](https://arxiv.org/abs/2402.02385v1) | How do foundation models support manipulation from high-level planning to low-level control? |
| 2024 | [**Ma et al.** · A Survey on Vision-Language-Action Models for Embodied AI](https://arxiv.org/abs/2405.14093v8) | What are the components, control policies, and task planners of VLA models? |
| 2024 | [**Liu et al.** · Aligning Cyber Space with Physical World: A Comprehensive Survey on Embodied AI](https://arxiv.org/abs/2407.06886v8) | How do multimodal large models and world models advance embodied AI? |
| 2023 | [**Firoozi et al.** · Foundation Models in Robotics: Applications, Challenges, and the Future](https://arxiv.org/abs/2312.07843v1) | How do pretrained foundation models improve perception, decision-making, and control? |
| 2023 | [**Hu et al.** · Toward General-Purpose Robots via Foundation Models: A Survey and Meta-Analysis](https://arxiv.org/abs/2312.08782v3) | How can foundation models make robots general-purpose, and what would a robotics-specific one be? |
| 2021 | [**Kroemer et al.** · A Review of Robot Learning for Manipulation: Challenges, Representations, and Algorithms](https://jmlr.org/papers/v22/19-804.html) | How can manipulation learning be formalized in one framework? |
| 2021 | [**Garrett et al.** · Integrated Task and Motion Planning](https://doi.org/10.1146/annurev-control-091420-084139) | How can discrete task planning and continuous motion planning be solved together? |

<a id="5-foundational-manipulation-classics"></a>
## Foundations

| Paper |
| :--- |
| [Visual Verification Enables Inference-time Steering and Autonomous Policy Improvement](https://www.roboticsproceedings.org/rss22/p079.html) *(RSS 2026)* |
| [Sparse ActionGen: Accelerating Diffusion Policy with Real-time Pruning](https://arxiv.org/abs/2601.12894v2) *(arXiv 2026)* |
| [VLA-Cache: Efficient Vision-Language-Action Manipulation via Adaptive Token Caching](https://arxiv.org/abs/2502.02175v2) *(arXiv 2025)* |
| [Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets](https://arxiv.org/abs/2504.02792) *(2025)* |
| [Unified Video Action Model](https://arxiv.org/abs/2503.00200) *(2025)* |
| [UP-VLA: A Unified Understanding and Prediction Model for Embodied Agent](https://proceedings.mlr.press/v267/zhang25w.html) *(ICML 2025)* |
| [RoboBrain 2.0 Technical Report](https://arxiv.org/abs/2507.02029v5) *(arXiv 2025)* |
| [OneTwoVLA: A Unified Vision-Language-Action Model with Adaptive Reasoning](https://arxiv.org/abs/2505.11917) *(2025)* |
| [Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030) *(2025)* |
| [Mastering diverse control tasks through world models](https://doi.org/10.1038/s41586-025-08744-2) *(Nature 2025)* |
| [Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020v1) *(arXiv 2025)* |
| [Galaxea Open-World Dataset and G0 Dual-System VLA Model](https://arxiv.org/abs/2509.00576v1) *(arXiv 2025)* |
| [FLARE: Robot Learning with Implicit World Modeling](https://arxiv.org/abs/2505.15659) *(2025)* |
| [DexVLA: Vision-Language Model with Plug-In Diffusion Expert for General Robot Control](https://proceedings.mlr.press/v305/wen25b.html) *(CoRL 2025)* |
| [CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_CoT-VLA_Visual_Chain-of-Thought_Reasoning_for_Vision-Language-Action_Models_CVPR_2025_paper.html) *(CVPR 2025)* |
| [Vision-Language Foundation Models as Effective Robot Imitators](https://proceedings.iclr.cc/paper_files/paper/2024/file/71639c317fb0bf398835627b4418693e-Paper-Conference.pdf) *(ICLR 2024)* |
| [Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://proceedings.iclr.cc/paper_files/paper/2024/file/2c37c5bcef24b9541550261dcd63261b-Paper-Conference.pdf) *(ICLR 2024)* |
| [TinyVLA: Towards Fast, Data-Efficient Vision-Language-Action Models for Robotic Manipulation](https://arxiv.org/abs/2409.12514) *(2024)* |
| [RoboDreamer: Learning Compositional World Models for Robot Imagination](https://arxiv.org/abs/2404.12377) *(2024)* |
| [RVT-2: Learning Precise Manipulation from Few Demonstrations](https://doi.org/10.15607/RSS.2024.XX.055) *(RSS 2024)* |
| [RT-H: Action Hierarchies using Language](https://doi.org/10.15607/RSS.2024.XX.049) *(RSS 2024)* |
| [GR-2: A Generative Video-Language-Action Model with Web-Scale Knowledge for Robot Manipulation](https://arxiv.org/abs/2410.06158) *(2024)* |
| [3D Diffusion Policy: Generalizable Visuomotor Policy Learning via Simple 3D Representations](https://doi.org/10.15607/RSS.2024.XX.067) *(RSS 2024)* |
| [3D Diffuser Actor: Policy Diffusion with 3D Scene Representations](https://arxiv.org/abs/2402.10885) *(2024)* |
| [Where are we in the search for an Artificial Visual Cortex for Embodied Intelligence?](https://arxiv.org/abs/2303.18240) *(2023)* |
| [VIMA: Robot Manipulation with Multimodal Prompts](https://proceedings.mlr.press/v202/jiang23b.html) *(ICML 2023)* |
| [TidyBot: Personalized Robot Assistance with Large Language Models](https://doi.org/10.1109/IROS55552.2023.10341577) *(IROS 2023)* |
| [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) *(2023)* |
| [SayPlan: Grounding Large Language Models using 3D Scene Graphs for Scalable Robot Task Planning](https://proceedings.mlr.press/v229/rana23a.html) *(CoRL 2023)* |
| [RVT: Robotic View Transformer for 3D Object Manipulation](https://proceedings.mlr.press/v229/goyal23a.html) *(CoRL 2023)* |
| [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://proceedings.mlr.press/v229/zitkovich23a.html) *(CoRL 2023)* |
| [RT-1: Robotics Transformer for Real-World Control at Scale](https://doi.org/10.15607/RSS.2023.XIX.025) *(RSS 2023)* |
| [R3M: A Universal Visual Representation for Robot Manipulation](https://proceedings.mlr.press/v205/nair23a.html) *(CoRL 2023)* |
| [Perceiver-Actor: A Multi-Task Transformer for Robotic Manipulation](https://proceedings.mlr.press/v205/shridhar23a.html) *(CoRL 2023)* |
| [PaLM-E: An Embodied Multimodal Language Model](https://proceedings.mlr.press/v202/driess23a.html) *(ICML 2023)* |
| [Learning Universal Policies via Text-Guided Video Generation](https://proceedings.neurips.cc/paper_files/paper/2023/file/1d5b9233ad716a43be5c0d3023cb82d0-Paper-Conference.pdf) *(NeurIPS 2023)* |
| [Eureka: Human-Level Reward Design via Coding Large Language Models](https://arxiv.org/abs/2310.12931) *(2023)* |
| [Act3D: 3D Feature Field Transformers for Multi-Task Robotic Manipulation](https://proceedings.mlr.press/v229/gervet23a.html) *(CoRL 2023)* |
| [What Matters in Learning from Offline Human Demonstrations for Robot Manipulation](https://proceedings.mlr.press/v164/mandlekar22a.html) *(CoRL 2022)* |
| [VIP: Towards Universal Visual Reward and Representation via Value-Implicit Pre-Training](https://arxiv.org/abs/2210.00030) *(2022)* |
| [CLIPort: What and Where Pathways for Robotic Manipulation](https://proceedings.mlr.press/v164/shridhar22a.html) *(CoRL 2022)* |
| [BC-Z: Zero-Shot Task Generalization with Robotic Imitation Learning](https://proceedings.mlr.press/v164/jang22a.html) *(CoRL 2022)* |
| [A Generalist Agent](https://openreview.net/forum?id=1ikK0kHjvj) *(2022)* |
| [Transporter Networks: Rearranging the Visual World for Robotic Manipulation](https://proceedings.mlr.press/v155/zeng21a.html) *(CoRL 2021)* |
| [Residual Reinforcement Learning for Robot Control](https://doi.org/10.1109/ICRA.2019.8794127) *(ICRA 2019)* |
| [Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control](https://arxiv.org/abs/1812.00568) *(arXiv 2018)* |
| [Scalable Deep Reinforcement Learning for Vision-Based Robotic Manipulation](https://proceedings.mlr.press/v87/kalashnikov18a.html) *(CoRL 2018)* |
| [End-to-End Training of Deep Visuomotor Policies](http://jmlr.org/papers/v17/15-522.html) *(2016)* |
| [Logic-Geometric Programming: An Optimization-Based Approach to Combined Task and Motion Planning](https://www.ijcai.org/Proceedings/15/Papers/274.pdf) *(2015)* |
| [Integrated task and motion planning in belief space](https://doi.org/10.1177/0278364913484072) *(IJRR 2013)* |
| [Finding Locally Optimal, Collision-Free Trajectories with Sequential Convex Optimization](https://doi.org/10.15607/RSS.2013.IX.031) *(RSS 2013)* |
| Thinking, Fast and Slow *(2011)* |
| [A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning](https://proceedings.mlr.press/v15/ross11a.html) *(2011)* |
| [CHOMP: Gradient optimization techniques for efficient motion planning](https://doi.org/10.1109/ROBOT.2009.5152817) *(ICRA 2009)* |
| [Visual servo control. I. Basic approaches](https://doi.org/10.1109/MRA.2006.250573) *(2006)* |
| [RRT-connect: An efficient approach to single-query path planning](https://doi.org/10.1109/ROBOT.2000.844730) *(ICRA 2000)* |
| [Probabilistic roadmaps for path planning in high-dimensional configuration spaces](https://doi.org/10.1109/70.508439) *(ICRA 1996)* |
| [Impedance Control: An Approach to Manipulation: Part III—Applications](https://doi.org/10.1115/1.3140701) *(IEEE T-RO 1985)* |
| [Hybrid Position/Force Control of Manipulators](https://doi.org/10.1115/1.3139652) *(IEEE T-RO 1981)* |
| [Strips: A new approach to the application of theorem proving to problem solving](https://doi.org/10.1016/0004-3702(71)90010-5) *(Artificial Intelligence 1971)* |

[Back to topics](#domains)

## Citation

```bibtex
@unpublished{mind2act2026survey,
  title  = {From Intent to Outcome: A Survey of Mind-Act Coordination in Robotic Manipulation},
  author = {{Mind2Act Survey Team}},
  year   = {2026},
  note   = {Manuscript},
  url    = {https://github.com/SinceTodayL/Awesome-Mind2Act}
}
```

[Mind2Act World BibTeX](https://arxiv.org/bibtex/2611.26444)

## Contributing

See the [contribution guide](CONTRIBUTING.md) to add a paper or update a link.

## License

[MIT](LICENSE)
