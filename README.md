# Protoplanetary-Disk Vortices: Density and Velocity Analysis

MIT Department of Earth, Atmospheric and Planetary Sciences | UROP, 2024

Faculty Supervisor: Richard Teague  
Research Mentor: Marcelo Barraza-Alfaro

## Scientific Background

Planets form in disks of gas and dust surrounding young stars, known as protoplanetary disks. To understand the early stages of planet formation, we need to investigate how dust grains accumulate and grow.

Vortices are rotating structures in the gas that can trap and concentrate dust particles, potentially helping form the building blocks of planets. However, identifying vortices in real disks can be challenging. By studying how vortices affect gas density and velocity in numerical simulations, we can investigate what features might indicate their presence in astronomical observations.

## My Contributions

Marcelo provided numerical simulations of protoplanetary disks generated using PLUTO (an astrophysical fluid dynamics simulation package), along with an initial Python script for visualizing gas density and velocity.

I extended this code to compare simulation snapshots over time and examine the patterns in the velocity of the gas. I also transformed the simulation coordinates to match the observed orientations of four protoplanetary disks and compared the simulated structures with astronomical observations.

## Key Findings

By comparing simulation snapshots, I noticed that the vortex appeared to orbit the star. We also found that the simulated gas-density structures were broadly consistent with observed features, such as crescent shapes and some spiral-like structures. The agreement in gas velocities was less clear.

My visualizations helped the team identify features to look for in astronomical observations and refine the numerical models used in the subsequent exoALMA study, which I coauthored.

Publication: [exoALMA. XVII. Characterizing the Gas Dynamics around Dust Asymmetries (Wölfer et al., 2025)](https://doi.org/10.3847/2041-8213/adc42c)

## Data Availability

The original PLUTO simulation data are not included in this repository. The notebook includes the code and figures from my analysis.

See the [notebook](protoplanetary_disk_vortices.ipynb) for a detailed walkthrough of my research.
