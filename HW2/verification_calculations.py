#!/usr/bin/env python3
"""
Verification calculations for HW2 - Manual calculations to double-check results
"""

import numpy as np
from scipy import constants

# Constants
e = constants.e  # 1.602e-19 C
m_e = constants.m_e  # 9.109e-31 kg
k_B = constants.k  # 1.381e-23 J/K
L_0 = (np.pi**2 * k_B**2) / (3 * e**2)  # Lorenz number

# Sample geometry
length = 5.73e-3  # m
width = 2.31e-3   # m
height = 0.48e-3  # m
area = width * height

# From our analysis
current = 20e-3  # A
V_300K = 6.012e-5  # V (from data at ~300K)
V_4K = 1.177e-8   # V (from data at ~4K)

# Electron densities
n_300K = 1e27  # m^-3
n_4K = 1e28    # m^-3

print("=== Verification Calculations ===\n")

# Calculate resistances
R_300K = V_300K / current
R_4K = V_4K / current

print(f"Resistances:")
print(f"R(300K) = {R_300K:.3e} Ω")
print(f"R(4K) = {R_4K:.3e} Ω")

# Calculate resistivities
rho_300K = R_300K * (area / length)
rho_4K = R_4K * (area / length)

print(f"\nResistivities:")
print(f"ρ(300K) = {rho_300K:.3e} Ω·m = {rho_300K*1e8:.1f} μΩ·cm")
print(f"ρ(4K) = {rho_4K:.3e} Ω·m = {rho_4K*1e8:.3f} μΩ·cm")

# Calculate scattering times
tau_300K = m_e / (n_300K * e**2 * rho_300K)
tau_4K = m_e / (n_4K * e**2 * rho_4K)

print(f"\nScattering times:")
print(f"τ(300K) = {tau_300K:.2e} s")
print(f"τ(4K) = {tau_4K:.2e} s")
print(f"Ratio τ(4K)/τ(300K) = {tau_4K/tau_300K:.1f}")

# Calculate thermal conductivities
kappa_300K = L_0 * 300 / rho_300K
kappa_4K = L_0 * 4 / rho_4K

print(f"\nThermal conductivities:")
print(f"κ(300K) = {kappa_300K:.1f} W/(m·K)")
print(f"κ(4K) = {kappa_4K:.0f} W/(m·K)")

# Additional insights
print(f"\n=== Physical Insights ===")
print(f"Lorenz number: L₀ = {L_0:.2e} W·Ω/K²")
print(f"Geometric factor: A/L = {area/length:.2e} m")
print(f"Resistivity ratio: ρ(300K)/ρ(4K) = {rho_300K/rho_4K:.0f}")

# Mean free path estimates (rough)
v_F = 1e6  # Typical Fermi velocity ~ 10^6 m/s
mfp_300K = v_F * tau_300K
mfp_4K = v_F * tau_4K

print(f"\nEstimated mean free paths (assuming v_F ~ {v_F:.0e} m/s):")
print(f"λ(300K) ≈ {mfp_300K:.1e} m = {mfp_300K*1e9:.1f} nm")
print(f"λ(4K) ≈ {mfp_4K:.1e} m = {mfp_4K*1e9:.0f} nm")

print(f"\n=== Temperature Dependence Analysis ===")
print("The dramatic decrease in resistivity with temperature suggests:")
print("1. Strong phonon scattering at high T (ρ ∝ T)")
print("2. Residual impurity scattering at low T")
print("3. Possible change in electron density (factor of 10 increase)")
print("4. Mean free path increases by ~400× from 300K to 4K")