import numpy as np

data_input = [('name', "S10"), ('class', int), ('height', float)]
student_details = [('James', 5, 48.5), ('Nail', 6, 52.5), ('Paul', 5, 42.10), ('Pit', 5, 40.11)]
students = np.array(student_details, dtype=data_input)
print("Original Array:")
print(students)
print("\nSort by height:")
print(np.sort(students, order='height'))