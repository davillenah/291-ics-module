# Introduction

This document presents the sizing of @@VALVES@@ control valves in liquid service: the flow coefficient each needs at its maximum and minimum flow, and the size of catalogue @@CATALOGUE@@ that holds it.

# Design data

Each valve is declared with its service, the density of the liquid and the pressure drop allotted to the valve at the maximum and the minimum flow. The size is chosen so that the maximum flow does not exceed @@HIGHEST@@ % of the rated Cv, and the minimum is checked not to fall below @@LOWEST@@ % (@@OPENING_SOURCE@@).

# General calculation methodology

The flow coefficient follows from its definition, the flow of water in m³/h that passes with a pressure drop of 1 bar:

$$K_v = Q\,\sqrt{\frac{\rho/\rho_0}{\Delta p}} \qquad C_v = 1.156\,K_v$$

Where:

- $Q$: flow of the liquid, in m³/h.
- $\rho$: density of the liquid, in kg/m³; $\rho_0 = 1000$ kg/m³, that of the reference water.
- $\Delta p$: pressure drop across the valve, in bar.
- $C_v$: coefficient in US gallons per minute at a drop of 1 psi, by unit conversion.

The smallest catalogue size whose rated Cv, times the highest opening, holds the required Cv at the maximum flow is adopted. The opening is estimated as the fraction of the rated Cv, which corresponds to a linear characteristic.

# Calculation

@@TABLE@@

# Results

@@SIZED@@ of @@VALVES@@ valves have a catalogue size within the declared opening range.

# Conclusions

@@OPEN_MATTERS@@

# References

- Definition of the flow coefficients Kv and Cv.
- Valve catalogue, densities, pressure drops and opening range declared by the project.

# Annexes

## Annex A - Input data

The inputs are the valves with their service, density, flows and pressure drops, the catalogue with the rated Cv of each size and the opening range.
