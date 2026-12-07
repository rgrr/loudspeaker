# Housing Optimizer - Interactive Jupyter Notebook Guide

## Overview

The **housing_optimizer.ipynb** notebook provides a complete, flexible design tool for optimizing your speaker enclosure. It includes:

- Driver specification input
- Enclosure type selection (Ported or Sealed)
- Volume and dimension calculations
- Port design for ported boxes
- Crossover network calculations
- Professional visual output (4 engineering drawings)
- Performance summary

## How to Use

### 1. Open the Notebook
```
notebooks/housing_optimizer.ipynb
```

### 2. Step-by-Step Workflow

**Step 1-2:** Define your driver specs and select enclosure type
- Change `fs`, `Qts`, `Vas`, `Xmax` values to match your driver
- Choose between `ported` (recommended) or `sealed`

**Step 3-4:** Calculate optimal volume and dimensions
- Results show box volume and dimensions
- Adjust aspect ratios to fit your room/space

**Step 5:** Port design (ported boxes only)
- Automatic calculation of port diameter and length
- Adjust `port_tune_freq` for different bass characteristics

**Step 6:** Crossover component values
- Automatic calculation for 2-way system
- Adjust `Z_nom` if using 4-ohm drivers

**Steps 7-10:** Visual drawings (all to scale)
- **Front View:** Shows driver and tweeter placement, binding posts
- **Side View:** Shows internal bracing and damping layout
- **Top View:** Shows bracing grid and component layout
- **3D Perspective:** Visual representation of final enclosure

**Step 11:** Performance summary
- Bass extension frequency
- Sensitivity in dB
- Maximum SPL calculations

## Customization Options

### Enclosure Type
```python
box_type = 'ported'  # or 'sealed'
```

**Ported (Recommended for Qts < 0.7)**
- Smaller volume
- Extended bass response
- More efficient
- Requires port tuning

**Sealed**
- Larger volume needed
- Accurate bass response
- Less efficient
- Easier construction

### Aspect Ratios (Step 4)
Modify to match your space:
```python
aspect_w = 1.0   # Width ratio
aspect_h = 1.4   # Height ratio (taller = bookshelf style)
aspect_d = 1.0   # Depth ratio
```

### Port Tuning (Step 5)
For ported designs, adjust tuning frequency:
```python
port_tune_freq = 50  # Hz (lower = deeper bass, larger port)
```

### Driver Parameters
Update in Step 1 to match your specifications:
- `fs`: Resonant frequency (Hz)
- `Qts`: Total Q factor
- `Vas`: Compliance volume (liters)
- `Xmax`: Maximum excursion (mm)
- `Sd`: Piston area (cm²)
- `Z_nom`: Impedance (Ohms)

## Understanding the Output

### Volume Calculation
```
Vb = Vas / alpha
where alpha = Vas/Vb = (Qtc/Qts)² - 1
```

For your driver (Qts=0.65, Vas=33L), sealed box:
- **Qtc=1.0:** ~24L (compact, slight bass bump)
- **Qtc=0.8:** ~64L (flatter, much larger)
- A vented box needs ~40-50L+ with this high Qts

### Port Length Formula
```
L = V·c² / (4π²·Fb²·A)
```
Where:
- V = volume in mm³
- c = speed of sound (343,000 mm/s)
- Fb = tuning frequency (Hz)
- A = port area (mm²)

### Bass Extension
```
fc = fs · √(1 + alpha)
```
System resonance frequency (-3dB point)

## Design Recommendations

### Construction
1. **Accuracy:** Keep volume within ±10% of target
2. **Bracing:** Add braces every 300-400mm to prevent panel resonance
3. **Damping:** Use 50-75mm acoustic foam/fiberglass on 80-90% of internal surfaces
4. **Sealing:** All joints must be airtight (especially for ported)
5. **Materials:** 18-19mm MDF or birch plywood

### Port Design (Ported Boxes)
- Port flares reduce port noise
- Avoid positioning port facing wall
- Leave 1-2cm clearance around port opening
- Adjust length ±10% based on listening tests

### Driver Placement
- Offset woofer vertically from center for better soundstage
- Round baffle edges to reduce diffraction
- Use quality foam gasket between driver and baffle

### Tweeter Placement
- Mount 1-2mm recessed from baffle for phase alignment
- Position high enough for head-level listening

## Advanced Tips

### Fine-Tuning Response
1. Measure actual impedance curve after construction
2. Verify system resonance matches predicted fc
3. For ported: Listen for excessive bass boost
   - If too much: increase damping or decrease port area
   - If too little: add sealed volume or increase port area

### Material Selection
- **Cabinet:** 18-19mm MDF (economical) or birch plywood (premium)
- **Bracing:** 1x2 inch (19x38mm) hardwood strips
- **Damping:** Rockwool, Owens Corning fiberglass, or acoustic foam
- **Finish:** Stain, paint, veneer, or fabric wrap

### Crossover Optimization
The calculated values are approximations. For better results:
- Use quality components (film caps, air-core inductors)
- Match component tolerances (±2% or better)
- Use first-order slopes (simple, effective)
- Adjust crossover frequency ±10% based on listening

## Common Questions

**Q: Should I use ported or sealed?**
A: With Qts=0.65, ported is strongly recommended. It gives better bass extension with smaller volume (20L vs 45L).

**Q: Can I change the volume after building?**
A: Sealed boxes: difficult. Ported boxes: change damping amount or port tuning to adjust response.

**Q: What if my room is small and 20L is still too large?**
A: Reduce dimensions proportionally (but keep aspect ratios the same) or choose sealed design for smaller volume.

**Q: How do I know if the port is properly tuned?**
A: Measure impedance curve. Should show peak at tuning frequency. Listen for excessive bass "boom" at low notes.

**Q: Can I use a different crossover frequency?**
A: Yes, adjust to 1.5x-3x fc. Lower frequency = less tweeter boost. Higher frequency = more tweeter protection.

## Resources

See also:
- [ACOUSTIC_GUIDE.md](./ACOUSTIC_GUIDE.md) - Theory and formulas
- [tools/housing_optimizer.py](../tools/housing_optimizer.py) - Command-line version
- [START.md](./START.md) - Project overview

## Technical Notes

- Calculations use Thiele-Small parameters
- Butterworth response assumed (flat, well-damped)
- Drawings are to scale but simplified
- Real-world performance may vary ±3dB due to room, placement, measurement method
- Speaker sensitivity estimates based on driver area only (not accounting for cabinet loading)
