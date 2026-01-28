import numpy as np
import matplotlib.pyplot as plt

RJ = 7.1492e7      # Jupiter radius (m)
G  = 6.674e-11
MJ = 1.898e27      # Jupiter mass (kg)

r = np.linspace(20, 80, 500) * RJ
T = 2*np.pi*np.sqrt(r**3/(G*MJ)) / (24*3600)

plt.plot(r/RJ, T)
plt.xlabel("Orbital distance (R_J)")
plt.ylabel("Orbital period (days)")
plt.title("Moon orbital period vs distance")
plt.grid()
plt.show()
