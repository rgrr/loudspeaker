# Speaker Design Notebook - User Guide

The notebook [`notebooks/speaker_design.ipynb`](../notebooks/speaker_design.ipynb) designs a complete 2-way
bookshelf speaker: enclosure, construction drawings, a lumped-element simulation and a passive crossover.
All values are metric. Change inputs, then *Run All*.

## Workflow

### 1. Driver parameters
All driver data is entered here; later cells contain no driver-specific values.

Woofer, Thiele/Small (scalars):

| Variable | Meaning |
|---|---|
| `fs`, `Qts`, `Vas` | resonance (Hz), total Q, equivalent volume (L) |
| `Sd`, `Xmax`, `Z_nom` | piston area (cm²), linear excursion (mm, one way), nominal impedance (Ω) |
| `Re`, `Le_mH`, `Qms` | DC resistance (Ω), voice-coil inductance (mH), mechanical Q |
| `P_max` | rated power (W) |
| `Qes_sheet`, `Bl_sheet`, `Mms_sheet_g` | optional, only used for the consistency check |

Woofer, mechanical (`woofer` dict, mm): `frame`, `cutout`, `pcd` (hole circle), `holes`, `flange_t`, `depth`,
`magnet`, `magnet_h`, and `ac_offset` (acoustic centre behind the tweeter's, used for crossover timing).

Tweeter (`tweeter` dict): `fs`, `Qms`, `Qes`, `Re`, `Le_mH`, `spl` (dB @ 2.83 V / 1 m) and the dimensions
`cone` (dome), `frame`, `cutout`, `flange_t`, `depth`, `magnet`, `magnet_h`.

The defaults are placeholders (typical 13 cm woofer / generic 25 mm dome) - replace them with your datasheets.

### 2. Enclosure design
- `box_type = "sealed"` or `"vented"`, `Vb` = **net** volume the driver sees (L)
- vented only: `port_tune_freq` (Hz), `port_diameter` (mm)
- The printout shows EBP = fs/Qts (< 50 suits sealed, > 100 suits vented), Qtc, F3 and the response peak.
- The comparison plot shows this design against sealed 25/40/64 L and vented 50 L.

Sealed-box relations: α = Vas/Vb, Qtc = Qts·√(1+α), fc = fs·√(1+α), and for a target Qtc:
Vb = Vas / ((Qtc/Qts)² − 1).

### 3. Geometry & construction
- `aspect_w/h/d` set the internal proportions; `displacement` (default 10 %) reserves volume for bracing and drivers,
  so the box is sized to reach the net volume.
- `wall_t` / `baffle_t` (layout cell, default 19 / 25 mm) set panel thickness; external dimensions follow.
- Bracing (layout cell): `n_braces` window braces (`brace_t`, `brace_w`), a top-to-bottom dowel behind the woofer
  magnet (`dowel_d`, 0 = none) and a 45° chamfer on the back of the woofer cut-out (`woofer_chamfer`). Braces are placed
  automatically as close to evenly spaced as possible without crossing a driver cut-out or the port. The cell prints
  the bracing volume against the displacement allowance and the lowest panel resonances.
- The layout cell prints fit checks (tweeter below top panel, magnet clearance, port clearances).
- Drawings: third-angle projection (top view above, right side view to the right of the front view) and an
  isometric view. Dashed lines are hidden edges (driver baskets, magnets, port tube behind the panels), brown dashed
  lines the bracing. The construction sheet shows section A-A (horizontal, through the brace) and B-B (vertical,
  through the driver axes) with cut parts hatched; the specification sheet ends with a cut list.
- Driver dimensions (frame, cut-out, hole circle, depth, magnet) come from section 1.

### 4. Detailed simulation
Electrical (Re, Le) → mechanical (Mms, Cms, Rms, Bl) → acoustic (box compliance and losses, port, radiation).
Mms, Cms, Bl and Qes are **derived** from fs, Vas, Sd, Qts, Qms, Re, so the set is physically consistent; datasheet
values that deviate by more than 10 % are flagged.

Plots: SPL at 2.83 V / 1 m (infinite baffle and with the real baffle), impedance, excursion at 1/10/P_max W vs. Xmax,
maximum SPL (Xmax-, power- and port-speed-limited), group delay, effect of damping (`stuffing`).

How to read the summary:
- **Sensitivity** is given in half space (as on datasheets).
- **Baffle step**: below ≈ 115 / baffle width [m] Hz the bass drops up to 6 dB relative to the mids on a free-standing
  speaker - compensated in the crossover (`bsc_db`) or by placing the speaker near a wall.
- **Power to reach Xmax** is the practical bass limit of a small woofer.

### 5. Crossover
- Target: Linkwitz-Riley 2nd order at `f_x` (default 2.5 kHz); the optimiser chooses the tweeter polarity.
- `bsc_db`: 0 dB for a speaker against a wall, ~3 dB on a shelf / near a wall (default), ~6 dB free-standing.
- The tweeter model uses the `tweeter` data from section 1 (2nd-order high-pass at its fs, impedance with resonance).
- Woofer branch: baffle-step compensation (Lbsc ∥ Rbsc), low-pass L1 (C1 if needed), Zobel (Rz + Cz).
  Tweeter branch: high-pass C2 + L2, L-pad R1/R2.
- Values are optimised against the simulated woofer impedance and response (not a flat 8 Ω), then rounded to
  purchasable parts (coils in 0.05/0.1 mH steps, E12 capacitors/resistors, two capacitors in parallel where needed).
  Parts marked *omit* are not needed.
- Check the outputs: summed response deviation, reverse-polarity null depth (deeper = drivers in phase) and
  impedance minimum (> 3.2 Ω is uncritical for amplifiers).

### 6. Specification sheet
Summary of dimensions, performance, materials, mounting and crossover.

## Build & Measurement Tips

- Panels: 19 mm MDF, 25 mm baffle; one window brace plus a dowel raises the panel resonances from ~300 Hz to
  ~800-1000 Hz for little weight - braces are far more effective than thicker panels.
- With a thick baffle, chamfer the back of the woofer cut-out at 45° so the cone can breathe.
- Seal all joints; use gasket tape under the driver flanges.
- Sealed box: fill loosely with polyester wool (increases the effective volume, see `stuffing`).
- Vented box: line the walls, keep the port mouth free, keep port air speed below ~17 m/s.
- Rounded baffle edges or an off-centre tweeter reduce diffraction ripple.
- Use air-core coils and film capacitors; measure the finished speaker (e.g. REW + measurement microphone) and
  fine-tune the crossover.

## Limits

- Anechoic, on-axis model at the listening distance; no room gain, no off-axis response.
- Simplified edge-diffraction model; no cone break-up; tweeter modelled as a 2nd-order high-pass.
- Results are only as good as the driver data entered.
