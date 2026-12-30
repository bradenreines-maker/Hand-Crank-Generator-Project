# Hand-Crank-Generator-Project
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#Number of turns
N = int(input("Number of turns: "))

#Average area (m)
A = .00015

#Angular speed (rad/s) assuming 1 revolution per second with a differing number of magnets
omega =  (2 * np.pi) * np.linspace(3,18,6)

#Flux density for each magnet (T)
B = pd.DataFrame(
[
    ['7.9 x 7.9', 0.533],
     ['10 x 10', 0.5434],
     ['10 x 15', 0.5523]
] ,
columns=['Magnet Size (mm)', 'Flux(T)']
)
B = B.set_index('Magnet Size (mm)')

for i in range(len(omega)):
    def e_peak(N, B, A, omega):
        E = N * B * A * omega
        return E

for magnet_size, row in B.iterrows():
    flux_density = row["Flux(T)"]

    for speed in omega:
        if 'results' not in locals():
            results = pd.DataFrame()
        results.loc[magnet_size, f"{speed:.3f} rad/s"] = e_peak(N, flux_density, A, speed)

print(results)

#plot results
plt.figure()

colors = ['red', 'green', 'blue']

for (magnet_size, row), color in zip(B.iterrows(), colors):
    flux_density = row['Flux(T)']
    voltages = e_peak(N, flux_density, A, omega)
    plt.plot(omega, voltages, color=color, marker='o',
             label=f'{magnet_size} mm')

plt.xlabel('Angular speed (rad/s)')
plt.ylabel('Peak voltage (V)')
plt.title(f'Peak Voltage for Different Magnet Sizes ({N} turns)')
plt.legend()
plt.grid(True)
plt.savefig('Peak-Voltages-Plot.png')
plt.show()
