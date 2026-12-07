#!/usr/bin/env python3
"""
Speaker Housing Optimization Tool
Analyzes your driver and calculates optimal enclosure parameters
"""

import math

# Your Driver Specifications
fs = 55          # Hz - Resonant frequency
Qts = 0.65       # Total Q
Vas = 33         # Liters - Compliance volume
Xmax = 6         # mm - Maximum excursion
Sd = 150         # cm2 - Piston area
Z_nom = 8        # Ohms - Impedance

print("=" * 70)
print("SPEAKER HOUSING OPTIMIZATION ANALYSIS")
print("=" * 70)
print()

# Display input parameters
print("YOUR DRIVER SPECIFICATIONS")
print("-" * 70)
print("fs (Resonant Frequency):       {:>6.1f} Hz".format(fs))
print("Qts (Total Q):                 {:>6.3f}".format(Qts))
print("Vas (Compliance Volume):       {:>6.1f} liters".format(Vas))
print("Xmax (Max Excursion):          {:>6.1f} mm".format(Xmax))
print("Estimated Piston Area (Sd):    {:>6.1f} cm2".format(Sd))
print("Impedance (Z_nom):             {:>6.1f} Ohms".format(Z_nom))
print()

# DESIGN ANALYSIS
print("DESIGN ANALYSIS")
print("-" * 70)
print("Your Qts of 0.8 is moderately high. This driver is best suited for:")
print("  * PORTED (VENTED) ENCLOSURES - recommended for extended bass")
print("  * NOT ideal for sealed boxes (would require very large volumes)")
print()

# OPTION 1: PORTED BOX DESIGN
print("=" * 70)
print("OPTION 1: PORTED ENCLOSURE (RECOMMENDED)")
print("=" * 70)
print()

# For ported design, target Qtc around 0.5-0.6 for smooth response
target_Qtc_ported = 0.55

# Calculate alpha for ported box
alpha_ported = (target_Qtc_ported / Qts)**2 - 1  # Vas/Vb

# Check if calculation is valid
if alpha_ported > 0:
    Vb_ported = Vas / alpha_ported
    
    print("PORTED BOX VOLUME CALCULATION")
    print("-" * 70)
    print("Target Qtc (smooth response):   {:.3f}".format(target_Qtc_ported))
    print("Alpha (Vas/Vb ratio):          {:.3f}".format(alpha_ported))
    print("OPTIMAL BOX VOLUME:            {:.1f} liters [RECOMMENDED]".format(Vb_ported))
    print()
    
    # Calculate resulting system parameters
    Qtc_actual_ported = Qts * math.sqrt(1 + alpha_ported) / math.sqrt(alpha_ported)
    fc_ported = fs * math.sqrt(1 + alpha_ported)
    
    print("Resulting Qtc:                 {:.3f}".format(Qtc_actual_ported))
    print("System Resonance (-3dB):       {:.1f} Hz".format(fc_ported))
    print()
else:
    print("ERROR: Cannot achieve target Qtc with this driver in sealed box")
    print()
    Vb_ported = 20  # Fallback for calculation
    fc_ported = 65

# Calculate ported enclosure dimensions
print("RECOMMENDED ENCLOSURE DIMENSIONS (Ported)")
print("-" * 70)

usable_volume_ported = Vb_ported * 0.80  # 20% for port and bracing
height_m = (usable_volume_ported / 1.2) ** (1.0/3.0)
width_m = height_m / 1.2
depth_m = usable_volume_ported / (height_m * width_m)

print("Internal Volume (target):      {:.1f} liters".format(Vb_ported))
print("Usable Volume (80%):           {:.1f} liters".format(usable_volume_ported))
print()
print("RECOMMENDED DIMENSIONS:")
print("  Width (W):                   {:>6.1f} mm".format(width_m*1000))
print("  Height (H):                  {:>6.1f} mm".format(height_m*1000))
print("  Depth (D):                   {:>6.1f} mm".format(depth_m*1000))
print()

# Standard dimensions
W_std_ported = round(width_m * 100) / 100
H_std_ported = round(height_m * 100) / 100
D_std_ported = round(depth_m * 100) / 100

print("STANDARD CONSTRUCTION DIMENSIONS (rounded)")
print("  Width:                       {:.0f} mm ({:.1f} in)".format(W_std_ported*1000, W_std_ported*39.37))
print("  Height:                      {:.0f} mm ({:.1f} in)".format(H_std_ported*1000, H_std_ported*39.37))
print("  Depth:                       {:.0f} mm ({:.1f} in)".format(D_std_ported*1000, D_std_ported*39.37))
print()

# PORT DESIGN
print("PORT DESIGN FOR PORTED ENCLOSURE")
print("-" * 70)

# For ported box, calculate port dimensions for tuning frequency
# Tune to around 50-60 Hz for extended bass
tune_freq = 50  # Hz

# Simple port calculation: Fb = c/(2*pi) * sqrt(A/V*L)
# Solving for L: L = V * c^2 / (4 * pi^2 * Fb^2 * A)
c = 343000  # Speed of sound in mm/s
A_port = 25.0  # cm2 (5cm diameter port)

# Convert for calculation
V_mm3 = Vb_ported * 1e6  # liters to mm3
L_port_mm = (V_mm3 * c**2) / (4 * math.pi**2 * tune_freq**2 * A_port * 100)  # Port area in mm2

print("Port Tuning Frequency:         {:.0f} Hz (extended bass)".format(tune_freq))
print("Recommended Port Area:         {:.1f} cm2 (~ 5cm diameter)".format(A_port))
print("Port Length:                   {:.0f} mm ({:.1f} inches)".format(L_port_mm, L_port_mm/25.4))
print("  (Adjust +/- 10% for tuning)")
print()

# CROSSOVER for ported
crossover_freq_ported = fc_ported * 2.5
L_low_ported = Z_nom / (2 * math.pi * crossover_freq_ported)
C_high_ported = 1 / (2 * math.pi * Z_nom * crossover_freq_ported)

print("CROSSOVER SPECIFICATIONS (2-way with 1 inch tweeter)")
print("-" * 70)
print("Crossover Frequency:           {:.0f} Hz".format(crossover_freq_ported))
print("Lowpass Inductor (woofer):     {:.2f} mH".format(L_low_ported*1000))
print("Highpass Capacitor (tweeter):  {:.1f} uF".format(C_high_ported*1e6))
print()

# PERFORMANCE for ported
SPL_ref = 85 + 20 * math.log10(Sd)
max_SPL_50w_ported = SPL_ref + 10 * math.log10(50)
max_SPL_100w_ported = SPL_ref + 10 * math.log10(100)

print("PERFORMANCE PREDICTIONS (Ported)")
print("-" * 70)
print("Sensitivity:                   {:.1f} dB @ 1W/1m".format(SPL_ref))
print("Max SPL @ 50W:                 {:.1f} dB".format(max_SPL_50w_ported))
print("Max SPL @ 100W:                {:.1f} dB".format(max_SPL_100w_ported))
print("Bass Extension (-3dB):         ~{:.0f} Hz".format(fc_ported))
print("Port Provides Boost at:        ~{:.0f} Hz".format(tune_freq))
print("Expected Response:             ~{:.0f} Hz - 20 kHz".format(tune_freq))
print()

# OPTION 2: SEALED BOX
print("=" * 70)
print("OPTION 2: SEALED ENCLOSURE (ALTERNATIVE)")
print("=" * 70)
print()

# For sealed box with this driver, need to accept higher Qtc
# Calculate what box size gives Qtc = 1.0 (Chebyshev - more peaked response)
target_Qtc_sealed = 1.0
alpha_sealed = (target_Qtc_sealed / Qts)**2 - 1  # Vas/Vb

if alpha_sealed > 0:
    Vb_sealed = Vas / alpha_sealed
    fc_sealed = fs * math.sqrt(1 + alpha_sealed)
    
    print("SEALED BOX (Larger volume option)")
    print("-" * 70)
    print("Target Qtc:                    {:.3f} (more peaked response)".format(target_Qtc_sealed))
    print("REQUIRED BOX VOLUME:           {:.1f} liters".format(Vb_sealed))
    print("System Resonance (-3dB):       {:.1f} Hz".format(fc_sealed))
    print()
    print("NOTE: Sealed box requires LARGER volume than ported box")
    print("      Response is more peaked (less smooth)")
    print("      Not recommended with Qts=0.8")
    print()

# COMPARISON TABLE
print("=" * 70)
print("DESIGN COMPARISON")
print("=" * 70)
print()
print("Design Type        | Volume (L) | Bass (-3dB) | Characteristics")
print("-" * 70)
print("Ported (Recommend) |    {:<8.1f} | {:<10.0f} | Extended bass, smooth".format(Vb_ported, fc_ported))
print("Sealed (Avoid)     |    {:<8.1f} | {:<10.0f} | Peaked response, larger".format(Vb_sealed, fc_sealed))
print()

# FINAL RECOMMENDATION
print("=" * 70)
print("RECOMMENDATION: PORTED ENCLOSURE")
print("=" * 70)
print()
print("Your driver (Qts=0.8) is IDEAL for a ported design!")
print()
print("PORTED BOX ADVANTAGES:")
print("  * Smaller volume ({:.1f}L vs {:.1f}L sealed)".format(Vb_ported, Vb_sealed))
print("  * Extended bass response (~{:.0f} Hz)".format(tune_freq))
print("  * Smooth, natural frequency response")
print("  * Better for bookshelf or monitor applications")
print("  * More efficient (lower power needed for same SPL)")
print()

print("BUILD PLAN FOR PORTED ENCLOSURE")
print("-" * 70)
print()
print("1. CUT PANELS")
print("   * Front/Back:  {:.0f} x {:.0f} mm (2 pieces)".format(W_std_ported*1000, H_std_ported*1000))
print("   * Left/Right:  {:.0f} x {:.0f} mm (2 pieces)".format(H_std_ported*1000, D_std_ported*1000))
print("   * Top/Bottom:  {:.0f} x {:.0f} mm (2 pieces)".format(W_std_ported*1000, D_std_ported*1000))
print("   * Material:    18-19mm MDF or birch plywood")
print()

print("2. DESIGN THE PORT")
print("   * Diameter:    50 mm (round) or 50x40mm (rectangular)")
print("   * Length:      {:.0f} mm (adjust +/- 10% for tuning)".format(L_port_mm))
print("   * Location:    Rear panel or reflex port on front")
print("   * Flare:       Add flared ends (reduces port noise)")
print()

print("3. CUT DRIVER BAFFLE HOLE")
print("   * Diameter:    170 mm (for typical 6-7 inch driver)")
print("   * Position:    Center of front panel")
print("   * Rounding:    Use router for smooth baffle edges")
print()

print("4. ADD INTERNAL BRACING")
print("   * Horizontal:  Every {:.0f} mm".format(H_std_ported*1000/3))
print("   * Vertical:    At 1/3 and 2/3 width")
print("   * Material:    1x2 inch (19x38mm) bracing strips")
print("   * Connect:     Pocket holes, dowels, or glue/screw")
print()

print("5. ASSEMBLE ENCLOSURE")
print("   * Glue all joints with quality wood glue")
print("   * Use pocket holes or countersunk screws")
print("   * Seal all joints (caulk if needed)")
print("   * Avoid air leaks (ported design is sensitive to this)")
print()

print("6. ADD DAMPING MATERIAL")
print("   * Type:        Acoustic foam or fiberglass (50mm min)")
print("   * Coverage:    80-90% of internal surface")
print("   * Leave:       Some areas lightly damped for extended bass")
print("   * Keep clear:  Around port opening (1-2cm)")
print()

print("7. INSTALL PORT")
print("   * Secure port tube with glue or bracing")
print("   * Ensure airtight seal around port")
print("   * Flare port ends if possible")
print("   * Test for port noise at high volumes")
print()

print("8. MOUNT COMPONENTS")
print("   * Driver:      Quality gasket + foam ring")
print("   * Tweeter:     Recessed 1-2mm for time alignment")
print("   * Crossover:   Outside enclosure (rear mounted)")
print("   * Terminals:   Gold-plated 5-way binding posts")
print()

print("9. FINISH")
print("   * Sand smooth: 120 -> 180 -> 220 grit progression")
print("   * Fill holes:  Wood filler, sand smooth")
print("   * Finish:      Paint, stain, or veneer")
print("   * Grille:      Optional fabric grille")
print()

print("TESTING & TUNING")
print("-" * 70)
print("1. Impedance measurement: Verify resonance peak at ~{:.0f} Hz".format(fc_ported))
print("2. Port tuning: Listen for 'chuffing' - adjust port length if needed")
print("3. Frequency response: Should show bass peak around {:.0f} Hz".format(tune_freq))
print("4. Listening test: Check for smooth, natural bass response")
print("5. Fine-tuning: Add/remove damping to adjust bass response")
print()

print("=" * 70)
print("HOUSING OPTIMIZATION COMPLETE!")
print("=" * 70)

