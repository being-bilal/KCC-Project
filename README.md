# KCC-Based Ultrasonic Damage Localization in Concrete

## Working Title
**A Kernel Cross-Correlator-Based Framework for Ultrasonic Damage Detection and Localization in Concrete Using 2D Finite Element  Simulation**

## Aim
Develop and numerically evaluate a Kernel Cross-Correlator (KCC)-based method for detecting and locating internal defects in concrete using ultrasonic signals.

## Objectives
-   Simulate ultrasonic wave propagation through healthy and defective concrete.
-   Generate signals for multiple transmitter--receiver paths.
-   Adapt and evaluate KCC for comparing reference and defect-affected signals.
-   Use KCC-derived measurements to reconstruct internal defect locations.
-   Compare the proposed approach with conventional cross-correlation.

## Methodology
1.  **Build a 2D FEM model:** Start with a simple concrete specimen, then introduce material heterogeneity and internal defects.
2.  **Simulate ultrasonic testing:** Apply ultrasonic pulses and record signals at multiple receiver positions.
3.  **Create signal datasets:** Generate healthy and damaged cases, varying defect location, size and selected noise conditions.
4.  **Implement KCC:** Adapt the original Kernel Cross-Correlator using a Gaussian RBF kernel initially; compare with linear KCC and conventional normalized cross-correlation.
5.  **Extract damage measurements:** Derive suitable features from each transmitter--receiver KCC response.
6.  **Localize defects:** Build a FEM-based sensitivity matrix and solve an inverse problem to estimate defect locations.
7.  **Validate numerically:** Compare estimated locations with known simulated defect locations and assess robustness.
