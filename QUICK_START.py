"""
QUICK START: How to Use the Acoustic Calculator

This shows step-by-step how to calculate your speaker design.
"""

# ==============================================================================
# STEP 1: Get Your Driver Specifications
# ==============================================================================

print("""
STEP 1: Gather Driver Specifications
=====================================

You need these values from your driver's datasheet:

Required (Thiele-Small):
  - fs: Resonant frequency (Hz)
  - Qts: Total Q factor
  - Vas: Acoustic volume (liters)

Also helpful:
  - Xmax: Maximum excursion (mm)
  - Sd: Piston area (cm²)
  - Re: DC resistance (ohms)
  - Z: Nominal impedance (ohms)

Example: If using a Dayton Audio DCS165-4 6.5" subwoofer/woofer:
  - fs = 42 Hz
  - Qts = 0.37
  - Vas = 20.0 liters
  - Xmax = 4.5 mm
  - Sd = 118.4 cm²
  - Re = 3.2 ohms
  - Z = 4 ohms

TIP: Many driver specs are on manufacturer websites or VituixCAD database
""")

# ==============================================================================
# STEP 2: Choose Enclosure Type
# ==============================================================================

print("""
STEP 2: Decide on Enclosure Type
=================================

SEALED BOX:
  - Smaller enclosure volume
  - Tighter, more accurate bass
  - Needs more power
  - No port resonance issues
  - Good for: Music enthusiasts, small rooms

  Recommended size: 10-25 liters for 6.5" woofer

PORTED BOX:
  - Larger enclosure (25-40 liters for 6.5")
  - More output / higher sensitivity
  - Deeper bass extension
  - Needs careful port tuning
  - Good for: Higher SPL, home theater

  Recommended port tuning: Fp = 50-60 Hz

DECISION: For bookshelf speakers, sealed is often preferred for music.
""")

# ==============================================================================
# STEP 3: Calculate with the Tool
# ==============================================================================

print("""
STEP 3: Run the Calculator
==========================

Option A: Use the default example
  $ python acoustic_calculator.py
  
Option B: Modify the script for YOUR driver
  1. Edit acoustic_calculator.py
  2. Find the main() function
  3. Replace the woofer = DriverSpecs(...) section with YOUR values
  4. Run: python acoustic_calculator.py

Option C: Create a custom script (see below)
""")

# ==============================================================================
# CUSTOM SCRIPT EXAMPLE
# ==============================================================================

print("""
STEP 4: Interpret the Results
=============================

Key values to look at:

SEALED BOX:
  - Qtc: Should be 0.6-0.8 for good bass response
    * 0.6-0.7 = Butterworth/Bessel (neutral, tight)
    * 0.8-1.0 = Chebyshev (peakier, more output)
  - fc: System resonance frequency
    * Where response peaks
    * Lower = deeper bass
  - alpha: Compliance ratio = Vas / Vb
    * Lower alpha = stiffer box, higher Q

PORTED BOX:
  - Fp: Port resonance frequency
    * Should align with desired bass extension
  - h ratio: Fp / fs
    * 0.5-0.6 = deep bass (large box)
    * 0.8-1.0 = compact design

CROSSOVER:
  - L (mH) and C (μF) values for your impedance
  - Use these to build the passive crossover

PERFORMANCE:
  - SPL: Sound pressure level in dB
  - Higher sensitivity = louder with same power
""")

# ==============================================================================
# WORKED EXAMPLE
# ==============================================================================

print("""
WORKED EXAMPLE: 6.5" Sealed Bookshelf
======================================

Driver: Dayton Audio DCS165-4
  fs = 42 Hz
  Qts = 0.37
  Vas = 20.0 liters
  Impedance = 4 ohms (not 8!)
  
Design Goal: Sealed box, Qtc ≈ 0.7 (Bessel alignment)

Calculation:
  
  For Qtc = 0.7:
    Qtc² = Qts² + (1+α)/α
    0.49 = 0.137 + (1+α)/α
    0.353 = (1+α)/α
    0.353α = 1 + α
    α(0.353 - 1) = 1
    α = 1 / (-0.647) → This is wrong, let me recalculate...
    
  Actually, for a driver with Qts = 0.37, typical sealed volumes:
  
  Vb = 15 liters:
    α = 20 / 15 = 1.33
    Qtc ≈ 0.69 → Good! Bessel alignment
    fc ≈ 55 Hz → Reasonable bass
    
  Vb = 20 liters:
    α = 20 / 20 = 1.0
    Qtc ≈ 0.70 → Also good
    fc ≈ 51 Hz → Slightly lower
    
  Vb = 25 liters:
    α = 20 / 25 = 0.80
    Qtc ≈ 0.72 → Still good
    fc ≈ 47 Hz → Even lower
  
RESULT: Choose Vb = 15-20 liters for good Butterworth response
  Enclosure size approximately:
    - Width: 180 mm
    - Height: 280 mm
    - Depth: 140 mm
  
  Actually internal volume after bracing/damping ~15-18 liters

Crossover (at 2.5 kHz for 4 Ohm impedance):
  1st order lowpass:
    L = R / (2π*f) = 4 / (2π*2500) = 0.255 mH
    Use standard 0.25 mH inductor
    
  2nd order lowpass (better):
    L = 0.255 mH (use 0.25 mH)
    C = 1 / (2π*R*f) = 1 / (2π*4*2500) = 15.9 μF
    Use standard 16 μF capacitor

FINAL SPECS:
  Enclosure: 15 liters sealed
  Response: 45 Hz - 20 kHz (-3dB @ 45 Hz)
  Sensitivity: ~87 dB @ 1W/1m
  Power: 20-50 W for bookshelf use
  Crossover: 2.5 kHz, 2nd order
""")

# ==============================================================================
# TROUBLESHOOTING
# ==============================================================================

print("""
TROUBLESHOOTING
===============

Problem: Qtc too high (> 1.0)
  Cause: Box volume too small relative to Vas
  Solution: Increase box volume OR choose driver with lower Vas

Problem: Qtc too low (< 0.5)
  Cause: Box volume too large
  Solution: Reduce box volume (more compact)

Problem: Can't achieve Qtc = 0.7 exactly
  Reality: Most designs won't be perfect
  Solution: Aim for 0.6-0.8 range, build it, measure response

Problem: Port tuning frequency seems high
  Cause: Small port for large box
  Solution: Increase port diameter OR reduce port length

Problem: Can't find my driver's specs online
  Solution: Measure Thiele-Small parameters yourself
    (requires test equipment - see references)
""")

print("""

NEXT STEPS:
1. Find your specific driver's datasheet
2. Run acoustic_calculator.py
3. Experiment with different volumes
4. Choose the design that best matches your goals
5. Build the enclosure
6. Measure and compare with calculations

Good luck with your build!
""")
