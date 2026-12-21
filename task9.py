import numpy as np

marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 79],
    [55, 65, 70]
])

print(marks)
print("Shape:", marks.shape)
print("Dtype:", marks.dtype)
print("Size:", marks.size)

print("\nFirst two students:")
print(marks[0:2])

print("\nLast subject:")
print(marks[:, -1])

print("\nStudent averages:", marks.mean(axis=1))
print("Subject averages:", marks.mean(axis=0))

print("\nWith +5 grace marks:")
print(marks + 5)

weights = np.array([0.3, 0.3, 0.4])
print("\nWeighted scores:", np.dot(marks, weights))

print("\nReshape 12 to 3x4:")
print(np.arange(12).reshape(3, 4))