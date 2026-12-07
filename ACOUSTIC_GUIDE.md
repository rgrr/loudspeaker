# Loudspeaker Acoustic Calculations Guide

## Overview
The `acoustic_calculator.py` script provides tools for designing and analyzing bookshelf speakers using Thiele-Small parameters and acoustic theory.

## Key Concepts

### Thiele-Small Parameters
These are the fundamental driver specifications needed for acoustic design:

- **fs (Resonant Frequency)**: The natural resonance frequency of the driver in free air (Hz)
  - Typical woofers: 20-100 Hz
  - Affects enclosure volume selection

- **Qts (Total Q)**: Combined quality factor - measures damping
  - Qts = Qms × Qes / (Qms + Qes)
  - Lower Qts (< 0.4) = well-damped, tight bass
  - Higher Qts (> 0.5) = peakier response, boomier bass

- **Vas (Acoustic Compliance Volume)**: Equivalent acoustic volume
  - The air volume that has the same compliance as the driver's suspension
  - Larger Vas = deeper bass potential, needs larger box
  - Measured in liters

- **Xmax (Maximum Excursion)**: How far the cone can move safely (mm)
  - Affects SPL capability and distortion limits

- **Sd (Effective Piston Area)**: Working area of the cone (cm²)
  - Larger area = higher SPL capability

## Enclosure Design

### Sealed Box (Infinite Baffle)
- **Advantages**: Smaller volume, accurate bass, no port resonance issues, cleaner transients
- **Disadvantages**: Less sensitivity (needs more power), less bass extension

**Key Parameters:**
- **Vb**: Box volume in liters
- **α (alpha)**: Compliance ratio = Vas / Vb
  - Lower α = stiffer box, higher system Q
  - Higher α = more compliant, flatter response
- **Qtc**: System total Q with box
  - 0.6-0.7: Butterworth (neutral, good transient response)
  - 0.8-1.0: Chebyshev (more output, peakier)
  - < 0.5: Overdamped (slower response)

**Design Recommendation:**
For neutral response: aim for **Qtc ≈ 0.7** (Bessel) or **0.6** (Butterworth)

Formula: Qtc = √(Qts² + (1+α)/(α))

### Ported Box (Bass Reflex)
- **Advantages**: Increased sensitivity, better bass extension, louder
- **Disadvantages**: Larger box, potential port resonance issues, slower transients

**Key Parameters:**
- **Fp (Port Tuning Frequency)**: Resonance of the port/box system (Hz)
  - Affects bass extension
  - Typical range: 0.4 to 1.2 × fs
- **h ratio**: Fp / fs
  - h < 0.5: Deep bass (large box)
  - h ≈ 0.6-0.8: Standard design
  - h > 1.0: Smaller box, more compact

## Port Design

The calculator determines port dimensions using the **Helmholtz resonator equation**:

f = (c / 2π) × √(A / (V × L))

Where:
- **f**: Resonance frequency (Hz)
- **c**: Speed of sound (~343 m/s at 20°C)
- **A**: Cross-sectional area of port (cm²)
- **V**: Box volume (cm³)
- **L**: Port length (cm)

**Practical Considerations:**
- **Port diameter**: 50-150 mm typical for bookshelf speakers
- **Length correction**: Add ~1.7 × diameter for end correction effects
- **Port velocity**: Keep < 20 m/s to avoid turbulence noise

## Crossover Design

A crossover splits frequencies between drivers:

### First-Order (6 dB/octave)
- **Inductor (L)** in series with woofer blocks highs
- **Formula**: L = Z / (2π × fc)
- Simple, minimal phase shift
- Less steep roll-off

### Second-Order (12 dB/octave)
- Steeper roll-off, better driver isolation
- Uses L and C components

Where:
- **Z**: Driver impedance (Ohms)
- **fc**: Crossover frequency (Hz)
- Component values in mH and μF

## System Performance

### SPL (Sound Pressure Level)
- Measured in dB (logarithmic scale)
- Reference: 20 μPa (threshold of hearing)
- 90 dB: Loud conversation
- 100 dB: Symphonic music (peaks)
- 110 dB: Loud rock concert

**Formula**: SPL = 94 dB + 20×log10(Watts) at 1 meter
(Approximate for typical drivers)

## Example Usage

### Modifying the Calculator

Edit the `woofer` specifications in the `main()` function:

```python
woofer = DriverSpecs(
    fs=45.0,        # Your driver's resonant frequency
    Qts=0.35,       # Driver's total Q
    Vas=22.0,       # Vas in liters
    Xmax=5.0,       # Maximum safe excursion
    Sd=130.0,       # Effective piston area
    Re=6.0,         # DC resistance
    Le=0.8,         # Voice coil inductance
    Z_nom=8.0       # Nominal impedance
)
```

Then run:
```bash
python acoustic_calculator.py
```

### Finding Driver Specs

Manufacturer spec sheets provide:
- fs, Qts, Vas
- Sometimes Qms, Qes (optional - Qts is what you need)
- Xmax, Sd, Re, impedance curves

## Design Workflow

1. **Choose your driver** - Get the Thiele-Small parameters
2. **Decide enclosure type** - Sealed or ported?
3. **Calculate box volume** - What size are you comfortable building?
4. **Calculate port parameters** (if ported) - Tuning frequency and dimensions
5. **Design crossover** - What's your crossover frequency?
6. **Estimate SPL** - Will it be loud enough?

## References

### Sealed Box Alignment
- **Butterworth (QB3)**: Qtc = 0.6 (neutral, smooth)
- **Bessel (B2)**: Qtc = 0.7 (slight peak, good transients)
- **Chebyshev**: Qtc > 0.8 (peaky, more output)

### Ported Box Alignment
- **Vb/Vas < 1.0**: Large, deep bass (harder to build)
- **Vb/Vas = 1.0-1.5**: Standard design
- **Vb/Vas > 2.0**: Compact, less bass extension

## Next Steps

1. **Gather your driver specs** from the manufacturer's datasheet
2. **Update the calculator** with your actual parameters
3. **Experiment** with different box volumes
4. **Choose design** that best matches your goals
5. **Build mockup** to verify calculations match reality

---

**Note**: These calculations are based on linear acoustics theory. Real-world performance depends on:
- Cabinet construction quality and damping
- Driver mounting
- Room acoustics
- Listening position
- Measurement frequency response vs. calculated
