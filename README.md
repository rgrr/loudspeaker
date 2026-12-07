# Loudspeaker Acoustic Calculations - Project Setup

## What You Have

I've created a complete acoustic calculation toolkit for your bookshelf speaker project:

### Files Created

1. **[acoustic_calculator.py](acoustic_calculator.py)**
   - Main calculation engine
   - Classes for enclosure design, crossover calculation, system analysis
   - Ready-to-run example with typical 6.5" woofer specs
   - Run with: `python acoustic_calculator.py`

2. **[ACOUSTIC_GUIDE.md](ACOUSTIC_GUIDE.md)**
   - Complete reference guide for all acoustic concepts
   - Thiele-Small parameters explained
   - Sealed vs. ported box theory
   - Crossover design formulas
   - Design workflow and best practices

3. **[design_template.py](design_template.py)**
   - Organized template for YOUR specific design
   - Easy-to-fill sections for driver specs
   - Enclosure planning, build checklist
   - Performance targets

4. **[QUICK_START.py](QUICK_START.py)**
   - Step-by-step guide with worked examples
   - How to gather specifications
   - Interpretation of results
   - Troubleshooting tips

## Key Calculations Included

### Enclosure Analysis
- **Sealed box** design with Qtc calculation
- **Ported box** design with tuning frequency
- Port dimensions from Helmholtz equation
- Box compliance and system resonance

### Crossover Design
- First-order crossover (6 dB/octave)
- Second-order crossover (12 dB/octave)
- Component values (inductors, capacitors)
- For any impedance and crossover frequency

### Performance Estimation
- Maximum SPL calculation
- Frequency response estimate
- System Q factors
- Enclosure alignment classification

## How to Use

### Quick Start (5 minutes)
```bash
# Run the example calculation with default specs
python acoustic_calculator.py
```

This shows you what a typical bookshelf speaker design looks like.

### For Your Own Design

1. **Get your driver's datasheet** - Find specifications for:
   - fs (resonant frequency)
   - Qts (quality factor)
   - Vas (compliance volume)

2. **Edit acoustic_calculator.py** - Replace the example `DriverSpecs` in the `main()` function

3. **Run and experiment** - Try different box volumes and see the effect

4. **Use design_template.py** - Document your design choices

## Example Output Explained

```
SEALED BOX (15 Liter):
  Vb = 15.000           ← Your box volume
  alpha = 1.467         ← Vas/Vb ratio (1.467 is typical)
  Qtc = 0.491           ← System Q (0.6 is Butterworth neutral)
  fc = 70.675 Hz        ← System resonance frequency
  sealed_type = Butterworth - neutral
```

**Interpretation:**
- Qtc = 0.491 is a bit low (slightly overdamped)
- Try a smaller box (12L) to increase Qtc toward 0.6-0.7
- fc = 70.6 Hz is where bass response peaks
- -3dB point will be below this frequency

## Next Steps

1. **Find your drivers** - Choose woofer and tweeter specs
2. **Calculate sealed vs. ported** - Run acoustic_calculator.py for each
3. **Choose design** - Sealed if you prefer accuracy, ported for SPL
4. **Calculate enclosure dimensions** - Use the calculated volume
5. **Design crossover** - Use crossover calculation at your chosen frequency

## Questions About the Math?

All formulas and concepts are explained in [ACOUSTIC_GUIDE.md](ACOUSTIC_GUIDE.md):
- Thiele-Small theory
- Sealed box alignment (Butterworth, Bessel, Chebyshev)
- Ported box tuning
- Port dimensions (Helmholtz equation)
- Crossover design

## Tips for Accuracy

✓ **Driver specs** - Use manufacturer datasheet (not eBay description)
✓ **Measurement** - Real-world response will differ from calculation
✓ **Cabinet damping** - Critical! Use acoustic foam or fiberglass
✓ **Quality components** - Decent crossover components make a difference
✓ **Tight construction** - Stiff enclosure = less panel vibration

## Common First Design

For a typical 2-way bookshelf speaker:

**Woofer:** 6.5" midrange (Dayton, Seas, etc.)
- fs = 40-50 Hz
- Vas = 18-25 liters
- Impedance = 8 Ohms

**Tweeter:** 1" dome tweeter
- 8 Ohm nominal impedance
- fs ≈ 1-2 kHz

**Enclosure:** 15-20 liter sealed box
- Enclosure dimensions: ~180×280×150 mm
- Lined with 50mm acoustic foam

**Crossover:** 2nd order at 2.5 kHz
- Both drivers 8 Ohm
- Simple and effective

**Expected Performance:**
- Frequency response: 50 Hz - 20 kHz
- Sensitivity: ~86-88 dB @ 1W/1m
- Power: 20-50W for bookshelf use
- SPL: 100-110 dB at normal listening distance

---

**Ready to get started?** 

1. Run `python acoustic_calculator.py` to see example output
2. Read `QUICK_START.py` for step-by-step guide
3. Find your driver specs and modify the calculator
4. Document your design in `design_template.py`

Good luck with your build! 🔊
