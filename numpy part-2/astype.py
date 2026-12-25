import numpy as np
arr = np.array([1, 2, 3])
print("Before changing the data type:", arr.dtype)
new = arr.astype(float)
print(new)
print("After changing the data type:", new.dtype)