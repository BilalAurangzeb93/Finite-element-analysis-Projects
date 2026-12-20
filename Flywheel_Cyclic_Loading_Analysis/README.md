# Elastoplastic Analysis of a Flywheel under Cyclic Rotational Loading

## Problem Statement
Flywheels operating at high rotational speeds experience centrifugal stresses that may exceed the material's yield strength, resulting in permanent deformation and residual stresses. Understanding how these stresses evolve during repeated loading and unloading is essential for assessing structural integrity.

## Objective
To investigate the elastoplastic response of a flywheel under two consecutive rotational loading cycles, focusing on stress redistribution, plastic strain accumulation and residual deformation.

## Methodology
A three-dimensional nonlinear finite element model was developed in ANSYS Mechanical using a 90° sector of the flywheel. Two consecutive loading and unloading cycles were simulated through six load steps.

- **Software:** ANSYS Mechanical
- **Analysis:** Nonlinear Static Structural
- **Material behaviour:** Elastoplastic
- **Maximum rotational speed:** 12,000 RPM
- **Loading sequence:** 0 → 10,000 → 12,000 → 0 RPM (repeated twice)

## Results and Discussion

# Cyclic loading and residual stress in a flywheel

What changes when a flywheel reaches the same speed for a second time? In this ANSYS analysis, the maximum von Mises stress at 10,000 rpm fell from **263.09 to 247.97 MPa** on reloading. At 12,000 rpm, both cycles reached **359.63 MPa**.

![Rotational speed, stress, plastic strain and deformation over two cycles](figures/cycles.webp)

## Loading and analysis

The model uses a 90° flywheel sector. Each cycle starts at rest, passes through 10,000 rpm, reaches 12,000 rpm and returns to rest. The six step ends allow comparisons at matching speeds.

For a rotational speed $N$ in rpm, the angular speed is $ω = 2πN/60$. The centrifugal force per unit volume at radius $r$ is $f_r = ρ ω^2 r$, where $ρ$ is the material density. Increasing speed from 10,000 to 12,000 rpm increases this load by 44% at a given radius. The stress response also depends on the material's loading history.

## Stress at matching speeds

| Speed | Cycle 1 maximum (MPa) | Cycle 2 maximum (MPa) |
| --- | ---: | ---: |
| 10,000 rpm | 263.090 | 247.970 |
| 12,000 rpm | 359.630 | 359.630 |
| 0 rpm after unloading | 21.309 | 21.310 |

![Von Mises stress contours at the three matched speeds in each cycle](figures/stress.webp)

The 5.75% decrease at 10,000 rpm is consistent with stress redistribution after first-cycle yielding. About 21.31 MPa of residual equivalent stress remained after each unloading.

## Plastic strain and deformation

![Equivalent plastic strain and total deformation at peak speed and after the first unloading](figures/strain-deformation.webp)

Maximum total deformation fell from 0.12023 mm at the first peak to 0.000023874 mm after unloading. The maximum equivalent plastic strain reached 0.00016923 at the first peak and remained at that value at the subsequent step ends.

These values are global maxima and may occur at different locations. Establishing local cyclic stabilisation would require tracking stress and strain at the same material points over additional cycles. The two cycles do not establish fatigue life.

## Project files

- [Full flywheel](cad/Flywheel_3D.step) and [90° sector](cad/Flywheel_90deg.step) in STEP format
- [Six step-end results](data/step_ends.csv) with stresses in MPa, dimensionless strains and deformation in mm
- [Python comparison script](summarize.py) using only the standard library

Run the following command from this folder to check the percentage changes and residual stresses.

```bash
python summarize.py
```

The script reads the exported results. Repeating the finite element solve requires the ANSYS model settings, including the material law, mesh and boundary conditions. The solver project is not included.
