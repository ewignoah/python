import numpy as np
import matplotlib.pyplot as plt

p = [218.1, 227.4, 1598.0, 1638.9]
P = []
for i in p:
    a = i * 10**4
    P.append(a)
    
l = [6.013, 4.008, 2.012, 1.506]
w = [.501, .504, .505, .507]
t = [.126, .129,.123,.129]
k = 1

rx = []
ry = []
Ix = []
Iy = []
x = 0
pcritx = []
pcrity = []
pyield = []
e = 10000000
sig = 37000 
slendx = [] # bigger slenderness ratio controls (this one)
slendy = []
while x < 4:
    Ix.append((1/12)*w[x]*t[x]**3)
    Iy.append((1/12)*t[x]*w[x]**3)
    rx.append((Ix[x]/(w[x]*t[x]))**.5)
    ry.append((Iy[x]/(w[x]*t[x]))**.5)
    pcritx.append((((np.pi)**2)*e*(w[x]*t[x]))/(((k*l[x])/rx[x])**2))
    pcrity.append((((np.pi)**2)*e*(w[x]*t[x]))/(((k*l[x])/ry[x])**2))
    pyield.append(sig*w[x]*t[x])
    slendx.append(((k*l[x])/rx[x]))
    slendy.append(((k*l[x])/ry[x]))
    x+=1



plt.figure(figsize=(10, 6))
plt.plot(slendx, pcritx, label="Critical Bending Load", color="blue", linewidth=2)
plt.plot(slendx, pyield, label="Yield Load", color="green", linewidth=2)

plt.scatter(slendx,p, color="red", label="Experimental Failure Loads")

plt.title("Plot of Load vs. Slenderness ratio", fontsize=16)
plt.xlabel("Slenderness Ratio", fontsize=14)
plt.ylabel("Load (P)", fontsize=14)
plt.legend(fontsize=12)
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.show()
    