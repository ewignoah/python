import numpy as np
import pandas as pd
import scipy.signal as signal
import argparse

def find_peaks_and_calculate_e(csv_file, height=None, distance=None, prominence=None, h=1.0, g=9.81):
    # Load CSV file
    data = pd.read_csv(csv_file)
    
    # Assume the first column is time and the second column is the measured value
    time = data.iloc[:, 0].values
    values = data.iloc[:, 1].values
    
    # Find peaks in the data
    peaks, _ = signal.find_peaks(values, height=height, distance=distance, prominence=prominence)
    
    if len(peaks) < 2:
        print("Not enough peaks found to determine e.")
        return None
    
    # Calculate the time difference between the first two peaks
    t = time[peaks[1]] - time[peaks[0]]
    
    # Calculate coefficient of restitution e
    e = t / (2 * np.sqrt(2 * h / g))
    
    print(f"Time between first two peaks: {t:.4f} seconds")
    print(f"Coefficient of restitution (e): {e:.4f}")
    
    return e

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Find peaks in a CSV file and calculate coefficient of restitution.")
    parser.add_argument("csv_file", type=str, help="Path to the CSV file")
    parser.add_argument("--height", type=float, help="Minimum peak height", default=None)
    parser.add_argument("--distance", type=float, help="Minimum distance between peaks", default=None)
    parser.add_argument("--prominence", type=float, help="Minimum prominence of peaks", default=None)
    parser.add_argument("--h", type=float, help="Initial drop height (m)", default=1.0)
    parser.add_argument("--g", type=float, help="Acceleration due to gravity (m/s^2)", default=9.81)
    
    args = parser.parse_args()
    find_peaks_and_calculate_e(args.csv_file, args.height, args.distance, args.prominence, args.h, args.g)
