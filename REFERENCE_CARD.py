"""
LOUDSPEAKER DESIGN QUICK REFERENCE CARD
========================================

Print this or keep it handy while designing.
"""

# ==============================================================================
# THIELE-SMALL PARAMETERS (What You Need from Datasheet)
# ==============================================================================

THIELE_SMALL = """
THIELE-SMALL PARAMETERS (What You Need from Datasheet)
=======================================================

REQUIRED (Minimum):
  fs   (Hz)      Resonant Frequency          Example: 42 Hz
  Qts  (unitless) Total Q Factor             Example: 0.37
  Vas  (liters)  Acoustic Compliance Volume  Example: 20 L
  
  With JUST these three, you can design an enclosure!

RECOMMENDED:
  Xmax  (mm)     Maximum Excursion           Example: 4.5 mm
  Sd    (cm²)    Piston Area                 Example: 118 cm²
  Z     (ohm)    Impedance                   Example: 4 or 8
  Re    (ohm)    DC Resistance               Example: 3.2
  
  These help refine sensitivity and crossover design
"""

print(THIELE_SMALL)

# ==============================================================================
# QUICK DESIGN DECISION TREE
# ==============================================================================

DESIGN_TREE = """
DESIGN DECISION TREE
====================

What's your priority?

OPTION 1: Accuracy & Speed (Music)
  -> Choose SEALED box
  -> Target: Qtc = 0.6-0.7
  -> Box size: 1.0-1.5 x Vas
  
OPTION 2: Bass Extension & SPL (Home Theater)
  -> Choose PORTED box
  -> Target: Fp = 0.5-0.7 x fs
  -> Box size: 1.5-2.5 x Vas
  
OPTION 3: Compact Size (Space Limited)
  -> Choose SEALED box (smaller)
  -> Accept higher Qtc (0.8-1.0)
  -> More peaky but tighter bass
"""

print(DESIGN_TREE)

# ==============================================================================
# ENCLOSURE SIZING QUICK TABLE
# ==============================================================================

SIZING = """
ENCLOSURE VOLUME SIZING
=======================

Sealed Box (Choose based on Vas):

If Vas = 15L  ->  Try Vb = 15-25L  (alpha = 1.0-1.7)
If Vas = 20L  ->  Try Vb = 20-30L  (alpha = 1.0-1.5)
If Vas = 25L  ->  Try Vb = 25-40L  (alpha = 1.0-1.6)
If Vas = 30L  ->  Try Vb = 30-50L  (alpha = 1.0-1.7)

Ported Box (Choose based on Vas and desired bass):

If Vas = 20L  ->  Try Vb = 25-50L  Fp = 40-60 Hz
If Vas = 25L  ->  Try Vb = 30-60L  Fp = 40-70 Hz
If Vas = 30L  ->  Try Vb = 40-80L  Fp = 40-80 Hz

Rule: alpha = 0.8-1.5 and h = 0.6-1.0 for good designs
      (where alpha = Vas/Vb and h = Fp/fs)
"""

print(SIZING)

# ==============================================================================
# ALIGNMENT GUIDE (For Sealed Box)
# ==============================================================================

ALIGNMENT = """
SEALED BOX ALIGNMENT GUIDE
===========================

Qtc Value  |  Name           |  Response      |  Best For
-----------|-----------------|----------------|----------
< 0.4      |  Overdamped     |  Very slow     |  Very low
0.6-0.7    |  Butterworth/   |  Neutral flat  |  Music
           |  Bessel         |  Good transient|
0.8-1.0    |  Chebyshev      |  Slight peak   |  SPL
> 1.0      |  Very peaky     |  Boomy bass    |  Avoid

RECOMMENDATION: Aim for Qtc = 0.65-0.75 (Bessel = 0.7)
"""

print(ALIGNMENT)

# ==============================================================================
# CROSSOVER QUICK TABLE
# ==============================================================================

CROSSOVER = """
CROSSOVER COMPONENT VALUES
===========================

To build a crossover, you need L (inductor) and C (capacitor)

FORMULAS (for your impedance Z ohms):

1st Order Lowpass (6 dB/oct):
  L = Z / (2*pi * fc)
  C = 1 / (2*pi * Z * fc)

2nd Order Lowpass (12 dB/oct):
  L = Z / (2*pi * fc)
  C = 1 / (2*pi * Z * fc)
  (Use both L and C, stacked)

EXAMPLE: 8 ohm driver, 2500 Hz crossover

1st order:
  L = 8 / (2*pi * 2500) = 0.509 mH -> Use 0.5 mH
  C = 1 / (2*pi * 8 * 2500) = 7.96 uF -> Use 8 uF

2nd order: Use same values but combine them

STANDARD CROSSOVER FREQUENCIES:
- Tweeter >= 2000-3000 Hz (depends on woofer size)
- Use 2500 Hz for 6.5" woofer
- Use 3500 Hz for 5" woofer
- Use 2000 Hz for 8" woofer
"""

print(CROSSOVER)

# ==============================================================================
# MEASUREMENT AND VERIFICATION
# ==============================================================================

VERIFY = """
HOW TO VERIFY YOUR DESIGN
==========================

BEFORE BUILDING:
  / Run acoustic_calculator.py with your specs
  / Check if Qtc is in good range (0.6-0.8)
  / See if box volume seems reasonable
  / Verify port dimensions make physical sense

AFTER BUILDING:
  / Listen to test signals (sweep tones)
  / Check for rattles or buzzes
  / Listen to reference music (know it well)
  / If you have a mic: Measure frequency response
    (compare bass response to prediction)

TUNING:
  X If too boomy -> Increase box volume or move port
  X If too thin -> Decrease box volume or tune port lower
  X If peak at crossover -> Adjust component values ±5%
"""

print(VERIFY)

# ==============================================================================
# TOOLS AND FILES YOU HAVE
# ==============================================================================

TOOLS = """
YOUR TOOLKIT
============

acoustic_calculator.py
  > Main tool. Run with: python acoustic_calculator.py
  > Calculates: Box volumes, Qtc, port dims, crossover values
  > Modify the DriverSpecs section for your driver

ACOUSTIC_GUIDE.md
  > Reference manual for all acoustic concepts
  > Explains Thiele-Small, sealed vs. ported, crossovers
  > Read when you don't understand a result

design_template.py
  > Template to organize YOUR specific design
  > Fill in your driver specs and choices
  > Track your build plan with checklists

QUICK_START.py
  > Step-by-step guide with examples
  > Worked example: 6.5" sealed bookshelf design
  > Troubleshooting tips

README.md
  > Overview and getting started guide
"""

print(TOOLS)

# ==============================================================================
# TYPICAL BOOKSHELF DESIGN
# ==============================================================================

TYPICAL = """
TYPICAL BOOKSHELF SPEAKER SPECS
================================

WOOFER:                TWEETER:
  6.5" midrange         1" dome tweeter
  fs ~= 42-50 Hz        Nominal 8 Ohm
  Qts ~= 0.35-0.40      fs ~= 1-2 kHz
  Vas ~= 18-25 L        Sensitivity ~= 90 dB
  8 Ohm impedance

ENCLOSURE:             PERFORMANCE:
  Type: Sealed          Response: 50 Hz - 20 kHz
  Volume: 15-20 L       Sensitivity: 86-88 dB @ 1W/1m
  Internal dims:        Power: 20-50 W
    180x280x150 mm      Max SPL: 100-110 dB
  Material: 18mm MDF
  Bracing: Yes
  Damping: 50mm foam

CROSSOVER:
  Type: 2nd order passive
  Frequency: 2.5 kHz
  Woofer: 0.5 mH + 8 uF
  Tweeter: 0.5 mH + 8 uF

COST ESTIMATE: $200-400 for quality drivers + supplies
TIME: 20-30 hours design + build + tuning
"""

print(TYPICAL)

# ==============================================================================
# NEXT STEPS
# ==============================================================================

NEXT_STEPS = """
YOUR ACTION PLAN:
═════════════════════════════════════════════════════════════════

1. FIND DRIVERS (This week)
   □ Decide: DIY from scratch or modify existing design?
   □ Choose woofer: Dayton, Seas, Scanspeak, Peerless?
   □ Get datasheet with fs, Qts, Vas
   □ Choose tweeter (1" dome typical)
   
2. CALCULATE DESIGN (This week)
   □ Run: python acoustic_calculator.py
   □ Modify specs for YOUR drivers
   □ Experiment with box volumes
   □ Calculate crossover component values
   
3. PLAN ENCLOSURE (This week)
   □ Decide: sealed or ported?
   □ Calculate internal dimensions
   □ Plan bracing layout
   □ List all materials and hardware
   
4. ORDER PARTS (Next week)
   □ Order drivers
   □ Order MDF and hardware
   □ Order crossover components
   □ Order binding posts and wire
   
5. BUILD (Following week)
   □ Cut and assemble enclosure
   □ Install drivers
   □ Build and install crossover
   □ Test and adjust
   
6. ENJOY! 🔊
   □ Break in speakers (20+ hours)
   □ Listen carefully
   □ Measure frequency response (if possible)
   □ Fine-tune crossover values if needed

═════════════════════════════════════════════════════════════════

Questions? See:
- ACOUSTIC_GUIDE.md for theory
- QUICK_START.py for examples
- acoustic_calculator.py source code for formulas
"""

print(NEXT_STEPS)

if __name__ == "__main__":
    print("\n" + "="*70)
    print("PRINT THIS FILE FOR A HANDY REFERENCE!")
    print("="*70)
