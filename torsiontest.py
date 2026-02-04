#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov  4 23:50:57 2024

@author: noahewig
"""

import numpy as np
import matplotlib.pyplot as plt

diam = 19.05
c = diam/2000
l = 0.2 
j = (np.pi/2)*c**4
torque = []
twist_deg = [.3049,.6081,.9219,1.2189,1.5396,2.0503,2.3734,2.6573,2.9667,
             3.2790,3.5880,3.8715, 4.1585, 4.4673, 4.7780, 5.0997, 5.3998, 
             5.7361, 6.0270, 6.3474, 6.6664, 7.0085, 7.3331, 7.7309, 8.1353,
             8.5162, 9.0063, 9.5845, 10.217, 10.998, 11.984, 13.326, 15.422, 
             18.529, 25.107, 37.958, 62.695, 95.196, 146.29, 238.73]
newt_m_convert = 0.0980665 # factor to convert kg*cm to N*m
twist_rad = []
shear_strain = []
i = 1
while (i <= 39):
    torque.append(i*100*newt_m_convert) #create list of torque values in N*m
    i+=1
    
torque.append(3964*newt_m_convert) #final torque value (max twist)

def rad(twist_deg):
    for i in twist_deg:
        twist_rad.append(i*np.pi/180 )
    return twist_rad
    
rad(twist_deg)    

def shear_strain_calc(twist_rad):
    for i in twist_rad:
        gamma = (c/l)*i
        shear_strain.append(gamma)
    return shear_strain
    
shear_strain_calc(twist_rad)

def calc_tyratio(shear_strain,torque):
    tyratio, _ = np.polyfit(shear_strain[:29], torque[:29], 1)
    return tyratio

def calc_g():
    g = calc_tyratio(shear_strain, torque) * (c/j)
    return g

tyratio = calc_tyratio(shear_strain, torque)
g = calc_g()

x1 = .2
t_ult = 388.735606
plt.figure(num=1)
plt.plot(shear_strain, torque, color="blue", marker="o")
plt.plot(x1, t_ult, 'ro')
plt.title("Torque versus Shear Strain")
plt.ylabel("Torque (T)")
plt.xlabel("Strain (γ)")
plt.grid(True)
plt.show()

x = .01085
ty = (x-0.002)*tyratio
plt.figure(num =2)
plt.plot(shear_strain, torque, color="red", marker="o")
plt.axline((0.002,0),slope = tyratio, color = "black")
plt.plot(x, ty, 'bo')
plt.title("Torque versus Shear Strain -- Linear Elastic Region")
plt.ylabel("Torque (T)")
plt.xlabel("Strain (γ)")
plt.grid(True)
plt.xlim(0,0.012)
plt.show()

yield_stress = ty * (c/j)
ult_stress = (3/4)*(c/j)*t_ult

print(f"c = {c} m")
print(f"J = {j} m^4")
print(f"T/γ = {tyratio:.2f} N*m")
print(f"G = {(g/10**9):.2f} GPa")
print(f"Yield Torque = {ty:.2f} N*m")
print(f"Yield Stress = {yield_stress/10**6:.2f} MPa")
print(f"Ultimate Torque = {t_ult:.2f} N*m")
print(f"Ultimate Shear Stress = {ult_stress/10**6:.2f} MPa")