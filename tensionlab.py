#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Oct  6 20:04:38 2024

@author: noahewig
"""

import numpy as np
import matplotlib.pyplot as plt

diam = 6.29


data = np.loadtxt('tension.txt', delimiter=None) 

force = data[:, 0]     # Force values in the first column
extension = data[:, 2]  # Extension values in the third column

cross_sectional_area = np.pi*0.25*diam**2  # mm^2
initial_length = 50.7619      # mm 

# Calculate stress and strain
stress = force / cross_sectional_area
strain = extension / initial_length

def calculate_youngs_modulus(stress, strain):
    
    linear_region = strain < 0.002 
    slope, _ = np.polyfit(strain[linear_region], stress[linear_region], 1)
    return slope

youngs_modulus = calculate_youngs_modulus(stress, strain)

# Define the offset line equation y = E*x + offset, where offset is 0.002
offset_strain = strain - 0.002
offset_stress_line = youngs_modulus * offset_strain

# Calculate the intersection of the offset line with the stress-strain curve
# Find where the difference between stress and offset_stress_line is zero (or close)
intersection_index = np.argmin(np.abs(stress - offset_stress_line))
yield_stress = stress[intersection_index]
yield_strain = strain[intersection_index]

# Calculate ultimate stress (maximum stress value)
ultimate_stress = np.max(stress)

# Plot stress vs. strain and the offset line
plt.figure(num=1,figsize=(10, 6))
plt.plot(strain, stress, label='Stress-Strain Curve')
plt.plot(strain, offset_stress_line, 'r--', label='0.2% Offset Line')
plt.scatter(yield_strain, yield_stress, color='orange', label=f'Yield Stress = {yield_stress:.2f} MPa')
plt.scatter(strain[np.argmax(stress)], ultimate_stress, color='g', label=f'Ultimate Stress = {ultimate_stress:.2f} MPa')

plt.ylim(0,350)

plt.title('Stress vs. Strain Curve (full range)')
plt.xlabel('Strain')
plt.ylabel('Stress (MPa)')
plt.legend()
plt.grid(True)
plt.show()

#plot just the linear and intial yielding region
plt.figure(num=2,figsize=(10, 6))
plt.plot(strain, stress, label='Stress-Strain Curve')
plt.plot(strain, offset_stress_line, 'r--', label='0.2% Offset Line')
plt.scatter(yield_strain, yield_stress, color='orange', label=f'Yield Stress = {yield_stress:.2f} MPa')

plt.ylim(0,350)
plt.xlim(0,0.015)

plt.title('Stress vs. Strain Curve (reduced range)')
plt.xlabel('Strain')
plt.ylabel('Stress (MPa)')
plt.legend()
plt.grid(True)
plt.show()


print(f"Young's Modulus: {youngs_modulus:.2f} MPa")
print(f"Yield Stress: {yield_stress:.2f} MPa")
print(f"Ultimate Stress: {ultimate_stress:.2f} MPa")