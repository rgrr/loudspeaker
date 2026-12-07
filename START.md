# 🚀 Loudspeaker Design - Quick Navigation

## I want to design my speaker

```bash
code notebooks/speaker_design.ipynb
```
1. Section 1: enter all woofer and tweeter datasheet values
2. Section 2: choose `box_type` ("sealed" / "vented") and the net volume `Vb`
3. *Run All*
4. Check the fit checks, simulation summary, crossover parts list and specification sheet

Guide: [docs/SPEAKER_DESIGN_GUIDE.md](docs/SPEAKER_DESIGN_GUIDE.md)

---

## I want to understand the theory

[docs/ACOUSTIC_GUIDE.md](docs/ACOUSTIC_GUIDE.md) - Thiele/Small parameters, sealed vs. vented, formulas.
The notebook also ends with a formula reference.

---

## I want to use Python scripts

```bash
python tools/acoustic_calculator.py
python tools/QUICK_START.py
```
These use simpler models than the notebook. `tools/housing_optimizer*.py` are legacy scripts superseded by the notebook.

---

## Common tasks

| Task | Where |
|---|---|
| Change driver data (woofer + tweeter, incl. dimensions) | Notebook section 1 |
| Sealed ↔ vented, box volume | Notebook section 2 (`box_type`, `Vb`, `port_tune_freq`) |
| Box shape, panel thickness, bracing | Section 3: `aspect_w/h/d` (geometry), `wall_t`, `baffle_t`, `n_braces`, `dowel_d` (layout) |
| Damping material | Section 4: `stuffing` |
| Crossover frequency, baffle-step compensation | Section 5: `f_x`, `bsc_db` |
| Parts list | Section 5 output |
| Dimensions for cutting | Technical drawing + specification sheet |

---

## Troubleshooting

- **Notebook shows old content / overwrites changes** → close the tab without saving or run *File: Revert File*
- **Import errors** → `pip install numpy scipy matplotlib jupyter`
- **NameError in a cell** → run all cells from the top (*Run All*)
