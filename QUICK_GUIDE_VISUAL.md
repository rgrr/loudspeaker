# Quick Start: Visualized Loudspeaker Design

## 🚀 60-Second Setup

### 1. Open in VS Code
```bash
code speaker_design_visual.ipynb
```

### 2. Add Your Driver Specs
Run this cell and edit with your woofer parameters:
```python
woofer = DriverSpecs(
    fs=45.0,        # Your driver's resonant frequency
    Qts=0.35,       # From datasheet
    Qms=5.5,        # From datasheet
    Qes=0.38,       # Calculated: 1/Qes = 1/Qts - 1/Qms
    Vas=22.0,       # From datasheet (liters)
    Xmax=5.0,       # From datasheet (mm)
    Sd=130.0,       # Effective piston area (cm²)
    Re=6.0,         # From datasheet (ohms)
    Le=0.8,         # From datasheet (mH)
    Z_nom=8.0       # Nominal impedance (ohms)
)
```

### 3. Run All Cells
Press **Ctrl+Alt+Enter** to execute the entire notebook

### 4. View Visualizations
Plots appear below each code cell automatically

---

## 📊 What Each Plot Shows

| Plot | Shows | Use For |
|------|-------|---------|
| **System Q vs Volume** | How box size affects bass peak | Choose enclosure size |
| **Resonance Frequency** | Bass response with different volumes | Find -3dB point |
| **Frequency Response** | Full acoustic response curve | Verify smooth response |
| **Port Tuning** | Ported box design parameters | Alternative designs |
| **Crossover Components** | Inductor/capacitor values | Order parts |
| **SPL Performance** | Speaker loudness @ different power levels | Match to amplifier |

---

## 🎯 Key Design Values to Note

**From Summary Table at End:**
- **Recommended Volume** (liters)
- **Qtc** (should be ~0.7)
- **Bass Resonance (-3dB)** in Hz
- **Crossover Frequency** (typically 2.5 kHz)
- **Component Values:**
  - Inductor: ___ mH
  - Capacitor: ___ µF
- **Sensitivity** at 1W/1m
- **Max SPL** at 50W

---

## 🔄 Workflow

```
1. Edit Driver Specs
        ↓
2. Run Sealed Box Cells (1-5)
        ↓
3. Check Plots → Choose Volume
        ↓
4. Run Crossover Cells (8-9)
        ↓
5. Note Component Values
        ↓
6. Run SPL Cells (10-11)
        ↓
7. Review Summary Table
        ↓
8. Order Parts & Build!
```

---

## 🎨 Plot Colors

- **Blue** = Sealed box / Woofer
- **Green** = Optimal range / Good designs
- **Red** = Ported box / Reference
- **Purple** = Tweeter / Compliance
- **Gray** = Reference lines (-3dB, etc)

---

## ⚙️ Customize for Your Design

### Change Box Volumes Analyzed
```python
volumes = np.linspace(10, 35, 15)  # Edit start, end, step count
```

### Change Crossover Frequencies
```python
crossover_freqs = np.linspace(1500, 4000, 10)  # Edit range
```

### Change Power Levels (SPL Plot)
```python
power_levels = np.array([1, 5, 10, 20, 50, 100])  # Your amp power
```

---

## ✅ Verification Checklist

After running notebook, verify:

- [ ] Plots display correctly (not blank)
- [ ] Qtc curve crosses 0.7 at reasonable volume
- [ ] Frequency response curves make sense
- [ ] Component values are realistic (L: 0.3-1.5mH, C: 4-16µF)
- [ ] SPL at 50W is reasonable for your amplifier
- [ ] Summary table has all values filled in

---

## 🛠️ Build Checklist

Once you have the numbers:

1. **Enclosure**
   - [ ] Volume (liters): ___
   - [ ] Approximate dimensions: W × H × D mm

2. **Components to Order**
   - [ ] Woofer driver (qty: 2 for stereo pair)
   - [ ] Tweeter driver (qty: 2 for stereo pair)
   - [ ] Inductor: ___ mH (qty: 2)
   - [ ] Capacitor: ___ µF, 100V+ (qty: 2)
   - [ ] 18 AWG speaker wire
   - [ ] Binding posts or connectors
   - [ ] MDF or plywood (for enclosure)
   - [ ] Wood bracing material
   - [ ] Wood finish (paint/veneer/stain)

3. **Tools You'll Need**
   - Saw or CNC for cutting
   - Screwdriver or nail gun
   - Sandpaper
   - Wood adhesive
   - Measuring tape

---

## 📋 File Reference

| File | Purpose |
|------|---------|
| **speaker_design_visual.ipynb** | Main interactive notebook with plots |
| **VISUALIZATION_GUIDE.md** | Detailed explanation of all sections |
| **acoustic_calculator.py** | Command-line tool (alternative to notebook) |
| **ACOUSTIC_GUIDE.md** | Theory and formulas reference |

---

## 🆘 Troubleshooting

**Q: Plots not showing?**
A: Scroll down in the notebook cell, or re-run the cell with Ctrl+Enter

**Q: "Module not found: matplotlib"?**
A: Install with `pip install matplotlib numpy`

**Q: Numbers don't look right?**
A: Double-check your driver specs against the datasheet

**Q: Box volume seems too big?**
A: Check Qtc - if >1.0, volume is too small; if <0.5, volume too large

---

## 🎓 Learn More

- **ACOUSTIC_GUIDE.md** - Understand the science
- **QUICK_START.py** - Command-line examples
- **acoustic_calculator.py** - Reusable Python module

---

**Ready? Open speaker_design_visual.ipynb and start designing!** 🔊

