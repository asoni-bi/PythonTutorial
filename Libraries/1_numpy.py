import numpy as np

# data of expression of 5 genes in 6 samples
expression_data = np.array([[5.1, 4.9, 5.3, 5.0, 5.2, 4.8],
                            [7.8, 7.7, 7.9, 8.0, 7.6, 7.8],
                            [3.3, 3.2, 3.1, 3.4, 3.5, 3.3],
                            [6.5, 6.4, 6.6, 6.7, 6.5, 6.4],
                            [2.9, 3.0, 2.8, 2.7, 2.9, 3.1]])
# calculations for each gene's samples
# mean_data = [round(np.mean(gene), 2) for gene in expression_data]
# std_dev_data = [round(np.std(gene), 2) for gene in expression_data]

mean_data = np.round(np.mean(expression_data, axis=1), 2)
std_dev_data = np.round(np.std(expression_data, axis=1), 2)

print("Mean expression of each gene across 6 samples: " + str(mean_data))
print("Standard deviation of expression of each gene: " + str(std_dev_data))

print()
# calculations for all the genes for all samples
mean_all = np.round(np.mean(expression_data), 2)
std_dev_all = np.round(np.std(expression_data), 2)

print("Mean all: " + str(mean_all))
print("Std dev all: " + str(std_dev_all))

# calculation for each sample for all different genes
mean_by_sample = np.round(np.mean(expression_data, axis=0), 2)
std_dev_by_sample = np.round(np.std(expression_data, axis=0), 2)

print()
print("Mean for expressions of all genes for each sample: " + str(mean_by_sample))
print("Std dev for expressions of all genes for each sample: " + str(std_dev_by_sample))



