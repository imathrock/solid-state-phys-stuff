#!/usr/bin/env python3
"""
PHYS 474 HW2: Resistivity Analysis of PtSn4
Analysis of electrical resistivity measurements and calculations using Drude model
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy import constants

# Physical constants
e = constants.e  # Elementary charge (C)
m_e = constants.m_e  # Electron mass (kg)
k_B = constants.k  # Boltzmann constant (J/K)
L_0 = (np.pi**2 * k_B**2) / (3 * e**2)  # Lorenz number (W·Ω/K²)

# Sample dimensions (from problem statement)
length = 5.73e-3  # m (distance between contacts)
width = 2.31e-3   # m
height = 0.48e-3  # m
cross_sectional_area = width * height  # m²

# Electron densities from Hall effect measurements (from problem)
n_300K = 1e27  # electrons/m³ at 300K
n_4K = 1e28    # electrons/m³ at 4K

def load_data(filename):
    """Load the resistivity dataset"""
    # Read the data, skipping the header
    data = pd.read_csv(filename, sep='\t', skiprows=1, 
                      names=['Temperature_K', 'Current_mA', 'Voltage_V'])
    
    # Remove any empty rows
    data = data.dropna()
    
    # Convert units
    data['Current_A'] = data['Current_mA'] * 1e-3  # Convert mA to A
    
    return data

def calculate_resistivity(voltage, current, length, area):
    """
    Calculate resistivity from voltage, current, and sample geometry
    For a rectangular sample: ρ = (V/I) * (A/L)
    where A is cross-sectional area and L is length
    """
    resistance = voltage / current  # Ohms
    resistivity = resistance * (area / length)  # Ω·m
    return resistivity

def calculate_scattering_time(resistivity, electron_density):
    """
    Calculate scattering time using Drude model
    σ = n*e²*τ/m_e, where σ = 1/ρ
    Therefore: τ = m_e / (n*e²*ρ)
    """
    conductivity = 1 / resistivity  # S/m
    tau = m_e / (electron_density * e**2 * resistivity)
    return tau

def calculate_thermal_conductivity(resistivity, temperature):
    """
    Calculate thermal conductivity using Wiedemann-Franz law
    κ = L₀ * T / ρ
    where L₀ is the Lorenz number
    """
    kappa = L_0 * temperature / resistivity
    return kappa

def main():
    # Load the data
    print("Loading resistivity data...")
    data = load_data('HW2/HW2_Resistivity_DataSet.txt')
    
    # Calculate resistivity in Ω·m
    data['Resistivity_ohm_m'] = calculate_resistivity(
        data['Voltage_V'], data['Current_A'], length, cross_sectional_area
    )
    
    # Convert to μΩ·cm (preferred units in literature)
    data['Resistivity_uohm_cm'] = data['Resistivity_ohm_m'] * 1e8  # 1 Ω·m = 10⁸ μΩ·cm
    
    # Part (a): Plot resistivity vs temperature
    plt.figure(figsize=(10, 6))
    plt.plot(data['Temperature_K'], data['Resistivity_uohm_cm'], 'b-', linewidth=1.5)
    plt.xlabel('Temperature (K)')
    plt.ylabel('Resistivity (μΩ·cm)')
    plt.title('Resistivity vs Temperature for PtSn₄')
    plt.grid(True, alpha=0.3)
    plt.xlim(0, 310)
    plt.ylim(0, max(data['Resistivity_uohm_cm']) * 1.1)
    
    # Add caption as text box
    caption = ("Figure 1: Temperature dependence of electrical resistivity in PtSn₄. "
              "The resistivity decreases with decreasing temperature, consistent with "
              "metallic behavior where phonon scattering dominates at high temperatures.")
    plt.figtext(0.1, 0.02, caption, wrap=True, fontsize=9, style='italic')
    
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.15)
    plt.savefig('HW2/resistivity_vs_temperature.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Find resistivity values at 300K and 4K for parts (b) and (c)
    # Get closest temperature points
    idx_300K = np.argmin(np.abs(data['Temperature_K'] - 300))
    idx_4K = np.argmin(np.abs(data['Temperature_K'] - 4))
    
    T_300K = data['Temperature_K'].iloc[idx_300K]
    T_4K = data['Temperature_K'].iloc[idx_4K]
    rho_300K = data['Resistivity_ohm_m'].iloc[idx_300K]
    rho_4K = data['Resistivity_ohm_m'].iloc[idx_4K]
    
    print(f"\nData points used for calculations:")
    print(f"At ~300K: T = {T_300K:.1f} K, ρ = {rho_300K*1e8:.1f} μΩ·cm")
    print(f"At ~4K: T = {T_4K:.1f} K, ρ = {rho_4K*1e8:.1f} μΩ·cm")
    
    # Part (b): Calculate scattering times using Drude model
    print(f"\n=== Part (b): Scattering Time Calculations ===")
    
    tau_300K = calculate_scattering_time(rho_300K, n_300K)
    tau_4K = calculate_scattering_time(rho_4K, n_4K)
    
    print(f"Scattering time at 300K: τ = {tau_300K:.2e} s")
    print(f"Scattering time at 4K: τ = {tau_4K:.2e} s")
    print(f"Ratio τ(4K)/τ(300K) = {tau_4K/tau_300K:.1f}")
    
    # Part (c): Calculate thermal conductivity using Wiedemann-Franz law
    print(f"\n=== Part (c): Thermal Conductivity Calculations ===")
    
    kappa_300K = calculate_thermal_conductivity(rho_300K, T_300K)
    kappa_4K = calculate_thermal_conductivity(rho_4K, T_4K)
    
    print(f"Thermal conductivity at 300K: κ = {kappa_300K:.1f} W/(m·K)")
    print(f"Thermal conductivity at 4K: κ = {kappa_4K:.2f} W/(m·K)")
    
    # Additional analysis and discussion
    print(f"\n=== Additional Analysis ===")
    print(f"Lorenz number used: L₀ = {L_0:.2e} W·Ω/K²")
    print(f"Resistivity ratio ρ(300K)/ρ(4K) = {rho_300K/rho_4K:.1f}")
    
    # Temperature dependence discussion
    print(f"\n=== Temperature Dependence Discussion ===")
    print("The resistivity decreases with decreasing temperature, which is characteristic")
    print("of metallic behavior. In the Drude model, this temperature dependence can arise from:")
    print("1. Temperature-dependent scattering time τ(T)")
    print("2. Temperature-dependent electron density n(T)")
    print("3. Phonon scattering: τ ∝ 1/T at high temperatures")
    print("4. Impurity scattering: τ independent of T at low temperatures")
    
    # Save results to file
    results = {
        'Temperature_300K': T_300K,
        'Temperature_4K': T_4K,
        'Resistivity_300K_uohm_cm': rho_300K * 1e8,
        'Resistivity_4K_uohm_cm': rho_4K * 1e8,
        'Scattering_time_300K_s': tau_300K,
        'Scattering_time_4K_s': tau_4K,
        'Thermal_conductivity_300K_W_per_mK': kappa_300K,
        'Thermal_conductivity_4K_W_per_mK': kappa_4K,
        'Lorenz_number': L_0
    }
    
    with open('HW2/analysis_results.txt', 'w') as f:
        f.write("PHYS 474 HW2: PtSn4 Resistivity Analysis Results\n")
        f.write("=" * 50 + "\n\n")
        for key, value in results.items():
            if isinstance(value, float):
                f.write(f"{key}: {value:.3e}\n")
            else:
                f.write(f"{key}: {value}\n")
    
    print(f"\nResults saved to 'analysis_results.txt'")
    print(f"Plot saved to 'resistivity_vs_temperature.png'")

if __name__ == "__main__":
    main()