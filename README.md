# Vivaan Patni

[![Repository checks](https://github.com/vxxqv/vxxqv/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vxxqv/vxxqv/actions/workflows/ci.yml)

[Verification and examples](docs/verification.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

[Research portfolio](https://vxxqv.github.io/)

**Independent researcher in computational and mathematical biology**

Dubai, UAE

I work across computational biology, mathematical biology and pure mathematics. I use models, public biological data and reproducible software to study sequences, regulation, proteins, cell states and disease. I care about the boundary between what a calculation establishes and what still needs biological validation.

## Research

- **RNA and gene regulation:** synonymous sequence spaces, RNA structure, perturbation experiments and transcriptional response.
- **Cancer and cell states:** single-cell and spatial transcriptomics, glioblastoma tissue geometry, and synthetic ctDNA decision-model simulations.
- **Protein science:** bacteriocin sequence and activity analyses, protein architecture, oligomeric-state evolution and structural bioinformatics.
- **Neuroscience and systems biology:** stochastic neurogenesis, glutamate uptake, synaptic signalling, reaction-network simulations and bioelectric tissue models.
- **Mathematics:** graph and spectral methods, persistent topology and Hodge theory, molecular geometry, algebraic methods, numerical analysis and polynomial-root geometry.
- **Research practice:** exact enumeration where feasible, independent implementation checks, held-out evaluation, sensitivity analysis, data provenance and reproducible releases.

## Main project · OpenOmicsBench

**[OpenOmicsBench](https://github.com/vxxqv/openomicsbench)** is an offline collection of omics benchmarks and tools for testing bioinformatics workflows. It includes RNA-seq input packs, deterministic sequence fixtures, single-cell and genomic interval data, and reports that make checks traceable.

[![OpenOmicsBench GitHub release](https://img.shields.io/github/v/release/vxxqv/openomicsbench?style=flat-square&logo=github)](https://github.com/vxxqv/openomicsbench/releases)
[![OpenOmicsBench on PyPI](https://img.shields.io/pypi/v/openomicsbench?style=flat-square&logo=pypi)](https://pypi.org/project/openomicsbench/)
[![OpenOmicsBench on Bioconda](https://img.shields.io/conda/vn/bioconda/openomicsbench?style=flat-square&label=bioconda)](https://anaconda.org/bioconda/openomicsbench)
[![OpenOmicsBench downloads on Bioconda](https://img.shields.io/conda/dn/bioconda/openomicsbench?style=flat-square&label=downloads)](https://anaconda.org/bioconda/openomicsbench)
[![OpenOmicsBench Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.22551734-1682D4?style=flat-square&logo=zenodo)](https://doi.org/10.5281/zenodo.22551734)
[![Explore the OpenOmicsBench website](https://img.shields.io/badge/explore-benchmark%20collection-254B5A?style=flat-square)](https://vxxqv.github.io/openomicsbench/)

[Compare two score reports](https://vxxqv.github.io/openomicsbench/demo.html) · [Try the abundance demo](https://vxxqv.github.io/openomicsbench/abundance.html) · [Try a worked RNA-seq example](https://github.com/vxxqv/openomicsbench#try-one-rna-seq-study) · [Read the documentation](https://github.com/vxxqv/openomicsbench/tree/main/docs)

## Reproducibility tools

The [single-cell handoff tutorial](https://vxxqv.github.io/guides/single-cell-handoff/) shows how to check the same AnnData-to-R export for metadata changes and exact count changes. Run the synthetic example or inspect the saved receipts.

- [Omics Design Audit](https://vxxqv.github.io/omics-design-audit/) checks which contrasts a model matrix can estimate before fitting.
- [CellMeta Receipt](https://vxxqv.github.io/cellmeta-receipt/) checks whether an export preserved observation IDs, typed values, missingness, and category levels.
- [Counts Matrix Receipt](https://vxxqv.github.io/counts-matrix-receipt/) compares exact sparse counts by feature and observation ID across transposed and reordered exports.

[Browse the research toolkit by task](https://vxxqv.github.io/#workflow-index)

## Software and games

- [Rational Route](https://vxxqv.github.io/rational-route/) is a daily puzzle about reaching an exact fraction. Play today's board or try unlimited practice. [Source](https://github.com/vxxqv/rational-route)
- **Sturm Proof** counts distinct real roots of a polynomial on a rational interval and records the exact sign checks behind the result. [Download the Java CLI](https://github.com/vxxqv/sturm-proof/releases/latest)
- [Table Contract Check](https://github.com/vxxqv/table-contract-check) checks whether a rerun changed a CSV result table. It compares rows by key and applies documented numeric tolerances in CI.

## Research methods

**Biological data and modelling**

![Gene sequence analysis](https://img.shields.io/badge/gene%20sequences-FASTA%20%26%20FASTQ-285943?style=flat-square)
![RNA sequencing](https://img.shields.io/badge/transcriptomics-RNA--seq-285943?style=flat-square)
![Single-cell analysis](https://img.shields.io/badge/transcriptomics-single--cell-285943?style=flat-square)
![Spatial transcriptomics](https://img.shields.io/badge/transcriptomics-spatial-285943?style=flat-square)
![Gene perturbation](https://img.shields.io/badge/gene%20regulation-CRISPRi-285943?style=flat-square)
![Differential expression](https://img.shields.io/badge/analysis-differential%20expression-285943?style=flat-square)
![Protein sequence analysis](https://img.shields.io/badge/proteins-sequence%20analysis-285943?style=flat-square)
![Structural bioinformatics](https://img.shields.io/badge/proteins-structural%20bioinformatics-285943?style=flat-square)
![Phylogenetic modelling](https://img.shields.io/badge/evolution-phylogenetic%20modelling-285943?style=flat-square)
![Systems biology](https://img.shields.io/badge/systems%20biology-pathway%20models-285943?style=flat-square)
![ctDNA simulation](https://img.shields.io/badge/ctDNA-simulation-285943?style=flat-square)
![Gene co-expression networks](https://img.shields.io/badge/genes-co--expression%20networks-285943?style=flat-square)
![Synaptic signalling](https://img.shields.io/badge/neuroscience-synaptic%20signalling-285943?style=flat-square)
![Bioelectric models](https://img.shields.io/badge/tissue-bioelectric%20models-285943?style=flat-square)

**Mathematics, statistics and validation**

![Stochastic modelling](https://img.shields.io/badge/mathematics-stochastic%20models-465A87?style=flat-square)
![Gillespie simulation](https://img.shields.io/badge/simulation-Gillespie%20SSA-465A87?style=flat-square)
![Dynamical systems](https://img.shields.io/badge/mathematics-dynamical%20systems-465A87?style=flat-square)
![Graph and spectral methods](https://img.shields.io/badge/mathematics-graph%20%26%20spectral%20methods-465A87?style=flat-square)
![Molecular geometry](https://img.shields.io/badge/mathematics-molecular%20geometry-465A87?style=flat-square)
![Persistent homology](https://img.shields.io/badge/topology-persistent%20homology-465A87?style=flat-square)
![Hodge theory](https://img.shields.io/badge/topology-Hodge%20Laplacians-465A87?style=flat-square)
![Exact enumeration](https://img.shields.io/badge/computation-exact%20enumeration-465A87?style=flat-square)
![Computer algebra](https://img.shields.io/badge/mathematics-computer%20algebra-465A87?style=flat-square)
![Held-out validation](https://img.shields.io/badge/validation-held--out%20testing-465A87?style=flat-square)
![Sensitivity analysis](https://img.shields.io/badge/validation-sensitivity%20analysis-465A87?style=flat-square)
![Reproducible research](https://img.shields.io/badge/research-reproducible%20workflows-465A87?style=flat-square)

## Languages and research tools

**Most of my research code:**

![Python](https://img.shields.io/badge/Python-research%20software-3776AB?style=flat-square&logo=python&logoColor=white)
![R](https://img.shields.io/badge/R-data%20analysis-276DC3?style=flat-square&logo=r&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-computing-00599C?style=flat-square&logo=cplusplus&logoColor=white)

**Also comfortable in:**

![Bash](https://img.shields.io/badge/Bash-shell%20scripting-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-programming-000000?style=flat-square&logo=rust&logoColor=white)
![Julia](https://img.shields.io/badge/Julia-scientific%20computing-9558B2?style=flat-square&logo=julia&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-data%20queries-336791?style=flat-square)
![JavaScript](https://img.shields.io/badge/JavaScript-used%20in%20projects-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![HTML](https://img.shields.io/badge/HTML-used%20in%20projects-E34F26?style=flat-square&logo=html5&logoColor=white)
![MATLAB](https://img.shields.io/badge/MATLAB-used%20in%20projects-0076A8?style=flat-square)
![PowerShell](https://img.shields.io/badge/PowerShell-used%20in%20projects-5391FE?style=flat-square&logo=powershell&logoColor=white)
![Perl](https://img.shields.io/badge/Perl-used%20in%20projects-39457E?style=flat-square&logo=perl&logoColor=white)
![Common Workflow Language](https://img.shields.io/badge/CWL-used%20in%20projects-6B5B95?style=flat-square)
![TeX](https://img.shields.io/badge/TeX-research%20writing-008080?style=flat-square&logo=latex&logoColor=white)

**Workflows and model formats**

![Snakemake](https://img.shields.io/badge/Snakemake-workflows-0B5D4B?style=flat-square)
![SBML](https://img.shields.io/badge/SBML-systems%20biology%20models-0B5D4B?style=flat-square)
![JAX](https://img.shields.io/badge/JAX-numerical%20computing-0B5D4B?style=flat-square)

**Computer algebra, topology and formal methods**

![Macaulay2](https://img.shields.io/badge/Macaulay2-computer%20algebra-6D4B8E?style=flat-square)
![OSCAR](https://img.shields.io/badge/OSCAR-Julia%20computer%20algebra-6D4B8E?style=flat-square)
![GUDHI](https://img.shields.io/badge/GUDHI-topological%20data%20analysis-6D4B8E?style=flat-square)
![Ripser](https://img.shields.io/badge/Ripser-persistent%20homology-6D4B8E?style=flat-square)
![Dionysus](https://img.shields.io/badge/Dionysus-persistent%20homology-6D4B8E?style=flat-square)
![Lean 4](https://img.shields.io/badge/Lean%204-formal%20proofs-6D4B8E?style=flat-square)

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contribution-bridge-dark.svg">
  <img src="assets/contribution-bridge-light.svg" alt="Three-dimensional contribution bridge with one colored brick stack per day since June 14, 2026.">
</picture>

The bridge starts on the day I joined GitHub and shows a daily snapshot of the counts visible to signed-out visitors. The latest day is marked on the graphic, and its count may change before the next refresh. [Open GitHub’s rolling 12-month contribution calendar](https://github.com/users/vxxqv/contributions).

GitShine’s night sky shows the last 12 months using its own refresh schedule.

[![vxxqv's last 12 months of GitHub contributions as a night sky](https://gitshine.com/card/vxxqv?layout=sky)](https://gitshine.com/stats/vxxqv)

## Get in touch

For research or software questions, [email me](mailto:contact.vpatni@gmail.com) or [open an issue](https://github.com/vxxqv/openomicsbench/issues) on the relevant project.

## License

The [MIT License](LICENSE) covers the contribution graph generator and its workflow documentation. Profile text, images, and third-party badges retain their separate terms.
