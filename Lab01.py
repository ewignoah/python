#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct  2 13:16:41 2025

@author: noahewig
"""

import numpy as np
import matplotlib.pyplot as plt

#data, seconds between marks
in1 = [0,1.20,1.48,1.60,1.49,1.50,2.10,1.96,1.79,2.20,2.27,2.72,2.92,3.39,4.11]
in2 = [0,1.5,1.56,1.42,1.53,1.71,1.85,1.99,1.84,2.03,2.57,2.30,2.91,3.37,4.27]
gap1 =[0,1.34,1.38,1.33,1.25,1.57,1.41,1.63,1.71,1.88,1.97,2.01,1.97,3.54,3.58]
gap2 =[0,1.35,1.21,1.22,1.32,1.66,1.44,1.52,1.75,1.88,1.91,2.43,2.31,2.77,3.58]
out1 = [0,1.15,1.25,1.27,1.46,1.12,1.48,1.51,1.57,1.73,1.66,2.36,2.24,3,3.54]
out2 =[0,1.18,1.18,1.24,1.23,1.61,1.25,1.67,1.58,1.67,2.02,2.18,2.33,2.81,3.63]

g = 9.81 # m/s^2
nu = 10**(-6) #m^2/s
rho = 1000 #kg/m^3

alpha_theo_in = 0.5 #theoretical contraction coeffs
alpha_theo_gap = 0.6
alpha_theo_out = 1.0

d_d = 0.15 #diam of tank, meters

d_ref_in = 0.021 #diam of nozzle, meters
d_ref_gap = 0.02
d_ref_out = 0.0165

z_b = 0.095 # ref height, m

z_d = []
def fill_z_d():
    i = 85 #height in cm
    while (i >= 15):
        z_d.append(i/100)
        i -= 5
    return z_d
fill_z_d()
#print(z_d)

h_0 = 0.85
h = []
def fill_h():
    for i in z_d:
        h.append(round(i - z_b , 3))
    return h
fill_h()
#print(h)

def alpha(slope, d_b):
    return (slope * -1) * ( (d_d / d_b) ** 2) * ( (g / 2) ** (-1/2) )

alpha_arr = []

def heightfunc(time, count):
    
    test = 0
    f_h = []
    t = []
    
    for i in h:
        f_h.append(np.sqrt(i) - np.sqrt(h_0))
    t = np.cumsum(time)
    
    slope, intercept = np.polyfit(t, f_h, 1)
    best_fit = slope * t + intercept
    
    if count <= 2:
        d_b = d_ref_in
    elif count <= 4:
        d_b = d_ref_gap
    else:
        d_b = d_ref_out
        
        d_b = d_ref_out
    alpha_val = alpha(slope,d_b)
    alpha_arr.append(round(alpha_val,3))
    
    plt.figure(figsize=(8, 5))
    plt.scatter(t, f_h, color='b', label='f(H) Data Points')
    plt.plot(t,best_fit,color='r',label=f'Best Fit Line (α = {alpha_val:.3f})')
    plt.xlabel("Time (s)")
    plt.ylabel("Water Height Function (m)")
    
    if count % 2 == 0:
        test = 1
    else:
        test = 2
        
    if count <= 2:
        plt.title(f"Alpha Calculation plot, Borda Nozzle Test {test}")
    elif count <= 4:
        plt.title(f"Alpha Calculation plot, Bare Orfice Test {test}")
    else:
        plt.title(f"Alpha Calculation plot, Outer Pipe Test {test}")
        
    count += 1
    plt.grid(True)
    plt.legend()
    plt.show()

'''
slope of f(H) vs t gives alpha times a coefficient, we calculate the coeff
based on orfice diameters, gravity, etc and we are left with alpha
'''

heightfunc(in1, 1)
heightfunc(in2, 2)
heightfunc(gap1, 3)
heightfunc(gap2, 4)
heightfunc(out1, 5)
heightfunc(out2, 6)
    
a_avg_in = (alpha_arr[0] + alpha_arr[1])/2
a_avg_gap = (alpha_arr[2] + alpha_arr[3])/2
a_avg_out = (alpha_arr[4] + alpha_arr[5])/2

t_in = np.cumsum(in1)
t_gap = np.cumsum(gap1)
t_out = np.cumsum(out1)

print(alpha_arr)
print()
print(np.cumsum(in1))
print()
print(np.cumsum(in2))
print()
print(np.cumsum(gap1))
print()
print(np.cumsum(gap2))
print()
print(np.cumsum(out1))
print()
print(np.cumsum(out2))

def tmaxes(arr):
    return max(arr)

maxes = []
maxes.append(tmaxes(t_in))
maxes.append(tmaxes(t_gap))
maxes.append(tmaxes(t_out))
    
tmax = max(maxes)

t = np.linspace(0,tmax,100)
def hfunc(alpha, t, d_b):
    h_abs = (np.sqrt(h_0) + -1* alpha*((d_b/d_d) ** 2) * ((g/2)**0.5)*t)**2
    h = h_abs - z_b
    return h

h1 = hfunc(a_avg_in,t,d_ref_in)
h2 = hfunc(a_avg_gap,t,d_ref_gap)
h3 = hfunc(a_avg_out,t,d_ref_out)

plt.figure(figsize=(8,5))
plt.scatter(t_in,h, color='b', label='Experimental H(t) (Borda Nozzle)')
plt.scatter(t_gap,h, color='r', label='Experimental H(t) (Bare Orfice)')
plt.scatter(t_out,h, color='g', label='Experimental H(t) (Outer Pipe)')
plt.plot(t,h1,color = 'b', label='Calculated H(t) (Borda Nozzle)')
plt.plot(t,h2, color ='r', label='Calculated H(t) (Bare Orfice)')
plt.plot(t,h3, color = 'g', label='Calculated H(t) (Outer Pipe)')

plt.xlabel("Time (s)")
plt.ylabel("Height (m)")
plt.grid(True)
plt.legend()
plt.show()

'''
water height is higher than calculated at higher t -- this is expected!
we assume constant downward pressure due to weight of water column,
but in reality the diminishing water volume leads to a diminishing pressure
which ultimately slows the flow rate Q and leads to the water height being
higher at a given time than if the pressure was constant
'''

def steadycheck(d_b,d_d,h_0):
    t_ratio = round(((d_b)**3)/(((d_d)**2)*h_0),5)
    return t_ratio # should be <<1

t_rat_arr = []
def steadycheckactual(d_b,d_d,h): 
    for i in h:
        t_rat = round(((d_b)**3)/(((d_d)**2)*i),5)
        t_rat_arr.append(t_rat)
    return t_rat_arr # each index should be <<1
        
    
def idealcheck(h_0,d_b,nu):
    v_c = np.sqrt((2*g*h_0))
    r_e = (v_c*d_b) / nu
    return round(r_e,2) # should be >>1
    

r_e_arr_act = []
def idealcheckactual(h, d_b, nu):
    for i in h:
        v_c_val = np.sqrt(np.abs((2*g*i)))
        r_e_arr_act.append(round((v_c_val*d_b)/nu,2))
    return r_e_arr_act # each index should be >>1
    
#by observation, Q is least for borda, so use this case (most restrictive)
print("verification of assumptions: ")
print()
print("quasi-steady flow check (H_0)")
print(steadycheck(d_ref_in,d_d,h_0))
print()
print("quasi-steady flow check (H)")
temp1 = np.abs(steadycheckactual(d_ref_in,d_d,h1))
print(max(temp1))
print()
print("ideal flow check (H_0)")
print(idealcheck(h_0,d_ref_in,nu))
print()
print("ideal flow check (H)")
temp2 = np.abs(idealcheckactual(h1,d_ref_in,nu))
print(min(temp2))

print()
threshold1 = 0.1
threshold2 = 10
count1 = sum(1 for x in temp1 if x > threshold1)
percentage1 = count1 / len(temp1) * 100

print(f"{percentage1:.2f}%")
print()

count2 = sum(1 for x in temp2 if x < threshold2)
percentage2 = count2 / len(temp2) * 100

print(f"{percentage2:.2f}%")

