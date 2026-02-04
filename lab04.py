#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  5 16:34:59 2025

@author: noahewig
"""

import numpy as np
import matplotlib.pyplot as plt

b = 18.4/1000 #depth
area_mm = [338.6, 233.5, 84.6, 107.2, 255.2, 338.6]
area = []
for i in area_mm:
    i/=1000000
    area.append(i)
    
x_mm = [0, 28, 56, 94, 127, 169]
x = []
for i in x_mm:
    i/=1000
    x.append(i)
p0 = 0
rho =1000
mu = 0.001
g = 9.81



t1 = [190, 190, 190, 190, 190, 190]
t2 = [205, 203, 180, 185, 190, 190]
t3 = [210, 207, 170, 185, 190, 193]
t4 = [230, 225, 140, 185, 195, 200]
t5 = [237, 230, 130, 180, 195, 200]
t6 = [250, 240, 110, 180, 195, 202]
t7 = [265, 255, 80, 180, 200 ,210]

t_mm = [t1, t2, t3, t4, t5, t6, t7]
t = [[k/1000.0 for k in trial] for trial in t_mm]
        
p = []

ht_rec = [19.4, 20.3, 21.0, 23.2, 23.9, 25.3, 27.1]
ht= []
for i in ht_rec:
    i /= 100
    ht.append(i)

beta = area[2]/area[0]
n = 0
q = []
v = []
pdyn =[]
ptot = []
kv = []
qideal = []
re1 = []
re3 = []
cd = []
nu = rho/mu

    
def reynolds(a, vi):
    h = a/b
    d = 2*h*b/(h+b)
    re = nu*vi*d
    return re
    
for arr in t:
    i = 0
    trialp = []
    trialv = []
    trialpdyn = []
    trialptot = []
    if ht[n] < arr[2]:
        print("uh oh")
    else:
        qval = area[2]*(2*g*(ht[n] - arr[2]))**(0.5)
        q.append(qval)
    for h in arr:
        pval = rho*g*h + p0
        trialp.append(pval)
        vval = qval/area[i]
        trialv.append(vval)
        pdynval = 0.5*rho*(vval)**2
        trialpdyn.append(pdynval)
        ptotval = rho*g*h + 0.5*rho*(vval)**2
        trialptot.append(ptotval)
        i += 1
    p.append(trialp)
    v.append(trialv)
    pdyn.append(trialpdyn)
    ptot.append(trialptot)
    kvval = (rho*g*(arr[0] - arr[5])) / (rho*((trialv[2])**2)*(0.5))
    kv.append(kvval)
    qidealval = area[2]*((2*g*(arr[0]-arr[2]))/(1 - beta**2))**(0.5)
    qideal.append(qidealval)
    if qidealval != 0:
        cdtrial = qval/qidealval
    else:
        cdtrial = "infinite"
    cd.append(cdtrial)
    re1.append(reynolds(area[0],trialv[0]))
    re3.append(reynolds(area[2],trialv[2]))
    n += 1
        
p_mbar = [[val/100.0 for val in trial] for trial in p]
pdyn_mbar = [[val/100.0 for val in trial] for trial in pdyn]
ptot_mbar = [[val/100.0 for val in trial] for trial in ptot]

for idx in range(len(t)):
    fig, ax = plt.subplots(figsize=(6,4))
    ax.plot(x, p_mbar[idx], marker='o', linestyle='-', 
            label='Hydrostatic Pressure')
    ax.plot(x, pdyn_mbar[idx], marker='s', linestyle='--', 
            label='Dynamic Pressure')
    ax.plot(x, ptot_mbar[idx], marker='^', linestyle='-.',
            label='Total Pressure')
    ax.set_xlabel('x (m)')
    ax.set_ylabel('Pressure (mbar)')
    ax.set_title(f'Trial {idx+1}')
    ax.grid(True, linestyle=':', linewidth=0.5)
    ax.legend()
    plt.tight_layout()
    
import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6,4))
ax.plot(re3, kv, marker='o', linestyle='-')
ax.set_xlabel("Reynolds Number at Throat (Re₃)")
ax.set_ylabel("Kv")
ax.set_title("Kv vs Reynolds Number (Throat)")

xticks = ax.get_xticks()
ax.set_xticks(xticks)
ax.set_xticklabels([f"{int(x):,}" for x in xticks])
yticks = ax.get_yticks()
ax.set_yticks(yticks)
ax.set_yticklabels([f"{y:.1f}" for y in yticks])

ax.grid(True, linestyle=':')
plt.tight_layout()

fig, ax = plt.subplots(figsize=(6,4))
ax.plot(re3, cd, marker='s', linestyle='--')
ax.set_xlabel("Reynolds Number at Throat (Re₃)")
ax.set_ylabel("Cd (Discharge Coefficient)")
ax.set_title("Cd vs Reynolds Number (Throat)")

xticks = ax.get_xticks()
ax.set_xticks(xticks)
ax.set_xticklabels([f"{int(x):,}" for x in xticks])

yticks = ax.get_yticks()
ax.set_yticks(yticks)
ax.set_yticklabels([f"{y:.1f}" for y in yticks]) 
ax.grid(True, linestyle=':')
plt.tight_layout()
plt.show()

print(kv)
qidealnew =[]
for i in qideal:
    i*=60000
    qidealnew.append(i)
print(qidealnew)
print(cd)
print(re1)
print(re3)