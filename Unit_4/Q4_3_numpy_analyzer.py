# Name: Abhinav Sinha
# Roll Number: RU-25-10045
# Unit: 4
# Question Number: 4.3
# NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(10)

# 30 days and 4 stores
data = np.random.randint(100, 501, 120)
matrix = data.reshape(30, 4)
weekly_view = matrix[:30].reshape(3, 10, 4)

print("30-day matrix (30 x 4):")
print(matrix)
print("\nWeekly view (3 x 10 x 4):")
print(weekly_view)

print("\nTotal for each day:", np.sum(matrix, axis=1))
print("Average for each day:", np.mean(matrix, axis=1))
print("Average for each store:", np.mean(matrix, axis=0))
print("Standard deviation by store:", np.std(matrix, axis=0))
print("Highest value in each store:", np.max(matrix, axis=0))
print("Store with highest overall average (index):", np.argmax(np.mean(matrix, axis=0)))

print("\nFirst 7 days, Store 1:")
print(matrix[:7, 0])
print("Week 1 data:")
print(weekly_view[0])

# Values above 90th percentile are outliers
limit = np.percentile(matrix, 90)
outliers = matrix[matrix > limit]
print("\n90th percentile:", limit)
print("Values above 90th percentile:", outliers)

# Broadcasting: calculate 10% tax for each store
tax_rates = np.array([0.10, 0.10, 0.10, 0.10])
with_tax = matrix * (1 + tax_rates)
print("\nFirst 5 rows after adding 10% tax:")
print(with_tax[:5])

# Replace one invalid value with the median of its store
matrix = matrix.astype(float)
matrix[0, 0] = np.nan
for column in range(matrix.shape[1]):
    median = np.nanmedian(matrix[:, column])
    matrix[np.isnan(matrix[:, column]), column] = median
print("\nMatrix after replacing invalid value with column median:")
print(matrix[:5])
