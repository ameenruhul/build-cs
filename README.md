# BuildCS

**Learn computer science by building computer science.**

An open-source, self-paced engineering learning community initiated for undergraduate engineering students in Bangladesh, open to learners everywhere.

We study operating systems, compilers, databases, networks, computer architecture, graphics, numerical methods and industrial computing. Why not build the systems we study? AI-assisted development makes ambitious projects more approachable, but it does not replace the need to understand, test and explain them.

## Start here

1. Browse the [40 engineering challenges](#challenge-catalog). Choose one that interests you, not one you already know how to solve.
2. Fork this repository on GitHub. Clone your fork and create a branch for your challenge. You may work alone or with friends.
3. Open the selected challenge folder. Read its README and set an achievable first milestone. Fill in its DESIGN.md and LEARNING_LOG.md.
4. Implement in that folder's `src/` directory (or a structure appropriate for your language). Add tests, a reproducible run command and evidence in VALIDATION.md. Push progress to **your fork** regularly.
5. Ask questions in GitHub Discussions if enabled, or open a relevant issue. Link to your fork, commit, minimal example and what you tried. Never paste secrets.
6. Join optional mentoring sessions when announced. Bring a working demonstration or a specific engineering question. There are no mandatory deadlines, attendance requirements or promises of individual mentoring.
7. When you have something to share, open a pull request adding an entry to [showcase/](showcase/README.md). Your implementation remains in your own fork or linked public repository; do not submit your entire source tree to the central repository unless agreed.

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-FORK.git
cd YOUR-FORK
git switch -c challenge-06-compiler
# Read challenges/06-c-compiler/README.md and start building.
git add challenges/06-c-compiler
git commit -m "Start compiler challenge: define scope and tests"
git push -u origin challenge-06-compiler
```

Replace the uppercase placeholders with your actual fork details. If you already have a standalone project repository, you can use it instead; link back to the challenge and maintain the same learning evidence.

## What this community is (and is not)

- **Open source:** challenge materials and participant contributions should be public under compatible open-source terms; respect third-party licenses and attribution.
- **Learning first:** use AI to help you understand, implement, debug and test; never treat generated code as automatically correct.
- **Engineering, not novelty:** known algorithms, public specifications and reference implementations are legitimate foundations. No research publication or commercial product is required.
- **Ambitious but achievable:** start with bounded functionality. A prototype that is honest about its limitations is more valuable than a fake claim of full compatibility.
- **Open participation:** no application, fees or certificates. Collaborate across institutions. Learn in English or Bangla.

## Challenge catalog

The 40 challenges are intentionally demanding. Advanced and Expert refer to eventual complexity, not entry qualifications. Start small, then progress. Each folder contains a challenge brief, suggested architecture, four milestones with acceptance checks, learning resources, a design template, learning log, validation plan and starter directories. These are **roadmaps, not completed implementations**.

| # | Challenge | CS discipline | Eventual difficulty |
|---|---|---|---|
| 01 | [Parametric 3D CAD Engine](challenges/01-parametric-cad/) | Computational geometry | Advanced |
| 02 | [PCB Autorouter](challenges/02-pcb-autorouter/) | Algorithms and EDA | Advanced |
| 03 | [RISC-V Computer Emulator](challenges/03-riscv-emulator/) | Computer architecture | Advanced |
| 04 | [Distributed Relational Database](challenges/04-distributed-database/) | Database systems | Expert |
| 05 | [Independent Web Browser Engine](challenges/05-browser-engine/) | Web systems and graphics | Expert |
| 06 | [C Compiler from Scratch](challenges/06-c-compiler/) | Compiler engineering | Advanced |
| 07 | [Industrial PLC Programming Platform](challenges/07-plc-platform/) | Real-time systems | Advanced |
| 08 | [Spreadsheet Calculation Engine](challenges/08-spreadsheet-engine/) | Data structures and software architecture | Advanced |
| 09 | [Finite Element Simulation Engine](challenges/09-finite-element-engine/) | Scientific computing | Advanced |
| 10 | [Small Unix-like Operating System](challenges/10-unix-kernel/) | Operating systems | Expert |
| 11 | [Windows Application Compatibility Layer](challenges/11-windows-compatibility/) | Operating systems and ABI | Expert |
| 12 | [Video Processing and Editing Engine](challenges/12-video-processing/) | Multimedia systems | Advanced |
| 13 | [FPGA Synthesis and Place-and-Route](challenges/13-fpga-toolchain/) | Digital design and EDA | Expert |
| 14 | [Distributed Filesystem](challenges/14-distributed-filesystem/) | Distributed systems | Expert |
| 15 | [Cross-platform Embedded Firmware Platform](challenges/15-embedded-firmware-platform/) | Embedded systems | Advanced |
| 16 | [GPU Computing Runtime](challenges/16-gpu-compute-runtime/) | Parallel computing | Expert |
| 17 | [Minimal Hypervisor](challenges/17-hypervisor/) | Virtualization | Expert |
| 18 | [Software-defined Networking Platform](challenges/18-sdn-platform/) | Networking | Advanced |
| 19 | [File Recovery Engine](challenges/19-file-recovery/) | Storage and filesystems | Advanced |
| 20 | [Binary Decompiler](challenges/20-binary-decompiler/) | Program analysis | Expert |
| 21 | [SPICE-like Circuit Simulator](challenges/21-circuit-simulator/) | Numerical computing and EDA | Advanced |
| 22 | [Computational Fluid Dynamics Engine](challenges/22-cfd-engine/) | Scientific computing | Expert |
| 23 | [Distributed Build System](challenges/23-distributed-build/) | Build engineering and distributed systems | Advanced |
| 24 | [Real-time 3D Game Engine](challenges/24-game-engine/) | Computer graphics | Advanced |
| 25 | [Geographic Information System](challenges/25-gis-platform/) | Spatial computing | Advanced |
| 26 | [Robotics Simulation Engine](challenges/26-robotics-simulator/) | Robotics and physics | Advanced |
| 27 | [Full-text Search Engine](challenges/27-search-engine/) | Information retrieval | Advanced |
| 28 | [Programming Language Interoperability Engine](challenges/28-language-translator/) | Programming languages | Advanced |
| 29 | [Real-time Audio Production Engine](challenges/29-audio-engine/) | Audio and DSP | Advanced |
| 30 | [Distributed GPU Orchestration](challenges/30-distributed-gpu/) | Distributed computing | Expert |
| 31 | [Semiconductor Physical Design Toolchain](challenges/31-silicon-physical-design/) | Digital design and EDA | Expert |
| 32 | [Industrial Protocol Gateway](challenges/32-industrial-gateway/) | Networking and embedded systems | Advanced |
| 33 | [MATLAB-like Numerical Computing Environment](challenges/33-numerical-language/) | Programming languages and numerical computing | Advanced |
| 34 | [Simulink-like Block Simulation](challenges/34-block-simulation/) | Control systems and software engineering | Advanced |
| 35 | [CNC Toolpath Generation Engine](challenges/35-cnc-toolpath/) | Computational geometry and CAM | Advanced |
| 36 | [Industrial Digital Twin Platform](challenges/36-digital-twin/) | Distributed systems and simulation | Advanced |
| 37 | [Document Rendering Engine](challenges/37-document-renderer/) | Graphics and software architecture | Expert |
| 38 | [Android Compatibility Layer](challenges/38-android-compatibility/) | Operating systems | Expert |
| 39 | [Private Cloud Provisioning Platform](challenges/39-private-cloud/) | Infrastructure engineering | Expert |
| 40 | [Symbolic Mathematics Engine](challenges/40-symbolic-math/) | Algorithms and mathematics | Advanced |

## Learning and community

- [How to contribute](CONTRIBUTING.md)
- [Learning method](LEARNING_GUIDE.md)
- [Using AI responsibly](AI_GUIDELINES.md)
- [Mentoring and office hours](MENTORING.md)
- [Code of conduct](CODE_OF_CONDUCT.md)
- [Shared resources](resources/README.md)
- [Showcase](showcase/README.md)
- [Maintainer launch checklist](MAINTAINER_GUIDE.md)

## Why we do this

We build compilers to understand compilers. We build databases to understand databases. We build operating systems to understand operating systems. We learn together, build together, fail together and share what we learn openly.

**You do not need to be an expert to begin. You begin to become an expert.**

## License

Original repository materials are provided under the [MIT License](LICENSE). Third-party materials and linked projects retain their own licenses. A public repository alone does not grant permission to reuse third-party content.
