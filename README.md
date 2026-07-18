<div align="center">

<p>
  <img src="docs/assets/usm_logo.png" alt="University of Southern Mississippi" height="72"/>
  &nbsp;&nbsp;
  <img src="docs/assets/olemiss_full_logo.svg" alt="University of Mississippi" height="72"/>
  &nbsp;&nbsp;
  <img src="docs/assets/olemiss_athletic_logo.png" alt="Ole Miss" height="64"/>
  &nbsp;&nbsp;
  <img src="docs/assets/epic_logo.png" alt="EPIC — Exploring Particle Physics Integrated with Computing" height="72"/>
  &nbsp;&nbsp;
  <img src="docs/assets/belle2_logo.png" alt="Belle II" height="56"/>
  &nbsp;&nbsp;
  <img src="docs/assets/kek_logo.png" alt="KEK" height="48"/>
  &nbsp;&nbsp;
  <img src="docs/assets/superkekb_logo.png" alt="SuperKEKB" height="48"/>
</p>

# Reconstructing the $\Xi_c^+$ Charmed Baryon in Three Decay Channels at Belle II

**EPIC 2026** (*Exploring Particle Physics Integrated with Computing*) · Monte Carlo analysis pipeline · Boosted Decision Trees

<p>
  <a href="https://doi.org/10.5281/zenodo.21422334"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.21422334.svg" alt="DOI 10.5281/zenodo.21422334"/></a>
  &nbsp;
  <a href="https://zenodo.org/records/21422334"><img src="https://img.shields.io/badge/Zenodo-MC%20ntuples-168ACD?style=flat-square&logo=doi&logoColor=white" alt="Zenodo dataset"/></a>
  &nbsp;
  <a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey?style=flat-square" alt="CC BY 4.0"/></a>
</p>

<p>
  <a href="https://belle2.org"><img src="https://img.shields.io/badge/Experiment-Belle%20II-1a3a6b?style=for-the-badge" alt="Belle II"/></a>
  <a href="https://www-superkekb.kek.jp/"><img src="https://img.shields.io/badge/Collider-SuperKEKB-c8102e?style=for-the-badge" alt="SuperKEKB"/></a>
  <img src="https://img.shields.io/badge/Workshop-EPIC%202026-D4AF37?style=for-the-badge" alt="EPIC 2026"/>
  <img src="https://img.shields.io/badge/√s-10.58%20GeV-2E629E?style=for-the-badge" alt="CM energy"/>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/basf2-release--08--03--01-0B3D91?style=flat-square" alt="basf2"/>
  <img src="https://img.shields.io/badge/XGBoost-BDT-FF6600?style=flat-square" alt="XGBoost"/>
  <img src="https://img.shields.io/badge/scikit--learn-train%2Ftest-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/ROOT%20%2F%20mDST-io-3461A2?style=flat-square" alt="ROOT"/>
  <img src="https://img.shields.io/badge/Geant4-detector%20sim-3D7A44?style=flat-square" alt="Geant4"/>
  <img src="https://img.shields.io/badge/HTCondor-batch-1B4F72?style=flat-square" alt="HTCondor"/>
  <img src="https://img.shields.io/badge/LaTeX-beamerposter-008080?style=flat-square&logo=latex&logoColor=white" alt="LaTeX"/>
  <img src="https://img.shields.io/badge/Data-3.3%20GB%20ROOT-8B0000?style=flat-square" alt="Data size"/>
</p>

<p>
  <img src="docs/assets/python_logo.svg" alt="Python" height="36"/>
  &nbsp;
  <img src="docs/assets/jupyter_logo.svg" alt="Jupyter" height="36"/>
  &nbsp;
  <img src="docs/assets/numpy_logo.svg" alt="NumPy" height="36"/>
  &nbsp;
  <img src="docs/assets/matplotlib_logo.svg" alt="Matplotlib" height="36"/>
  &nbsp;
  <img src="docs/assets/scikitlearn_logo.svg" alt="scikit-learn" height="36"/>
  &nbsp;
  <img src="docs/assets/xgboost_logo.png" alt="XGBoost" height="36"/>
  &nbsp;
  <img src="docs/assets/root_cern_logo.png" alt="ROOT" height="36"/>
  &nbsp;
  <img src="docs/assets/geant4_logo.png" alt="Geant4" height="36"/>
  &nbsp;
  <img src="docs/assets/htcondor_logo.png" alt="HTCondor" height="36"/>
  &nbsp;
  <img src="docs/assets/latex_logo.svg" alt="LaTeX" height="28"/>
</p>

</div>

---

## In plain words

**What we are doing.**  
We reconstruct a rare charmed particle — the $\Xi_c^+$ baryon — in **three different ways it can decay**, using simulated Belle II collision data. For each decay channel we generate events, run them through a full detector simulation, rebuild $\Xi_c^+$ candidates, and then try two strategies to separate real signal from junk background: traditional one-variable cuts, and a machine-learning classifier (a boosted decision tree).

**Our goal.**  
Build and validate a complete, end-to-end analysis pipeline that works the same way for all three channels, show that the BDT beats cut-based selection, and prepare the method so it can later be applied to **real Belle II data** to measure how often these rare decays actually happen.

**A layman’s analogy.**  
Imagine sorting a mountain of photos into “real fireworks” versus “camera flash glare.”  
A traditional cut is like checking one rule at a time (*Is it bright enough? Is it the right colour?*).  
A **boosted decision tree (BDT)** is like a trained reviewer who looks at **all** clues together and scores each photo.  
Here the “fireworks” are rare $\Xi_c^+$ baryons; the “glare” is combinatorial background. We do this for **three different decay recipes**, then compare the single-rule method to the BDT.

---

## Contributors

| Role | Name | Affiliation |
|------|------|-------------|
| Author | **Aayush Marasini**¹ | University of Southern Mississippi |
| Author | **Rajeev Shrestha**¹ | University of Southern Mississippi |
| Author | **Sanskar Lamsal**¹ | University of Southern Mississippi |
| Author | **Sushil Bhattarai**¹ | University of Southern Mississippi |
| Advisor | **Dr. Jake Bennett**² | University of Mississippi |

¹ University of Southern Mississippi · ² University of Mississippi  

Authors match the EPIC 2026 workshop poster (`poster/latex/main.tex`) and the Zenodo dataset record.

---

## Cite this work

**Dataset DOI:** [10.5281/zenodo.21422334](https://doi.org/10.5281/zenodo.21422334)  
**Record:** [https://zenodo.org/records/21422334](https://zenodo.org/records/21422334)  
**License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

```bibtex
@dataset{marasini_2026_xic_mc,
  author       = {Marasini, Aayush and Shrestha, Rajeev and Lamsal, Sanskar and Bhattarai, Sushil},
  title        = {{Simulated Monte Carlo Ntuples for Ξc+ → pπ−π+, pK−K+, and Σ+π−K+ at Belle II}},
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1},
  doi          = {10.5281/zenodo.21422334},
  url          = {https://doi.org/10.5281/zenodo.21422334}
}
```

---

## Table of contents

1. [Monte Carlo dataset (Zenodo)](#1-monte-carlo-dataset-zenodo)
2. [Physics motivation](#2-physics-motivation)
3. [The three decay channels](#3-the-three-decay-channels)
4. [Analysis pipeline](#4-analysis-pipeline)
5. [Computing stack](#5-computing-stack)
6. [Repository layout](#6-repository-layout)
7. [Reconstruction details](#7-reconstruction-details)
8. [Selection: cut-based vs BDT](#8-selection-cut-based-vs-bdt)
9. [Classifier features & performance](#9-classifier-features--performance)
10. [Quantitative results](#10-quantitative-results)
11. [Poster & figures](#11-poster--figures)
12. [How to reproduce](#12-how-to-reproduce)
13. [Limitations & future work](#13-limitations--future-work)
14. [Acknowledgments & references](#14-acknowledgments--references)

---

## 1. Monte Carlo dataset (Zenodo)

<p>
  <a href="https://doi.org/10.5281/zenodo.21422334"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.21422334.svg" alt="DOI"/></a>
</p>

**Title:** Simulated Monte Carlo Ntuples for $\Xi_c^+ \to p\pi^-\pi^+$, $pK^-K^+$, and $\Sigma^+\pi^-K^+$ at Belle II  

**Record:** [zenodo.org/records/21422334](https://zenodo.org/records/21422334) · **DOI:** [10.5281/zenodo.21422334](https://doi.org/10.5281/zenodo.21422334) · **Version:** v1 (published 18 July 2026) · **Size:** 3.3 GB · **License:** CC BY 4.0

### Creators
Marasini, Aayush · Shrestha, Rajeev · Lamsal, Sanskar · Bhattarai, Sushil

### Description
Simulated Monte Carlo event samples for three doubly Cabibbo-suppressed decay channels of the charmed baryon $\Xi_c^+$, generated for the **EPIC 2026** physics workshop. Events were produced with **KKMC + PYTHIA** ($e^+e^- \to c\bar{c}$ continuum at $\sqrt{s} = 10.58\,\mathrm{GeV}$) and **EvtGen** (forced $\Xi_c^+$ decay, flat phase space), then passed through full **Geant4** detector simulation and reconstruction in the Belle II Analysis Software Framework (**basf2**) `release-08-03-01`.

Each ROOT file contains a flat ntuple (`xic` tree) with kinematic, particle-identification, and MC-truth variables for reconstructed $\Xi_c^+$ candidates in the mass window

$$
2.3 < M < 2.65~\mathrm{GeV}/c^2
\quad\text{with}\quad
p^*(\Xi_c^+) > 2.0~\mathrm{GeV}/c.
$$

> **IMPORTANT:** In all three samples, the $\Xi_c^+$ decay is forced with branching fraction **1.0** in the EvtGen decay file. Purity figures derived from these samples are therefore **relative to this artificially enriched sample**, not physical branching fractions. Signal efficiencies (signal-only quantities) remain physically meaningful.

### Files

| File | Channel | Size | MD5 |
|------|---------|------|-----|
| [`xic2ppipi.root`](https://zenodo.org/records/21422334/files/xic2ppipi.root?download=1) | $\Xi_c^+ \to p\,\pi^-\pi^+$ | 253.0 MB | `705810e549de7712e394e634e1258c12` |
| [`xic2xipipi_pkk_.root`](https://zenodo.org/records/21422334/files/xic2xipipi%5Fpkk%5F.root?download=1) | $\Xi_c^+ \to p\,K^-K^+$ | 320.1 MB | `d12928e5e43d305e40e6e4629df58a98` |
| [`xic2sigmapik.root`](https://zenodo.org/records/21422334/files/xic2sigmapik.root?download=1) | $\Xi_c^+ \to \Sigma^+\pi^-K^+$ ($\Sigma^+\!\to p\,\pi^0$, $\pi^0\!\to\gamma\gamma$) | 2.7 GB | `2f7fc27888c45b25b75a62302e236522` |

> **Filename note:** `xic2xipipi_pkk_.root` keeps the name from the tutorial template this analysis was adapted from; despite the `xipipi` token in the name, the file contains the **$pKK$** sample (not $p\pi\pi$). The $p\pi\pi$ sample is `xic2ppipi.root`.

Companion analysis code (generation/reconstruction steering files, cut-based and BDT selection notebooks, and the workshop poster) lives in this repository:  
[https://github.com/Aayush-Marasini/belle2-xic-analysis](https://github.com/Aayush-Marasini/belle2-xic-analysis)

### Quick download

```bash
# Example: fetch the three ntuples (requires curl / wget)
BASE=https://zenodo.org/records/21422334/files
curl -L -O "$BASE/xic2ppipi.root?download=1"
curl -L -O "$BASE/xic2xipipi_pkk_.root?download=1"
curl -L -O "$BASE/xic2sigmapik.root?download=1"
```

---

## 2. Physics motivation

The **$\Xi_c^+$** is a charmed baryon with quark content **$c\,s\,u$** (charm + strange + up).  
When the charm quark decays weakly, the most probable final states retain a strange hadron. Modes **without** that preference — notably $p\,K^-K^+$ — are **Cabibbo-suppressed**: they are rare, and that rarity makes them sharp probes of charmed-baryon decay dynamics.

| Concept | Meaning in this analysis |
|---------|--------------------------|
| Cabibbo-favoured | Preferential transitions involving strange hadrons in the final state |
| Cabibbo-suppressed | Transitions that are CKM-suppressed; e.g. pieces of $p\,K^-K^+$ |
| Resonant substructure | $\Xi_c^+ \to p\,\phi$ with $\phi\to K^+K^-$ (observed by LHCb in 2019) |
| $e^+e^-$ environment | Belle II / SuperKEKB: clean initial state, excellent PID, continuum $c\bar{c}$ |

**Why Belle II?**  
The resonant contribution $\Xi_c^+ \to p\,\phi$ ($\phi\to K^+K^-$) was first seen by LHCb, but has **never been observed at an $e^+e^-$ collider**. Belle II’s low-background collisions and strong particle identification (PID) are well suited to closing that gap — first on Monte Carlo (this work), then on recorded data.

**Collider kinematics used here**

- Centre-of-mass energy: $\sqrt{s} = 10.58\,\mathrm{GeV}$ (Υ(4S) region continuum)
- Continuum $c\bar{c}$ cross section: $\sigma(c\bar{c}) \approx 1.33\,\mathrm{nb}$
- Generators: **KKMC** + **PYTHIA** for $e^+e^- \to c\bar{c}$; **EvtGen** to force $\Xi_c^+$ into the chosen mode

---

## 3. The three decay channels

We reconstruct $\Xi_c^+$ in **three independent final states**, each with different experimental challenges:

| # | Channel | Folder | Complexity | Notes |
|---|---------|--------|------------|-------|
| 1 | $\Xi_c^+ \rightarrow p\,\pi^-\pi^+$ | `ppipi/` | Lowest | Three charged tracks from the $\Xi_c^+$ vertex |
| 2 | $\Xi_c^+ \rightarrow p\,K^-K^+$ | `pkk/` | Medium | Doubly Cabibbo-suppressed; kaon/pion/proton PID is decisive |
| 3 | $\Xi_c^+ \rightarrow \Sigma^+\pi^-K^+$ | `EpiK/` | Highest | $\Sigma^+\!\rightarrow p\,\pi^0$, $\pi^0\!\rightarrow\gamma\gamma$ — photons + long-lived intermediate |

**Channel 3 cascade**

$$
\Xi_c^+ \;\rightarrow\; \Sigma^+\,\pi^-\,K^+,\qquad
\Sigma^+ \;\rightarrow\; p\,\pi^0,\qquad
\pi^0 \;\rightarrow\; \gamma\gamma
$$

Working points chosen by maximising the figure of merit $S/\sqrt{S+B}$ on the BDT score:

| Channel | Prefix | Optimal BDT cut |
|---------|--------|-----------------|
| $p\,\pi^-\pi^+$ | `pipik` | **0.26** |
| $p\,K^-K^+$ | `pkk` | **0.31** |
| $\Sigma^+\pi^-K^+$ | `epic` | **0.24** |

---

## 4. Analysis pipeline

Every channel follows the **same six-stage pipeline** (poster Method block):

```text
1 GENERATE  →  2 SIMULATE  →  3 RECONSTRUCT  →  4 CUT-BASED
                                              ↘
                                         5 CLASSIFY (BDT)  →  6 OPTIMISE & EVALUATE
```

### Stage 1 — Generate
KKMC and PYTHIA collide $e^+e^-$ at $\sqrt{s}=10.58\,\mathrm{GeV}$, producing $c\bar{c}$ pairs. EvtGen forces every $\Xi_c^+$ into the target decay (user `.dec` file). Jobs are submitted in bulk via **HTCondor**.

### Stage 2 — Simulate
**Geant4** propagates particles through the full Belle II detector geometry and Level-1 trigger response inside **basf2** (`release-08-03-01`), writing realistic hits.

### Stage 3 — Reconstruct
Tracks ($p$, $\pi$, $K$) and photon clusters are combined into $\Xi_c^+$ candidates. Baseline kinematic requirements:

$$
2.3 < M(\Xi_c^+) < 2.65~\mathrm{GeV}/c^2,\qquad
p^*(\Xi_c^+) > 2.0~\mathrm{GeV}/c
$$

The $p^*$ cut rejects charm from $B$ decays. **MC truth matching** labels each candidate signal or background.

### Stage 4 — Cut-based selection (baseline)
Scan one variable at a time (proton ID, kaon ID, $\Sigma^+$ mass, momenta, …) and keep the threshold that maximises

$$
\mathrm{FoM} = \frac{S}{\sqrt{S+B}}.
$$

### Stage 5 — Classify (BDT)
**XGBoost** weighs **all** PID and kinematic features jointly.  
**Mass** and **MC-truth** variables are deliberately excluded so the classifier cannot sculpt the distribution we intend to measure. Train/test split: **80% / 20%**.

### Stage 6 — Optimise & evaluate
Scan the BDT output for max $S/\sqrt{S+B}$ to fix the working point. Report purity, efficiency, and **AUC** on the held-out test set.

---

## 5. Computing stack

| Layer | Tools | Role |
|-------|-------|------|
| Event generation | KKMC, PYTHIA, EvtGen | $e^+e^-\to c\bar{c}$; forced $\Xi_c^+$ decays |
| Detector simulation | Geant4 via basf2 | Hits, material, L1 trigger |
| Framework | **basf2** `release-08-03-01` | Particle lists, reconstruction, mDST I/O |
| Batch | HTCondor (`.sub` / `.sh`) | High-throughput MC production |
| Analysis | Python, Jupyter, ROOT/uproot-style ntuple access | Feature tables, plotting |
| ML | XGBoost + scikit-learn | BDT training, ROC/AUC, train/test split |
| Visualisation | Matplotlib | Mass spectra, FoM scans, ROC, importances |
| Poster | LaTeX `beamer` + `beamerposter` | 120 × 90 cm landscape poster |

<p align="center">
  <img src="docs/assets/python_logo.svg" height="28" alt="Python"/>
  ·
  <img src="docs/assets/jupyter_logo.svg" height="28" alt="Jupyter"/>
  ·
  <img src="docs/assets/xgboost_logo.png" height="28" alt="XGBoost"/>
  ·
  <img src="docs/assets/root_cern_logo.png" height="28" alt="ROOT"/>
  ·
  <img src="docs/assets/geant4_logo.png" height="28" alt="Geant4"/>
  ·
  <img src="docs/assets/htcondor_logo.png" height="28" alt="HTCondor"/>
  ·
  <img src="docs/assets/latex_logo.svg" height="22" alt="LaTeX"/>
</p>

---

## 6. Repository layout

```text
belle2-xic-analysis/
├── README.md                          ← you are here
├── docs/assets/                       ← logos for documentation
├── checkMCParticle.py                 ← MC particle sanity helper
├── EPIC_2026Workshop_FBDT.ipynb       ← shared / reference BDT notebook
│
├── ppipi/                             ← Channel 1: Ξc+ → p π− π+
│   ├── pic_gen.py / xic_rec.py        ← generate & reconstruct (basf2)
│   ├── xic.dec, ppipi.sh, ppipi.sub   ← EvtGen decay + HTCondor
│   └── EPIC_2026Workshop_FBDT.ipynb   ← BDT + FoM for this channel
│
├── pkk/                               ← Channel 2: Ξc+ → p K− K+
│
├── EpiK/                              ← Channel 3: Ξc+ → Σ+ π− K+
│   ├── pic_gen.py / xic_rec.py
│   ├── EouK.dec, EpiK.sh, epik.sub
│   └── EPIC_2026Workshop_FBDT.ipynb
│
└── poster/
    ├── analysis/                      ← channel_*.pkl + combine_figure.py
    ├── figures/
    │   ├── mass_spectra/              ← before/after BDT mass plots
    │   ├── fom/                       ← FoM scan figures
    │   └── summary/                   ← ROC overlay + feature importance
    └── latex/                         ← EPIC poster (main.tex + assets)
```

---

## 7. Reconstruction details

### Common kinematic window
All channels require roughly

$$
2.3 < M < 2.65~\mathrm{GeV}/c^2
$$

and (where applied) a CMS momentum cut $p^*(\Xi_c^+)>2.0\,\mathrm{GeV}/c$ to enrich continuum charm.

### Channel 1 — $p\,\pi^-\pi^+$ (`ppipi/xic_rec.py`)
- Particle lists: `p+:std`, `pi+:std` with IP-origin cuts  
  `dr < 1`, `|dz| < 3`, `thetaInCDCAcceptance`
- Decay string: `Xi_c+:ppipi -> p+:std pi-:std pi+:std`
- Variables saved: kinematics, PID, track hits, CMS-frame aliases, MC truth

### Channel 3 — $\Sigma^+\pi^-K^+$ (`EpiK/xic_rec.py`)
- Prompt: `pi+:std`, `K+:std` (IP cuts)
- Proton from $\Sigma^+$: `p+:uncorrected` (not forced to IP)
- $\pi^0$: standard list `stdPi0s(..., listtype='eff40_May2020Fit')`
- $\Sigma^+$ window: $1.1 < M(\Sigma^+) < 1.219~\mathrm{GeV}/c^2$
- Decay string: `Xi_c+:Sigmapik -> Sigma+:ppi0loose pi-:std K+:std`
- Extra variables: flight information for intermediates, $\pi^0$ CMS momentum, etc.

### Forced decays (EvtGen excerpts)

**$p\,\pi^-\pi^+$** (`ppipi/xic.dec`):

```text
Decay Xi_c+
1.0 p+ pi- pi+ PHSP;
Enddecay
```

**$\Sigma^+\pi^-K^+$** (`EpiK/EouK.dec`):

```text
Decay Xi_c+
1.000 pi- K+ Sigma+ PHSP;
Enddecay
Decay Sigma+
1.000 p+ pi0 PHSP;
Enddecay
Decay pi0
1.000 gamma gamma PHSP;
Enddecay
```

> `PHSP` = pure phase space. Resonant $\phi\to K^+K^-$ structure is **not** modelled (see Limitations).

---

## 8. Selection: cut-based vs BDT

### Figure of merit
Both strategies optimise

$$
\mathrm{FoM}(t) = \frac{S(t)}{\sqrt{S(t)+B(t)}}
$$

where $t$ is either a single cut value or a BDT score threshold.

### Why exclude mass from the BDT?
If invariant mass enters the classifier, the model can learn to carve a peak in $M(\Xi_c^+)$ artificially. We therefore train only on **PID + kinematics** that are independent of the observable used for yield extraction.

### Train / test protocol
- Library: `sklearn.model_selection.train_test_split`
- Fraction held out: **20%**
- Metric: `roc_auc_score` / ROC curve on the test set
- Model: XGBoost gradient-boosted trees (`feature_importances_` for interpretability)

---

## 9. Classifier features & performance

### Feature sets (by channel)

| Channel | Features used by the BDT |
|---------|--------------------------|
| $p\,\pi^-\pi^+$ (`pipik`) | `xic_CMS_p`, `p_pionID`, `p_kaonID`, `p_protonID` |
| $p\,K^-K^+$ (`pkk`) | `Kplus_protonID`, `Kplus_pionID`, `Kplus_kaonID`, `xic_CMS_p`, `p_pionID`, `p_kaonID`, `p_protonID` |
| $\Sigma^+\pi^-K^+$ (`epic`) | `p_protonID`, `sigma_p_M`, `xic_CMS_p`, `pi0_CMS_p` |

### Relative importances (from `poster/analysis/channel_*.pkl`)

| Channel | Dominant feature(s) | Approx. relative weight |
|---------|---------------------|-------------------------|
| `pipik` | `p_protonID` | ~0.79 |
| `pkk` | `p_protonID`, then `xic_CMS_p`, `Kplus_kaonID` | ~0.56 / 0.18 / 0.16 |
| `epic` | `p_protonID`, `xic_CMS_p`, `sigma_p_M` | ~0.35 / 0.30 / 0.27 |

### Test-set AUC

| Channel | Label | AUC |
|---------|-------|-----|
| `pipik` | $\Xi_c^+ \to p^+\pi^-\pi^+$ | **0.925** |
| `pkk` | $\Xi_c^+ \to p^+K^-K^+$ | **0.960** |
| `epic` | $\Xi_c^+ \to \Sigma^+\pi^-K^+$ | **0.991** |

> **AUC** = probability that a random signal event scores higher than a random background event.  
> 0.5 ≈ coin flip · 1.0 ≈ perfect separation.

Summary figures live in `poster/figures/summary/`:

- `FIG_roc_overlay.png` — ROC curves for all three channels  
- `FIG_feature_importance.png` — grouped importances (union of features)

---

## 10. Quantitative results

Signal and background **particle counts** before selection, after cut-based selection, and after the BDT cut (from the poster Results table):

| Channel | Before $S$ | Before $B$ | Cut-based $S$ | Cut-based $B$ | BDT $S$ | BDT $B$ |
|---------|------------|------------|---------------|---------------|---------|---------|
| $p\,\pi^-\pi^+$ | 59 908 | 292 850 | 55 945 | 73 422 | 50 839 | 45 610 |
| $p\,K^-K^+$ | 58 458 | 415 016 | 54 008 | 99 109 | 46 783 | 27 340 |
| $\Sigma^+\pi^-K^+$ | 27 928 | 8 128 175 | 10 834 | 20 097 | 16 561 | 19 750 |

**Takeaway:** In every channel the multivariate BDT improves background rejection relative to the sequential single-variable baseline; for the hardest ($\Sigma\pi K$) mode it also recovers substantially more signal than the cut-based path.

Mass spectra **before / after** the channel-specific BDT working point are in `poster/figures/mass_spectra/`.

---

## 11. Poster & figures

| Path | Contents |
|------|----------|
| `poster/latex/main.tex` | Full EPIC 2026 beamerposter source (120 × 90 cm) |
| `poster/latex/*.png` | Logos + figures embedded by the TeX |
| `poster/figures/` | Organised analysis plots (mass, FoM, summary) |
| `poster/analysis/combine_figure.py` | Builds ROC overlay + feature-importance panels from the three `channel_*.pkl` files |

**Compile the poster** (from `poster/latex/`, with a TeX Live install that includes `beamerposter`):

```bash
cd poster/latex
pdflatex main.tex
```

**Rebuild combined ML summary plots** (from `poster/analysis/`):

```bash
cd poster/analysis
python3 combine_figure.py
# writes FIG_roc_overlay.png and FIG_feature_importance.png in CWD
```

---

## 12. How to reproduce

> **Recommended entry point:** download the published ntuples from Zenodo
> ([10.5281/zenodo.21422334](https://doi.org/10.5281/zenodo.21422334)) and run the BDT notebooks.
> Full MC generation and detector simulation require a working **Belle II basf2** environment
> and collaboration software access. Paths in the steering files point at a cluster workspace
> (e.g. `/belle2work/...`) and must be edited for your site.

### A. Generate + simulate + reconstruct (example: $p\pi\pi$)

```bash
# inside a basf2 release environment
cd ppipi
basf2 pic_gen.py          # EvtGen + Geant4 + reconstruction → xic.mdst.root
basf2 xic_rec.py          # rebuild candidates → analysis ntuple / ROOT output
```

HTCondor wrappers: `ppipi.sh` / `ppipi.sub` (and analogues under `EpiK/`).

### B. Train the BDT & export channel pickles

Open the channel notebook, e.g. `ppipi/EPIC_2026Workshop_FBDT.ipynb`:

1. Load reconstructed candidates into a DataFrame  
2. Define `feature_list` (see §9)  
3. `train_test_split(..., test_size=0.2)`  
4. Fit XGBoost; evaluate ROC / AUC  
5. Scan FoM vs BDT score → set `CUT`  
6. Export `channel_<prefix>.pkl` and before/after mass figures  

CONFIG block pattern used in the notebooks:

```python
# ppipi     : PREFIX="pipik"; CUT=0.26; LABEL=r"$\Xi_c^+ \to p^+\pi^-\pi^+$"
# pKK       : PREFIX="pkk";   CUT=0.31; LABEL=r"$\Xi_c^+ \to p^+K^-K^+$"
# sigmapik  : PREFIX="epic";  CUT=0.24; LABEL=r"$\Xi_c^+ \to \Sigma^+\pi^-K^+$"
```

### C. Combine channels for the poster summary

Copy the three pickles into `poster/analysis/` (or run there), then:

```bash
python3 combine_figure.py
```

---

## 13. Limitations & future work

**Limitations (as stated on the poster)**

1. The $\Xi_c^+$ is forced to decay with a **100% branching fraction** in EvtGen, so quoted purities are **relative to this MC sample**, not absolute physical rates.  
2. The **phase-space** decay model omits the $\phi\to K^+K^-$ resonance — precisely where a large fraction of the true $pKK$ signal is expected.

**Future work**

- Apply the validated pipeline to **recorded Belle II collision data**  
- Extract branching fractions **relative to a Cabibbo-favoured reference mode**  
- Introduce resonant decay models (e.g. $\Xi_c^+ \to p\,\phi$) for the $pKK$ channel  

---

## 14. Acknowledgments & references

**Tools:** basf2 · XGBoost · KKMC / EvtGen / PYTHIA · Geant4 · HTCondor · scikit-learn · Matplotlib · LaTeX beamerposter  

**Thanks:** The Belle II collaboration for software access; **Dr. Jake Bennett** and the entire **EPIC** (*Exploring Particle Physics Integrated with Computing*) team for guidance throughout.

**Data**

1. Marasini, A., Shrestha, R., Lamsal, S., & Bhattarai, S. (2026). *Simulated Monte Carlo Ntuples for Ξc+ → pπ−π+, pK−K+, and Σ+π−K+ at Belle II* (v1) [Data set]. Zenodo. [https://doi.org/10.5281/zenodo.21422334](https://doi.org/10.5281/zenodo.21422334)

**References**

1. LHCb Collaboration, *First observation of $\Xi_c^+ \to p\phi$*, JHEP (2019).  
2. Belle II Experiment — [belle2.org](https://belle2.org)  
3. SuperKEKB — [www-superkekb.kek.jp](https://www-superkekb.kek.jp/)  
4. KEK — [www.kek.jp](https://www.kek.jp/en/)  
5. Zenodo dataset — [zenodo.org/records/21422334](https://zenodo.org/records/21422334)

---

<div align="center">

<img src="docs/assets/belle2_logo.png" alt="Belle II" height="40"/>
&nbsp;&nbsp;
<img src="docs/assets/epic_logo.png" alt="EPIC" height="48"/>
&nbsp;&nbsp;
<img src="docs/assets/usm_logo.png" alt="USM" height="48"/>
&nbsp;&nbsp;
<img src="docs/assets/olemiss_full_logo.svg" alt="University of Mississippi" height="48"/>
&nbsp;&nbsp;
<img src="docs/assets/olemiss_athletic_logo.png" alt="Ole Miss" height="44"/>

<br/><br/>

**Reconstructing the $\Xi_c^+$ Charmed Baryon in Three Decay Channels at Belle II**  
*EPIC 2026 · University of Southern Mississippi · University of Mississippi*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21422334.svg)](https://doi.org/10.5281/zenodo.21422334)

<sub>
Logos: Belle II / KEK / SuperKEKB from <a href="https://belle2.org">belle2.org</a>;
EPIC workshop mark from project branding (*Exploring Particle Physics Integrated with Computing*);
University of Mississippi full wordmark and athletic mark from
<a href="https://commons.wikimedia.org/wiki/File:University_of_Mississippi_Full_Logo.svg">Wikimedia Commons</a>
and
<a href="https://commons.wikimedia.org/wiki/File:Ole-miss_logo_from_NCAA.svg">NCAA / Wikimedia</a>;
USM mark from the project poster; Python / Jupyter / NumPy / Matplotlib / scikit-learn / LaTeX from public logo sources;
XGBoost / ROOT / Geant4 / HTCondor marks via project GitHub avatars or public CDN.
</sub>

</div>
