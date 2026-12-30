import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#Inputs
N = 200    #Number of turns
A = .00015    #Average area (m^2)
M = np.linspace(3,18,6)    #Number of magnets

omega =  (2 * np.pi) * M    #Angular speed (rad/s) assuming 1 revolution per second with a differing number of magnets

B = pd.DataFrame(    #Flux density for each magnet (T)
[
    ['7.9 x 7.9', 0.533],
     ['10 x 10', 0.5434],
     ['10 x 15', 0.5523]
] ,
columns=['Magnet Size (mm)', 'Flux(T)']
)
B = B.set_index('Magnet Size (mm)')

#Solve for peak voltage
def e_peak(N, B, A, omega):
    E = N * B * A * omega
    return E

#Build results table
results = pd.DataFrame(index=B.index)

for magnet_size, row in B.iterrows(): #Loop over each magnet size
    flux_density = row["Flux(T)"]

    for speed in omega:     #Loop through each speed for this magnet size
        results.loc[magnet_size, f"{speed:.3f} rad/s"] = e_peak(N, flux_density, A, speed) #Run calculation

print(results)

#plot results
plt.figure()

colors = ['red', 'green', 'blue']

for (magnet_size, row), color in zip(B.iterrows(), colors): #Assign color to each magnet size and result
    flux_density = row['Flux(T)']
    voltages = e_peak(N, flux_density, A, omega)
    plt.plot(omega, voltages, color=color, marker='o', label=f'{magnet_size} mm')

#Plot characteristics
plt.xlabel('Magnet passes at angular rate (rad/s at 1 rev/s)')
plt.ylabel('Peak voltage (V)')
plt.title(f'Peak Voltage for Different Magnet Sizes ({N} turns)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig('Peak-Voltages-Plot.png')
plt.show()
