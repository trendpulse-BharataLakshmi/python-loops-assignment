########### TASK_1 ##########

import numpy as np
temp_celsius = np.array([22, 25, 28, 24, 26])
temp_fahrenheit = temp_celsius * 1.8+32
print("Celsius:", temp_celsius)
print("Fahrenheit:", temp_fahrenheit)
avg_fahrenheit = np.mean(temp_fahrenheit)
print("Average Fahrenheit:", round(avg_fahrenheit, 2))

##############TASK_2 ##########
import numpy as np
a = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
print("shape:", a.shape)
print("total number of elements in the array:" ,a.size)
print("highest score:", a.max())
print("lowest score", a.min())
print("range:", a.max()-a.min())

############## TASK_3 ###########

import numpy as np
import time
arr = np.arange(1, 50001)
lst = list(range(1, 50001))

# NumPy sum with timing
start = time.time()
numpy_sum = np.sum(arr)
numpy_time = time.time() - start

# Python list sum with timing
start = time.time()
python_sum = sum(lst)
python_time = time.time() - start

# Calculate speedup
speedup = python_time / numpy_time

# Print results
print("NumPy sum:", numpy_sum)
print("Python sum:", python_sum)
print("NumPy time:", numpy_time)
print("Python time:", python_time)
print("NumPy is", round(speedup, 2), "times faster")