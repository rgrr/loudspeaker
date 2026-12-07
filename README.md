# 🔊 Loudspeaker Design Toolkit

**Design a 2-way bookshelf speaker from driver datasheet to build drawings and crossover - in one Jupyter notebook.**

All units are metric (mm, L, Hz).

---

## 🚀 Quick Start

```bash
pip install numpy scipy matplotlib jupyter
code notebooks/speaker_design.ipynb
```

1. Enter all woofer and tweeter data (Thiele/Small + dimensions) in **section 1 (Driver Parameters)**
2. Choose sealed/vented and the net volume in **section 2 (Enclosure Design)**
3. *Run All* - review plots, drawings and the specification sheet

Details: [docs/SPEAKER_DESIGN_GUIDE.md](docs/SPEAKER_DESIGN_GUIDE.md)

---

## 📂 Project Structure

```
loudspeaker/
├── notebooks/
│   └── speaker_design.ipynb       ⭐ Main tool: enclosure, drawings, simulation, crossover
│
├── docs/
│   ├── SPEAKER_DESIGN_GUIDE.md    How to use the notebook and read its results
│   └── ACOUSTIC_GUIDE.md          Theory: Thiele/Small parameters, sealed vs vented
│
├── tools/                         Command-line scripts (older, simpler models)
│   ├── acoustic_calculator.py     Calculation classes, usable as a module
│   ├── QUICK_START.py             Examples for acoustic_calculator
│   ├── design_template.py         Design documentation template
│   ├── REFERENCE_CARD.py          Quick formula reference
│   ├── housing_optimizer.py       Legacy enclosure script (superseded by the notebook)
│   └── housing_optimizer_advanced.py  Legacy enclosure + drawing script
│
├── old_docs/                      Archived documentation of earlier notebook versions
├── START.md                       Navigation guide
└── README.md                      This file
```

---

## ✨ What the Notebook Does

| Section | Content |
|---|---|
| 1. Driver parameters | Woofer T/S data (fs, Qts, Vas, Sd, Re, Le, Qms, Xmax) |
| 2. Enclosure design | Sealed or vented alignment, Qtc / F3, response comparison of alternatives |
| 3. Geometry & construction | Net → gross volume, internal/external dimensions, baffle layout and bracing with fit checks, panel resonances, third-angle technical drawing (front/top/side), construction sections A-A / B-B, isometric view, cut list |
| 4. Detailed simulation | Lumped-element model: SPL at 2.83 V, impedance, cone excursion vs. Xmax, max SPL, group delay, damping material, baffle step and edge diffraction of the real front panel; consistency check of the datasheet |
| 5. Crossover | Passive 2-way network (baffle-step compensation, low-pass, Zobel, high-pass, L-pad) optimised against the simulated woofer and a tweeter model, rounded to purchasable parts, with system response and impedance |
| 6. Specification sheet | Dimensions, performance, materials, mounting, crossover |

---

## 📋 Driver Data You Need

From the woofer datasheet: `fs`, `Qts`, `Vas`, `Sd`, `Re`, `Le`, `Qms`, `Xmax` (and optionally `Qes`, `Bl`, `Mms` for the consistency check).
From the tweeter datasheet: `fs`, `Re`, `Qms`, `Qes`, sensitivity (the notebook ships with a generic 25 mm dome model).

---

## ⚠️ Limits of the Model

- Anechoic, on-axis simulation; room gain and placement are not modelled
- Simplified edge-diffraction model; no cone break-up or off-axis behaviour
- Crossover values are a starting point - verify by measurement (e.g. REW + measurement microphone) before the final build

---

## ✅ Requirements

- Python 3.10+ with `numpy`, `scipy`, `matplotlib`, `jupyter`
- VS Code with the Python and Jupyter extensions (recommended)

---

## 📄 License

MIT License - see [LICENSE](LICENSE)
