"""
YOUR LOUDSPEAKER DESIGN SPECIFICATIONS
========================================

This template helps you organize your bookshelf speaker design.
Fill in your specific values and run the acoustic_calculator.py with these parameters.
"""

# ==============================================================================
# SECTION 1: YOUR WOOFER SPECIFICATIONS
# ==============================================================================
# Source: Get these from your driver's manufacturer datasheet
# Example sources: Dayton, Seas, Scanspeak, Peerless, etc.

WOOFER_SPECS = {
    # Required Thiele-Small Parameters
    "fs": 45.0,          # Resonant frequency (Hz) - typically 25-100 Hz
    "Qts": 0.35,         # Total Q factor - typically 0.3-0.5 for woofers
    "Vas": 22.0,         # Acoustic compliance volume (liters)
    
    # Additional specs (affect design flexibility)
    "Qms": 5.5,          # Mechanical Q
    "Qes": 0.38,         # Electrical Q
    "Xmax": 5.0,         # Maximum excursion (mm)
    "Sd": 130.0,         # Effective piston area (cm²)
    
    # Electrical specs (needed for crossover)
    "Re": 6.0,           # DC resistance (ohms)
    "Le": 0.8,           # Voice coil inductance (mH)
    "Z_nom": 8.0,        # Nominal impedance (ohms) - usually 4, 6, or 8
}

# ==============================================================================
# SECTION 2: DESIGN CHOICES
# ==============================================================================

DESIGN_TYPE = "SEALED"  # Options: "SEALED" or "PORTED"

# For SEALED boxes:
SEALED_BOX_VOLUME = 15.0  # liters (experiment: 10-30L typical)

# For PORTED boxes:
PORTED_BOX_VOLUME = 30.0  # liters
PORT_TUNING_FREQ = 50.0   # Hz (typically 0.4-1.2 × fs)
PORT_DIAMETER = 50        # mm (typical: 50-100mm)

# ==============================================================================
# SECTION 3: TWEETER (if using 2-way design)
# ==============================================================================

TWEETER_SPECS = {
    "type": "1\" dome tweeter",
    "impedance": 8.0,      # ohms (usually 4 or 8)
    "fs": 1500.0,          # Hz (approximate)
    "sensitivity": 90.0,   # dB (approximate)
}

# ==============================================================================
# SECTION 4: CROSSOVER DESIGN
# ==============================================================================

CROSSOVER = {
    "type": "2-way passive",
    "woofer_highpass": 2500.0,   # Hz (crossover frequency)
    "tweeter_lowpass": 2500.0,   # Hz
    "woofer_impedance": 8.0,     # ohms
    "tweeter_impedance": 8.0,    # ohms
    "woofer_order": 2,           # 1st or 2nd order (6 or 12 dB/oct)
    "tweeter_order": 2,
}

# ==============================================================================
# SECTION 5: BUILD SPECIFICATIONS
# ==============================================================================

ENCLOSURE = {
    # Dimensions for a 15L sealed box (example)
    "type": "sealed",
    "volume_liters": 15.0,
    "approx_width": 200,       # mm
    "approx_height": 300,      # mm
    "approx_depth": 150,       # mm
    
    # Materials
    "material": "MDF 18mm",
    "bracing": "Yes",
    "damping": "Fiberglass 50mm",
    "port_type": "None (sealed)",
}

# ==============================================================================
# SECTION 6: PERFORMANCE TARGETS
# ==============================================================================

TARGETS = {
    "low_freq_response": "-3dB at ~60 Hz",    # Sealed box estimate
    "sensitivity": "~85 dB @ 1W/1m",           # Approximate
    "nominal_impedance": 8.0,
    "power_handling": "50-100 W (depends on amp)",
    "max_spl": "~104 dB (at 50W)",
}

# ==============================================================================
# SECTION 7: BUILD PLAN CHECKLIST
# ==============================================================================

BUILD_CHECKLIST = {
    "Phase 1: Design & Analysis": [
        "[ ] Confirm driver specifications from datasheet",
        "[ ] Run acoustic_calculator.py with your specs",
        "[ ] Decide: sealed vs. ported",
        "[ ] Calculate box volume and port dimensions",
        "[ ] Design/calculate crossover",
    ],
    
    "Phase 2: Parts & Materials": [
        "[ ] Order drivers (woofer, tweeter)",
        "[ ] Order MDF and hardware for enclosure",
        "[ ] Order crossover components (L, C, resistors)",
        "[ ] Order binding posts, terminals, connectors",
        "[ ] Order damping material (fiberglass/polyester)",
    ],
    
    "Phase 3: Construction": [
        "[ ] Cut enclosure panels",
        "[ ] Assemble and glue box",
        "[ ] Install bracing",
        "[ ] Install damping material",
        "[ ] Install woofer and tweeter",
        "[ ] Install crossover components",
        "[ ] Wire speakers to crossover to terminals",
    ],
    
    "Phase 4: Testing & Tuning": [
        "[ ] Verify no rattles or buzzes",
        "[ ] Listen to test signals",
        "[ ] Measure frequency response (if possible)",
        "[ ] Adjust crossover values if needed",
        "[ ] Burn-in test (20+ hours)",
    ],
}

# ==============================================================================
# NOTES & REFERENCES
# ==============================================================================

NOTES = """
Design Notes:
- Sealed box: Smaller, cleaner, needs more power. Good for music.
- Ported box: Larger, louder, more bass extension. Good for SPL.
- For bookshelf: Sealed 15-25L or ported 25-35L typical
- Crossover point: 2-3 kHz typical for 6.5" woofer + 1" tweeter
- Driver impedance: Most bookshelf use 8 Ohm. Confirm on datasheet.

Resources:
- Linkwitz: DIY Loudspeaker Design
- SoundLink: Speaker Design Tutorial
- Manufacturer spec sheets (Dayton, Seas, etc.)
- AVS Forum Speaker Design subforum

Tips:
1. Order drivers FIRST - build enclosure around actual driver dimensions
2. Cabinet damping is critical - don't skimp here
3. Tight construction minimizes panel vibration
4. Use quality crossover components (not cheap capacitors)
5. Measure response before and after - reality vs. theory
"""

# ==============================================================================
# HOW TO USE THIS FILE
# ==============================================================================

"""
1. Get your driver's datasheet (PDF) from the manufacturer
2. Fill in WOOFER_SPECS with actual values from the datasheet
3. Run: python acoustic_calculator.py
4. Adjust box volume and see how it affects:
   - System frequency response (Qtc, fc)
   - Port tuning (if ported)
   - Sensitivity
5. When happy with design, fill in ENCLOSURE dimensions
6. Use this as your build reference document
7. Track progress in BUILD_CHECKLIST
"""

if __name__ == "__main__":
    print("=" * 70)
    print("LOUDSPEAKER DESIGN TEMPLATE")
    print("=" * 70)
    print("\nEdit this file with YOUR specifications, then run:")
    print("  python acoustic_calculator.py")
    print("\nCheck ACOUSTIC_GUIDE.md for detailed explanations.")
    print("\n" + "=" * 70)
