# 🔊 Loudspeaker Acoustic Design Toolkit

**Professional acoustic calculations with interactive visualizations for designing high-quality bookshelf speakers.**

---

## 🚀 Quick Start (60 Seconds)

```bash
# 1. Open the interactive notebook
code notebooks/speaker_design_visual.ipynb

# 2. Edit cell 2 with your driver's Thiele-Small parameters
# (Get from driver datasheet: fs, Qts, Vas, etc.)

# 3. Run all cells
# Press: Ctrl+Alt+Enter

# 4. View visualizations and Summary Table
# Done! 🎉
```

---

## 📂 Project Structure

```
loudspeaker/
├── notebooks/              ← INTERACTIVE DESIGN TOOLS
│   ├── speaker_design_visual.ipynb    ⭐ Main tool (with 10 plots)
│   └── speaker_design.ipynb           (Original version)
│
├── docs/                   ← DOCUMENTATION
│   ├── QUICK_GUIDE_VISUAL.md          (5-min quick start)
│   ├── VISUALIZATION_GUIDE.md         (Complete 20-30 min reference)
│   ├── ACOUSTIC_GUIDE.md              (Theory & formulas)
│   └── COMPLETION_REPORT.md           (Project summary)
│
├── tools/                  ← COMMAND-LINE TOOLS & SCRIPTS
│   ├── acoustic_calculator.py         (Core calculation engine)
│   ├── QUICK_START.py                 (Example code)
│   ├── design_template.py             (Custom design template)
│   └── REFERENCE_CARD.py              (Quick reference functions)
│
├── old_docs/               ← ARCHIVED DOCUMENTATION
│   └── [Previous versions & reference docs]
│
└── README.md               ← This file
```

---

## 📖 Documentation by Use Case

### "I want to design a speaker right now!"
→ Read **[docs/QUICK_GUIDE_VISUAL.md](docs/QUICK_GUIDE_VISUAL.md)** (5 min)
→ Open **notebooks/speaker_design_visual.ipynb**
→ Follow the 4-step setup

### "I want to understand everything"
→ Read **[docs/VISUALIZATION_GUIDE.md](docs/VISUALIZATION_GUIDE.md)** (20-30 min)
→ Every cell explained in detail
→ Customization examples included

### "I want acoustic theory"
→ Read **[docs/ACOUSTIC_GUIDE.md](docs/ACOUSTIC_GUIDE.md)** (30+ min reference)
→ Thiele-Small parameters explained
→ Design formulas and principles

### "I want to code it myself"
→ Check **tools/acoustic_calculator.py**
→ See **tools/QUICK_START.py** for examples
→ Use as Python module: `from acoustic_calculator import EnclosureDesigner`

---

## ✨ What You Get

### 🎯 Interactive Notebook: `speaker_design_visual.ipynb`
- 25 cells with calculations + visualizations
- **10 professional plots** showing acoustic design relationships
- Color-coded optimal design ranges
- Summary table with all recommendations
- **Ready to use immediately**

### 📊 The 10 Visualizations
1. System Q (Qtc) vs Volume
2. Bass Resonance Frequency vs Volume
3-6. Frequency Response Curves (4 volumes)
7. Port Tuning vs Design Ratio
8. Compliance Ratio Analysis
9. Lowpass Inductor (mH) vs Frequency
10. Highpass Capacitor (µF) vs Frequency
11-12. SPL Performance (linear + log scale)

### 🔧 Command-Line Tools
- `acoustic_calculator.py` - Core calculation engine
- `QUICK_START.py` - Worked examples
- `design_template.py` - Custom design template
- `REFERENCE_CARD.py` - Quick function reference

### 📚 Documentation
- Quick start guide (5 min)
- Complete reference (20-30 min)
- Acoustic theory guide (reference)
- Project completion report

---

## 🎨 Visualization Guide

| Plot | Shows | Use For |
|------|-------|---------|
| Qtc vs Volume | How box size affects bass peak | Choose enclosure size |
| Freq vs Volume | Bass response at different sizes | Find -3dB point |
| Frequency Curves | Full acoustic response | Verify smooth response |
| Port Tuning | Ported design optimization | Alternative designs |
| Compliance Ratio | Box vs driver volume | Sealed vs ported comparison |
| Inductor Chart | Required mH values | Order components |
| Capacitor Chart | Required µF values | Order components |
| SPL Linear | Speaker loudness | Match to amplifier |
| SPL Log Scale | Power relationship | Engineering view |

---

## ⚡ 3 Usage Paths

### Path 1: Interactive (Easiest - 30 minutes)
```bash
code notebooks/speaker_design_visual.ipynb
# Edit driver specs → Run → View plots → Done!
```

### Path 2: Command-Line (Fast - 10 minutes)
```bash
python tools/acoustic_calculator.py
# Calculations without visualization
```

### Path 3: Python Module (Flexible - Custom)
```python
from tools.acoustic_calculator import EnclosureDesigner
# Use in your own code
```

---

## 📋 Driver Specifications You Need

Get these from your driver's datasheet (usually PDF):

```
✓ fs       = Resonant frequency (Hz)
✓ Qts      = Total Q at resonance
✓ Qms      = Mechanical Q
✓ Qes      = Electrical Q
✓ Vas      = Compliance volume (liters)
✓ Xmax     = Maximum excursion (mm)
✓ Sd       = Effective piston area (cm²)
✓ Re       = DC resistance (ohms)
✓ Le       = Voice coil inductance (mH)
✓ Z_nom    = Nominal impedance (ohms)
```

---

## 🎯 Key Design Values

| Parameter | Target | Range |
|-----------|--------|-------|
| **Qtc** | 0.7 | 0.6-0.8 (optimal) |
| **Bass (-3dB)** | - | 40-80 Hz |
| **Box Volume** | - | 15-30 L (bookshelf) |
| **Crossover** | 2.5 kHz | 2-3.5 kHz |
| **Inductor** | - | 0.3-1.5 mH |
| **Capacitor** | - | 4-16 µF |
| **Power** | - | 20-100W (bookshelf) |

---

## 🔄 Design Workflow

```
1. Get Driver Datasheet
        ↓
2. Open speaker_design_visual.ipynb
        ↓
3. Edit Cell 2 (enter your specs)
        ↓
4. Run All Cells
        ↓
5. Review Plots (10 visualizations)
        ↓
6. Check Summary Table
        ↓
7. Order Parts
        ↓
8. Build Enclosure
        ↓
9. Enjoy! 🎉
```

---

## ✅ System Requirements

- **Python:** 3.10+ (tested with 3.10.2)
- **OS:** Windows, Mac, or Linux
- **Editor:** VS Code with Python extension (recommended)

### Dependencies
```bash
pip install numpy matplotlib jupyter
```

---

## 🆘 Common Questions

**Q: Can't open the notebook?**
A: Install VS Code Python extension, then: `pip install jupyter`

**Q: Plots not showing?**
A: Run cells in order, then: `pip install matplotlib`

**Q: Numbers don't make sense?**
A: Check driver specs against datasheet, read docs/ACOUSTIC_GUIDE.md

**Q: Want to customize?**
A: See docs/VISUALIZATION_GUIDE.md "Customization" section

---

## 📚 Documentation Index

| Document | Purpose | Time |
|----------|---------|------|
| **docs/QUICK_GUIDE_VISUAL.md** | 60-second quick start | 5 min |
| **docs/VISUALIZATION_GUIDE.md** | Complete reference | 20-30 min |
| **docs/ACOUSTIC_GUIDE.md** | Theory & formulas | 30+ min (ref) |
| **docs/COMPLETION_REPORT.md** | Project summary | 10 min |

---

## 🛠️ For Developers

The `acoustic_calculator.py` module provides reusable classes:

```python
from tools.acoustic_calculator import (
    EnclosureDesigner,
    CrossoverDesigner,
    SystemAnalyzer
)

# Example
designer = EnclosureDesigner(driver_specs)
result = designer.sealed_box(volume=20)
```

See `tools/QUICK_START.py` for complete examples.

---

## 📄 License

MIT License - See LICENSE file

---

## 🎓 Learn More

**Acoustic Theory:**
- Read docs/ACOUSTIC_GUIDE.md
- Research Thiele-Small parameters
- Understand sealed vs ported designs

**Speaker Building:**
- Use recommended enclosure volume
- Order components from Parts Express or similar
- Consult speaker building forums
- Test frequency response (optional)

---

## 🎉 You're Ready!

**Start designing now:**
```bash
code notebooks/speaker_design_visual.ipynb
```

Then:
1. Edit cell 2 (your driver specs)
2. Run all cells (Ctrl+Alt+Enter)
3. View plots and summary table
4. Build your speaker! 🔊

---

**Questions?** Check the docs/ folder for detailed guides.

**Happy building!** 🎶
