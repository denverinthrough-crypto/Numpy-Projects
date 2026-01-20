import numpy as np

# -------------------------------
# Exercise 1: Create a 1D array of 10 zeros
# -------------------------------
zeros_array = np.zeros(10)
print("Exercise 1 - Zeros array:", zeros_array)

# -------------------------------
# Exercise 2: Create a 1D array of numbers from 1 to 10
# -------------------------------
numbers_array = np.arange(1, 11)
print("Exercise 2 - Numbers 1 to 10:", numbers_array)

# -------------------------------
# Exercise 3: Create a 2x3 matrix of ones
# -------------------------------
ones_matrix = np.ones((2, 3))
print("Exercise 3 - 2x3 Ones matrix:\n", ones_matrix)

# -------------------------------
# Exercise 4: Create an identity matrix of size 4x4
# -------------------------------
identity_matrix = np.eye(4)
print("Exercise 4 - Identity matrix:\n", identity_matrix)

# -------------------------------
# Exercise 5: Generate 5 random numbers between 0 and 1
# -------------------------------
random_numbers = np.random.rand(5)
print("Exercise 5 - Random numbers:", random_numbers)

# -------------------------------
# Exercise 6: Reshape a 1D array of 12 numbers into 3x4
# -------------------------------
array_1d = np.arange(1, 13)
reshaped_array = array_1d.reshape((3, 4))
print("Exercise 6 - Reshaped array (3x4):\n", reshaped_array)

# -------------------------------
# Exercise 7: Sum all elements in a 2D array
# -------------------------------
matrix = np.array([[1, 2, 3], [4, 5, 6]])
sum_matrix = np.sum(matrix)
print("Exercise 7 - Sum of matrix elements:", sum_matrix)

# -------------------------------
# Exercise 8: Find the mean of each row in a 2D array
# -------------------------------
mean_rows = np.mean(matrix, axis=1)
print("Exercise 8 - Mean of each row:", mean_rows)

# -------------------------------
# Exercise 9: Multiply two matrices
# -------------------------------
matrix_a = np.array([[1, 2], [3, 4]])
matrix_b = np.array([[5, 6], [7, 8]])
matrix_product = np.dot(matrix_a, matrix_b)
print("Exercise 9 - Matrix product:\n", matrix_product)

# -------------------------------
# Exercise 10: Extract all even numbers from a 1D array
# -------------------------------
array = np.arange(1, 21)
even_numbers = array[array % 2 == 0]
print("Exercise 10 - Even numbers:", even_numbers)
