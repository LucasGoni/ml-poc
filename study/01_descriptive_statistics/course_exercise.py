# Given a CSV of student exam grades across multiple subjects, compute:
# - mean, median, and mode of all grades
# - population variance and standard deviation
# - z-score for each grade
# - verify Chebyshev's theorem for k=2 and k=3
# The total number of records is not assumed known -- it must be calculated from the data.
#
# Course reference: docs/intro.md (theory), docs/resumen_examen.md Section 1 (worked examples)

import pandas as pd
from collections import Counter

data = pd.read_csv('data/student_grades.csv')
grades = data['grade'].tolist()
n = len(grades)
print("Total grades:", n)

# mean: sum of all values divided by count
mean = sum(grades) / n
print("Mean:", round(mean, 4))

# median: middle value of the sorted list
sorted_grades = sorted(grades)
if n % 2 == 1:
    median = sorted_grades[n // 2]
else:
    median = (sorted_grades[n // 2 - 1] + sorted_grades[n // 2]) / 2
print("Median:", median)

# mode: most frequent value -- if there is a tie, all tied values are valid answers
counts = Counter(grades)
max_frequency = max(counts.values())
modes = [value for value, freq in counts.items() if freq == max_frequency]
print("Mode:", modes)

# variance (population): average squared deviation from the mean
variance = sum((x - mean) ** 2 for x in grades) / n
print("Variance:", round(variance, 4))

# standard deviation: square root of variance, back in the original units
std_dev = variance ** 0.5
print("Standard deviation:", round(std_dev, 4))

# z-scores: how many standard deviations each grade is from the mean
# property: the z-scores always have mean=0 and std=1
z_scores = [(x - mean) / std_dev for x in grades]
print("\nZ-scores (grade -> z):")
for grade, z in zip(grades, z_scores):
    print(f"  {grade} -> {round(z, 4)}")

# Chebyshev's theorem: for any k >= 1, at least (1 - 1/k^2) of values
# fall within k standard deviations of the mean -- regardless of distribution shape
print("\nChebyshev verification:")
for k in [2, 3]:
    lower = mean - k * std_dev
    upper = mean + k * std_dev
    within = sum(1 for x in grades if lower <= x <= upper)
    guarantee = 1 - 1 / k ** 2
    actual = within / n
    print(f"  k={k}: guaranteed >= {guarantee * 100:.0f}% | "
          f"actual = {within}/{n} = {round(actual * 100, 1)}%")
