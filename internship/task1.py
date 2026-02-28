import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)
ages = np.random.normal(loc=35, scale=12, size=500).astype(int)
ages = ages[ages > 0]

plt.figure()
plt.hist(ages, bins=15)
plt.title("Age Distribution in a Population")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()
