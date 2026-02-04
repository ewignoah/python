#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 20 21:17:23 2025

@author: noahewig
"""

import numpy as np
import matplotlib.pyplot as plt

rho = 1000  # kg/m3
d = 0.008   # m
a = (np.pi / 4) * (d ** 2)  # m2
mu = 0.001 # Pa

m = np.arange(0, 451, 50)  # g
f = m * 9.81 / 1000.0      # N

# q in L/h
q_0  = [840,1040,1200,1370,1490,1600,1700,1800,1900,1980]
q_30 = [740,900,1000,1160,1200,1350,1420,1510,1600,1670]
q_90 = [630,790,900,990,1080,1180,1260,1340,1400,1475]

def fcalc(q, case):
    ftheo = []
    for i in q:
        n = i * 1e-3 / 3600  # convert from L/h to m3/s
        if case == 0:
            ftheo.append((rho * n**2) / a)
        elif case == 30:
            ftheo.append(1.5 * (rho * n**2) / a)
        else:
            ftheo.append(2.0 * (rho * n**2) / a)
    return ftheo

def lph_to_m3s(q_lph):
    q_lph = np.array(q_lph, dtype=float)
    return q_lph * 1e-3 / 3600

def mean_force_flow_ratio(q_lph, f):
    q_lph = np.array(q_lph, dtype=float)
    f = np.array(f, dtype=float)

    # Convert L/h -> m³/s
    q_m3s = q_lph * 1e-3 / 3600

    # Avoid division by zero (skip any zero or negative flow)
    mask = (q_m3s > 0) & (f > 0)
    ratios = f[mask] / (q_m3s[mask] ** 2)

    mean_ratio = np.mean(ratios)
    return mean_ratio

ratio_0 = mean_force_flow_ratio(q_0, f)
ratio_30 = mean_force_flow_ratio(q_30, f)
ratio_90 = mean_force_flow_ratio(q_90, f)

q_0_si = []
q_30_si = []
q_90_si = []

for i in q_0:
    q_0_si.append(i * 1e-3 / 3600)
for i in q_30:
    q_30_si.append(i * 1e-3 / 3600)
for i in q_90:
    q_90_si.append(i * 1e-3 / 3600)

def calcre_per_point(q_m3s):
    q = np.array(q_m3s, dtype=float)
    # Re = rho * d * Q / (mu * A)
    Re = np.full_like(q, np.nan, dtype=float)
    mask = q > 0
    Re[mask] = (rho * d * q[mask]) / (mu * a)
    return Re

def cd_per_point(q_m3s, f_vals):
    q = np.array(q_m3s, dtype=float)
    f_arr = np.array(f_vals, dtype=float)
    Cd = np.full_like(q, np.nan, dtype=float)
    mask = (q > 0) & (f_arr > 0)
    # Cd = 2 * A * F / (rho * Q^2)
    Cd[mask] = 2.0 * a * f_arr[mask] / (rho * (q[mask] ** 2))
    Cd_mean = np.nanmean(Cd)
    return Cd, Cd_mean

# --- Compute per-point Re and Cd for each case ---
Re0  = calcre_per_point(q_0_si)
Re30 = calcre_per_point(q_30_si)
Re90 = calcre_per_point(q_90_si)

Cd0, Cd0_mean = cd_per_point(q_0_si, f)
Cd30, Cd30_mean = cd_per_point(q_30_si, f)
Cd90, Cd90_mean = cd_per_point(q_90_si, f)

print(Cd0_mean)
print(Cd30_mean)
print(Cd90_mean)

# --- Make the Cd vs Re scatter plot (same color/marker convention) ---
plt.figure()
plt.scatter(Re0, Cd0, color='red',
            marker='o', label='Flat (0°)')          # red circles
plt.scatter(Re30, Cd30, color='blue',
            marker='s', label='Inclined (30°)') # blue squares
plt.scatter(Re90, Cd90, color='green',
            marker='^', label='Hemispherical (90°)') # green triangles

plt.axhline(y=Cd0_mean, color='red', linestyle='-', linewidth=1.2,
            label=f'Mean Cd (Flat) = {Cd0_mean:.2f}')
plt.axhline(y=Cd30_mean, color='blue', linestyle='--', linewidth=1.2,
            label=f'Mean Cd (Inclined) = {Cd30_mean:.2f}')
plt.axhline(y=Cd90_mean, color='green', linestyle=':', linewidth=1.2,
            label=f'Mean Cd (Hemispherical) = {Cd90_mean:.2f}')


plt.xlabel('Re (Reynolds number)')
plt.ylabel('Cd (Drag coefficient)')
plt.title('Drag Coefficient vs. Reynolds Number, All Surfaces')
plt.legend(fontsize='x-small', loc='lower right', frameon=True)
plt.grid(True)
plt.show()


# --- Individual Figures ---

plt.figure()
plt.scatter(q_0, f, color='red', marker='o')
plt.plot(q_0, fcalc(q_0, 0), color='red', linestyle='-')
plt.title('Experimental Force vs. Flow Rate (Flat Surface)')
plt.ylabel('Force, F (N)')
plt.xlabel('Flow Rate, Q (L/h)')
plt.grid(True)
plt.show()

plt.figure()
plt.scatter(q_30, f, color='blue', marker='s')
plt.plot(q_30, fcalc(q_30, 30), color='blue', linestyle='--')
plt.title('Experimental Force vs. Flow Rate (Inclined Surface)')
plt.ylabel('Force, F (N)')
plt.xlabel('Flow Rate, Q (L/h)')
plt.grid(True)
plt.show()

plt.figure()
plt.scatter(q_90, f, color='green', marker='^')
plt.plot(q_90, fcalc(q_90, 90), color='green', linestyle=':')
plt.title('Experimental Force vs. Flow Rate (Hemispherical Surface)')
plt.ylabel('Force, F (N)')
plt.xlabel('Flow Rate, Q (L/h)')
plt.grid(True)
plt.show()


# --- Combined Figure ---

plt.figure()

# Flat
plt.scatter(q_0, f, color='red', marker='o', label='Exp (Flat)')
plt.plot(q_0, fcalc(q_0, 0), color='red', linestyle='-', 
         label='Theory (Flat)')

# Inclined
plt.scatter(q_30, f, color='blue', marker='s', label='Exp (Inclined)')
plt.plot(q_30, fcalc(q_30, 30), color='blue', 
         linestyle='--', label='Theory (Inclined)')

# Hemispherical
plt.scatter(q_90, f, color='green', marker='^', label='Exp (Hemispherical)')
plt.plot(q_90, fcalc(q_90, 90), color='green', 
         linestyle=':', label='Theory (Hemispherical)')

plt.title('Experimental and Theoretical Forces vs. Flow Rate (All Surfaces)')
plt.ylabel('Force, F (N)')
plt.xlabel('Flow Rate, Q (L/h)')
plt.legend()
plt.grid(True)
plt.show()