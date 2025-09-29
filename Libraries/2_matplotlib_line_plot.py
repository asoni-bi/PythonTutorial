# Line Plot
# Line plots are useful for visualizing changes over a continuous range, such as time series data.
# Example: Plotting gene expression levels over time.

import matplotlib.pyplot as plt

time_points = [0, 1, 2, 3, 4, 5]
expression_levels = [5.1, 5.3, 5.0, 4.8, 5.2, 5.4]

# Create a line plot
plt.figure(figsize=(8, 5))
plt.plot(time_points, expression_levels, marker='o', linestyle='-', color='m', label='Gene A')
plt.xlabel('Time (hours)')
plt.ylabel('Expression Level')
plt.title('Gene Expression Over Time')
plt.legend()
plt.grid(True)
plt.show()
