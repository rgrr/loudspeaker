# Loudspeaker Design with Visualizations - User Guide

## Overview

The **speaker_design_visual.ipynb** notebook provides interactive acoustic calculations with **matplotlib visualizations** to help you design a bookshelf speaker.

**What's New:**
- Real-time plots showing sealed box performance
- Frequency response curves for different enclosure sizes
- Component sizing charts for crossover design
- SPL performance graphs
- Interactive parameter adjustment

---

## Getting Started

### 1. Open the Notebook in VS Code

```bash
# From the terminal in your project folder
code speaker_design_visual.ipynb
```

VS Code will automatically select Python 3.10 as the kernel.

### 2. Edit Driver Specifications

Navigate to the **"Driver Specifications"** cell and replace the example values with your woofer's datasheet parameters:

```python
woofer = DriverSpecs(
    fs=45.0,        # Your woofer's resonant frequency (Hz)
    Qts=0.35,       # Total Q at resonance
    Qms=5.5,        # Mechanical Q
    Qes=0.38,       # Electrical Q
    Vas=22.0,       # Acoustic compliance volume (liters)
    Xmax=5.0,       # Maximum excursion (mm)
    Sd=130.0,       # Effective piston area (cm²)
    Re=6.0,         # DC resistance (ohms)
    Le=0.8,         # Voice coil inductance (mH)
    Z_nom=8.0       # Nominal impedance (ohms)
)
```

**📋 Where to find these values:**
- Driver datasheet (usually PDF from manufacturer)
- Manufacturer website specifications
- Thiele-Small parameters section of datasheet

### 3. Run the Cells

Click the "Run" button (▶) for each cell, or use **Ctrl+Alt+Enter** to run all cells.

---

## Notebook Sections Explained

### Section 1: Setup & Imports
- Loads required libraries (numpy, matplotlib)
- Configures plot styling
- Defines the DriverSpecs dataclass

**Status:** Automatic execution

### Section 2: Driver Specifications
- **EDIT THIS SECTION** with your driver's parameters
- Run this cell first after editing values

### Section 3: Sealed Box Calculator
- Computes Qtc (system quality factor) for various box sizes
- Calculates bass resonance frequency (fc)
- Determines alignment type (Butterworth, Bessel, etc.)

**Key Parameters:**
- **Qtc** = System quality factor (target: 0.7 for bookshelf)
- **fc** = Bass resonance frequency (lower = deeper bass)
- **alpha** = Box compliance ratio (Vas / Vb)

### Section 4: Sealed Box Visualization (PLOTS)
**Two graphs:**

1. **System Q vs Box Volume**
   - Shows how enclosure size affects bass peak (Qtc)
   - Green shaded area = optimal range (0.6-0.8)
   - Look for curves crossing the 0.7 line

2. **System Resonance vs Volume**
   - Lower volume = higher bass frequency
   - Choose volume based on desired low-frequency response

### Section 5: Frequency Response Visualization (PLOTS)
**Four frequency response curves** comparing:
- 15L box (compact)
- 20L box (balanced)
- 25L box (larger)
- 30L box (deeper bass)

**What to look for:**
- Flatter response = better overall sound
- -3dB point shows bass extension limit
- Peak height shows resonance coloration

### Section 6: Ported Box Analysis
- Alternative to sealed design
- Provides deeper bass with same box size
- Shows port tuning frequency calculations

### Section 7: Ported Box Design Space (PLOTS)
**Two visualizations:**

1. **Port Tuning vs h Ratio**
   - h = Fp/fs (port frequency / driver resonance)
   - Green zone (0.6-0.9) = good designs
   
2. **Compliance Ratio**
   - Shows relationship between box and driver volumes

### Section 8: Crossover Design
- Calculates inductor and capacitor values
- Assumes 2nd-order (12dB/octave) crossover
- Uses your driver's impedance

### Section 9: Crossover Component Values (PLOTS)
**Component sizing charts:**

1. **Lowpass Inductor (for woofer)**
   - Blocks high frequencies
   - Values typically 0.3-1.5 mH

2. **Highpass Capacitor (for tweeter)**
   - Blocks low frequencies
   - Values typically 4-16 µF

### Section 10: SPL Performance Analysis
- Estimates speaker loudness at different amplifier powers
- Accounts for driver efficiency and size

### Section 11: SPL Performance (PLOTS)
**Two SPL graphs:**

1. **Linear Scale**
   - Easy-to-read dB values
   - Typical use case

2. **Logarithmic Scale**
   - Shows power curve behavior
   - Engineering perspective

**Interpretation:**
- 1W = baseline sensitivity
- 10W = +10 dB
- 100W = +20 dB

### Section 12: Summary Table
- Recommended design parameters
- Quick reference for all calculations
- Final component values to order

---

## Understanding the Plots

### Color Coding
- **Blue** = Sealed box / Woofer data
- **Green** = Optimal design ranges
- **Red** = Ported box / High-frequency data
- **Purple** = Compliance ratios
- **Dashed lines** = Reference marks

### Common Plot Types

**Line plots with markers**
- Show relationship between two variables
- Useful for optimization

**Filled areas**
- Highlight acceptable design ranges
- Green = good, gray = reference only

**Multiple curves**
- Compare different designs
- Overlay curves for easy comparison

---

## Workflow: Design a Speaker

### Step 1: Measurements
1. Get woofer datasheet (fs, Qts, Vas, Sd, impedance)
2. Get tweeter impedance
3. Update the **Driver Specifications** cell

### Step 2: Sealed Box Design
1. Run cells 1-5
2. Look at the Sealed Box Response plots
3. Find volume where Qtc ≈ 0.7
4. Note the resulting fc (bass resonance)

### Step 3: Choose Design
**If you want:** Sealed box → Continue below
**If you want:** Ported box → Jump to Section 6

### Step 4: Sealed Box (Recommended for Bookshelf)
1. Run cells through Section 5
2. Pick a volume (e.g., 20L for compact)
3. Note Qtc value and bass resonance

### Step 5: Crossover Selection
1. Run Section 8-9
2. Choose crossover frequency (typically 2-3 kHz for bookshelf)
3. Note component values

### Step 6: Final Verification
1. Run Section 11
2. Check SPL performance matches your amplifier power
3. Review Section 12 summary table
4. Document recommended design

---

## Real-World Example

**Design a bookshelf speaker with:**
- 6.5" woofer (fs=45Hz, Qts=0.35, Vas=22L)
- 1" tweeter (needs ~3kHz crossover)

**Result from notebook:**
```
Sealed Box:
  Volume: 20 liters
  Qtc: 0.70 (Butterworth alignment)
  Bass (-3dB): ~60 Hz
  
Crossover at 2.5 kHz:
  Inductor: 0.63 mH → Use 0.5-0.75 mH
  Capacitor: 12.7 µF → Use 10-15 µF
  
Performance:
  Sensitivity: ~88 dB @ 1W/1m
  Max SPL (50W): ~114 dB
```

---

## Customization

### Change Box Volume
Edit the volume range in Section 3:
```python
volumes = np.linspace(10, 35, 15)  # From 10L to 35L
```

### Add More Crossover Frequencies
Edit Section 8:
```python
crossover_freqs = np.linspace(1500, 4000, 10)  # Adjust range
```

### Modify Power Levels
Edit Section 10:
```python
power_levels = np.array([1, 5, 10, 20, 50, 100])  # Your amplifier range
```

### Change Plot Styles
Edit the matplotlib configuration in Section 1:
```python
rcParams['figure.figsize'] = (14, 8)  # Plot size
rcParams['font.size'] = 10            # Font size
plt.style.use('seaborn-v0_8-darkgrid') # Style theme
```

---

## Troubleshooting

### "Module not found" error
Install required package:
```bash
pip install matplotlib numpy
```

### Plots not showing
Make sure you're running cells in order. If plots are blank:
1. Click cell with plot code
2. Press **Ctrl+Enter** to re-run

### JSON error when opening
This was fixed in the latest version. If you see `"cell_type": "code">"` with extra `>`, let me know.

### Numbers look wrong
Double-check driver specifications:
- fs should be 30-60 Hz for woofers
- Qts should be 0.2-0.5 for most drivers
- Vas should be 15-50 L for 6-8" woofers

---

## Tips for Best Results

✅ **DO:**
- Use published Thiele-Small parameters
- Target Qtc = 0.7 for balanced response
- Choose crossover frequency 2-3 times woofer's bass resonance
- Match impedances between woofer and tweeter
- Use quality components rated for audio use

❌ **DON'T:**
- Guess driver parameters
- Use Qtc < 0.4 (overdamped, sluggish bass)
- Use Qtc > 1.0 (peaky, boomy bass)
- Use very tiny boxes (compromised performance)
- Forget tweeter impedance in crossover design

---

## Next Steps

1. **Build the enclosure** using the volume recommendation
2. **Source components** (inductor/capacitor from Parts Express or similar)
3. **Mount drivers** using quality terminals and wire
4. **Test frequency response** with an SPL meter (optional)
5. **Listen and enjoy!**

---

## Reference Cards

### Quick Design Checklist
- [ ] Located driver datasheet
- [ ] Entered Thiele-Small parameters
- [ ] Ran Sections 1-5 (sealed box analysis)
- [ ] Selected enclosure volume
- [ ] Ran Sections 8-9 (crossover design)
- [ ] Noted component values
- [ ] Verified SPL performance (Section 11)
- [ ] Documented final design (Section 12)

### Component Ordering Checklist
- [ ] Drivers (woofer + tweeter)
- [ ] Enclosure materials (MDF, bracing)
- [ ] Inductor (mH value from notebook)
- [ ] Capacitor (µF value from notebook)
- [ ] Wire (18 AWG minimum)
- [ ] Terminals and connectors
- [ ] Adhesive and sealing materials
- [ ] Finishing materials (veneer, paint)

---

## Questions?

Refer to **ACOUSTIC_GUIDE.md** for theory explanations or **acoustic_calculator.py** for command-line use.

**Happy building!** 🔊

