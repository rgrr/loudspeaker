# Using the Jupyter Notebook for Loudspeaker Design

## Quick Start

### Option 1: VS Code (Recommended)
1. Open VS Code
2. Install the Python extension (if not already installed)
3. Open the workspace folder: `C:\u\bruno\loudspeaker`
4. Right-click on `speaker_design.ipynb`
5. Select "Open with" → "Jupyter Notebook" (or just double-click)
6. VS Code will prompt you to select a kernel (choose Python 3.10)
7. Click "Run All" or run cells individually

### Option 2: Jupyter Lab/Notebook
```bash
cd C:\u\bruno\loudspeaker
jupyter notebook speaker_design.ipynb
```

Or:
```bash
cd C:\u\bruno\loudspeaker
jupyter lab speaker_design.ipynb
```

## Notebook Structure

The notebook is organized into 7 sections:

### 1. **Setup** (Run First)
- Imports libraries
- Defines the DriverSpecs class
- Must run before anything else

### 2. **Enter Your Driver Specifications**
- **EDIT THIS SECTION** with your driver's datasheet values
- Get fs, Qts, Vas from manufacturer PDF
- Other values (Qms, Qes, Xmax, Sd, etc.) are nice to have but not required
- After editing, run this cell

### 3. **Sealed Box Design**
- Calculates system parameters (Qtc, fc, alignment) for different box volumes
- Shows which volume gives best alignment (Qtc ≈ 0.7)
- Run this to see sealed box options

### 4. **Ported Box Design**
- Calculates system response for ported boxes
- Shows different port tuning frequencies
- Run this for ported box analysis

### 5. **Port Dimensions**
- Calculates port tube length and diameter
- Uses Helmholtz resonator equation
- Shows effective length with end correction
- Useful for building the actual port

### 6. **Crossover Design**
- Calculates component values (inductors and capacitors)
- Shows 1st and 2nd order crossovers
- 2nd order recommended (steeper roll-off)

### 7. **System Performance**
- Estimates SPL at different power levels
- Rough sensitivity calculation
- Performance targets for your design

### 8. **Summary and Recommendations**
- Quick reference table
- Best design recommendations
- Next steps

## How to Use It

### For Your First Design:

1. **Run the Setup cell** (Cell 1)
   - This loads all the functions you need

2. **Look at Example Results** 
   - Run cells 2-7 to see example with default 6.5" woofer
   - This shows you what all the numbers mean

3. **Get Your Driver Datasheet**
   - Find the PDF from manufacturer
   - Look for: fs, Qts, Vas

4. **Edit Cell 2** ("Enter Your Driver Specifications")
   - Replace the example values with YOUR driver's specs
   - Only fs, Qts, Vas are truly required
   - Re-run this cell

5. **Re-run All Analysis Cells** (3-7)
   - Each will update automatically with your specs

6. **Look at Results**
   - Find the sealed box with Qtc closest to 0.7
   - Or explore ported options
   - Choose which design appeals to you

### For Experimentation:

**To try different box volumes:**
- Edit the `volumes = [12, 15, 20, 25, 30]` line in Cell 3
- Change to: `volumes = [10, 15, 18, 22, 25]` for different range
- Re-run the cell to see updated results

**To try different port tunings:**
- Edit the `port_freqs = [40, 50, 60, 70]` line in Cell 4
- Change to explore different bass extension options
- Re-run the cell

**To try different crossover frequencies:**
- Edit the `fc_crossover = 2500.0` line in Cell 5
- Try 2000, 2500, 3000, 3500 Hz depending on your drivers
- Re-run to see component values update

## Understanding the Output

### Sealed Box Results:

- **alpha** = Vas/Vb ratio
  - Lower alpha = stiffer box, higher Q
  - Typical range: 0.8-1.5

- **Qtc** = System quality factor (THIS IS IMPORTANT)
  - 0.6-0.7: Butterworth/Bessel (neutral, tight bass) ✓ GOOD
  - 0.8-1.0: Chebyshev (peaky, more output)
  - < 0.4: Overdamped (slow bass)
  - > 1.0: Too peaky (avoid)

- **fc** = System resonance frequency in Hz
  - Where bass response peaks
  - Lower fc = deeper bass response

- **Alignment** = Classification of response type

### Ported Box Results:

- **h_ratio** = Fp/fs (frequency ratio)
  - 0.6-0.9: Good range
  - Lower = deeper bass (larger box)
  - Higher = more compact

- **design_type** = Description of this alignment

### Crossover Results:

- **L (mH)** = Inductor value in millihenries
  - Use nearest standard value: 0.25, 0.5, 0.75, 1.0 mH, etc.

- **C (µF)** = Capacitor value in microfarads
  - Use nearest standard value: 2.2, 4.7, 8, 10, 15, 22 µF, etc.

## Typical Results Example

```
SEALED BOX (20 Liters):
  Qtc = 0.69  → Bessel alignment (good!)
  fc = 56 Hz  → System resonance
  
CROSSOVER (2nd Order, 2500 Hz):
  Woofer: L = 0.509 mH → Use 0.5 mH
           C = 7.96 µF → Use 8 µF
  Tweeter: Same values
```

**Interpretation:** 
- 20L sealed box with this driver gives excellent Bessel alignment
- Crossover needs 0.5 mH inductor and 8 µF capacitor for each driver
- Bass peak at 56 Hz (good for music)

## Saving Your Work

The notebook auto-saves. To save specific designs:

1. **Take screenshots** of results
2. **Copy output** (select, Ctrl+C) into a text file
3. **Modify the notebook** to save your design:
   - Change the driver specs and add a comment
   - Save as new notebook: "my_design.ipynb"

## Troubleshooting

### "Module not found" error
- Make sure Python 3.10+ is installed
- In VS Code terminal: `pip install jupyter`

### Notebook doesn't open
- Check file location: `C:\u\bruno\loudspeaker\speaker_design.ipynb`
- Try opening from VS Code: File → Open File

### Numbers don't look right
- Double-check your driver specs from datasheet
- Confirm fs, Qts, Vas are correct
- Try the example values first to understand typical results

### How do I interpret weird results?
- See ACOUSTIC_GUIDE.md for detailed theory
- Qtc < 0.4? Box is too large. Try smaller volume.
- Qtc > 1.0? Box is too small. Try larger volume.
- Aim for 0.6-0.8 for good music response

## Tips

✓ Start with the example (default values) to understand output
✓ Run one cell at a time, not "Run All"
✓ After changing specs, run from Section 3 onward (don't re-run setup)
✓ Take notes on which design you prefer
✓ Compare sealed vs. ported results side by side
✓ Use REFERENCE_CARD.py for quick lookup tables
✓ Read ACOUSTIC_GUIDE.md when you have questions about theory

## Next Steps After Design

Once you've chosen a design:

1. **Document it** in design_template.py
2. **Calculate enclosure dimensions** from box volume
3. **Plan construction** (materials, bracing, damping)
4. **Order parts** (drivers, components, materials)
5. **Build and test**

---

**Happy designing!** 🎙️

For theory questions, see ACOUSTIC_GUIDE.md
For command-line tool, run acoustic_calculator.py
