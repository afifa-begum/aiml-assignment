import numpy as np
arr = np.arange(1, 21)
print(arr.reshape(4, 5))
print(arr.shape)
print(arr.ndim)

print("First 5:", arr[:5])
print("Last 5:", arr[-5:])
print("Alternate:", arr[::2])