import numpy as np
import matplotlib.pyplot as plt


g = 9.81  
h0 = 1.0  
e = 0.8   

dt = 0.001 
t_max = 5  

t = [0]  
y = [h0]  
v = [0]   

t_current = 0
v_current = 0
y_current = h0

while t_current < t_max:
    v_current += -g * dt  
    y_current += v_current * dt 
    
    
    if y_current <= 0:
        v_current = -v_current * e  
        y_current = 0  
    
  
    t_current += dt
    t.append(t_current)
    y.append(y_current)


plt.figure(figsize=(8, 5))
plt.plot(t, y, label=f"Bouncing Ball Model\n$h_0$ = {h0} m, $e$ = {e}")
plt.xlabel("Time (s)")
plt.ylabel("Position (m)")
plt.title("Bouncing Ball: Position vs. Time")
plt.grid()
plt.legend()
plt.show()