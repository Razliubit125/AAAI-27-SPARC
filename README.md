<div align="center">

# SPARC

### Semantic Posterior Inference with Adaptive Reliability Calibration
### for Incomplete and Partially Aligned Multi-View Clustering

**AAAI 2027 · Main Technical Track**

![AAAI](https://img.shields.io/badge/AAAI-2027-243B55?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-Project-547A82?style=for-the-badge)
![MIT](https://img.shields.io/badge/License-MIT-708871?style=for-the-badge)

Liang Zhao, Jinwei Li, Shubin Ma, Wenhao Zhou, Chuanye He, Xiaoyi Wang, Yu Shao, Huixuan Ling, Xinyu Wang, Liang Zou, and Liqun Lu

[Overview](#overview) · [Project structure](#project-structure) · [Getting started](#getting-started) · [Citation](#citation) · [Contact](#contact)

</div>

## Overview

Welcome to the project repository for **SPARC**, a semantic posterior inference framework for incomplete and partially aligned multi-view clustering.

SPARC brings together three complementary components:

| Component | Role |
| :--- | :--- |
| **Anchor-guided alignment** | Establish comparable semantic coordinates across views. |
| **Global–local candidate support** | Combine cluster compatibility with neighborhood context. |
| **Adaptive reliability calibration** | Guide representation learning and prototype refinement. |

<p align="center">
  <img src="pic/Framework.jpg" width="95%" alt="Overview of SPARC">
</p>

## Project structure

```text
SPARC/
├── run.py                 # Command-line entry point
├── train.py               # Training interfaces
├── models.py              # Model interfaces
├── data_loader.py         # Data interfaces
├── visualization.py       # Visualization interfaces
├── utils.py               # Shared utilities
├── configs/
│   └── default.yaml        # Default configuration
├── datasets/
├── pic/
├── requirements.txt
├── CITATION.cff
└── LICENSE
```

## Getting started

To explore the available command-line options:

```bash
python run.py --help
```

The default configuration is provided in [`configs/default.yaml`](configs/default.yaml). Please see [Contact](#contact) for information about the complete code release.

## Citation

If you find this work helpful for your research, we would appreciate your citing the SPARC paper. Citation metadata is available in [`CITATION.cff`](CITATION.cff).

Thank you for your interest in our work and for supporting the research community.

## Contact

**The complete code will be made available when the paper is publicly released.**

Thank you for your interest in SPARC. If you have any questions, further requests, or would like to discuss the work, please feel free to contact **Yu Shao** at [python@mail.dlut.edu.cn](mailto:python@mail.dlut.edu.cn).

We appreciate your patience and interest, and welcome opportunities for research discussions and collaboration.

## License

This project is distributed under the [MIT License](LICENSE). Dataset and third-party material licenses apply separately.
