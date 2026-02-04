import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import scipy as sp

sensor_offset = 15
rod_length = 18.25

def disp_to_theta(displacement):
    theta = []
    for dist in displacement:
        x = sensor_offset - dist
        theta_val = np.arcsin(x/rod_length)
        theta.append(theta_val)
    return theta
        


# List of CSV filenames
csv_files = ["/Users/noahewig/Downloads/244Lab03/Massless.csv", 
             "/Users/noahewig/Downloads/244Lab03/LargeBob.csv", 
             "/Users/noahewig/Downloads/244Lab03/Spring.csv", 
             "/Users/noahewig/Downloads/244Lab03/SmallBob.csv"]

# Loop through each file and create a separate figure
for i, file in enumerate(csv_files, start=1):
    # Load the data
    data = pd.read_csv(file)
    
    time = data.iloc[:, 0]
    displacement = data.iloc[:, 1]
    
    
    
    # Create a new figure
    plt.figure(figsize=(8, 5))
    plt.plot(time, disp_to_theta(displacement), label=f'Pendulum {i}')
    plt.xlabel('Time (s)')
    plt.ylabel('Angular Displacement (rad)')
    plt.title(f'Pendulum {i} Free Vibration')
    plt.legend()
    plt.grid()
    plt.show()
