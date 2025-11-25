import math

# Dataset
data = [
    ['Male', 'Yes', 0, 'Graduate', 'No', 572000, 0, 11000000, 360.0, 1.0, 'Urban', 'Approved'],
    ['Male', 'Yes', 1, 'Graduate', 'No', 307600, 150000, 12600000, 360.0, 1.0, 'Urban', 'Approved'],
    ['Male', 'Yes', 2, 'Graduate', 'No', 500000, 180000, 20800000, 360.0, 1.0, 'Urban', 'Approved'],
    ['Male', 'Yes', 2, 'Graduate', 'No', 234000, 254600, 10000000, 360.0, 1.0, 'Urban', 'Approved'],
    ['Male', 'No', 0, 'Not Graduate', 'No', 327600, 0, 7800000, 360.0, 1.0, 'Urban', 'Approved'],
    ['Male', 'Yes', 0, 'Not Graduate', 'Yes', 216500, 342200, 15200000, 360.0, 1.0, 'Urban', 'Approved'],
    ['Female', 'No', 1, 'Not Graduate', 'No', 222600, 0, 5900000, 360.0, 1.0, 'Semiurban', 'Rejected'],
    ['Male', 'Yes', 2, 'Not Graduate', 'No', 388100, 0, 14700000, 360.0, 0.0, 'Rural', 'Rejected'],
    ['Male', 'Yes', 2, 'Graduate', 'NaN', 1363300, 0, 28000000, 240.0, 1.0, 'Urban', 'Approved'],
    ['Male', 'No', 0, 'Not Graduate', 'No', 240000, 240000, 12300000, 360.0, 1.0, 'Semiurban', 'Approved'],
]

# Column names
columns = ['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed',
           'Applicant_Income', 'Coapplicant_Income', 'Loan_Amount', 'Term',
           'Credit_History', 'Area', 'Loan_Status']


# Function to calculate entropy
def calculate_entropy(data, target_index):
    labels = [row[target_index] for row in data]
    total = len(labels)
    label_counts = {}
    
    for label in labels:
        label_counts[label] = label_counts.get(label, 0) + 1

    entropy = 0
    for count in label_counts.values():
        p = count / total
        entropy -= p * math.log2(p)
    return entropy


# Function to calculate information gain
def information_gain(data, feature_index, target_index):
    total_entropy = calculate_entropy(data, target_index)
    total_samples = len(data)
    
    # Partition data by unique values of the feature
    partitions = {}
    for row in data:
        feature_value = row[feature_index]
        if feature_value not in partitions:
            partitions[feature_value] = []
        partitions[feature_value].append(row)
    
    # Calculate weighted entropy for each partition
    weighted_entropy = 0
    for subset in partitions.values():
        subset_entropy = calculate_entropy(subset, target_index)
        weighted_entropy += (len(subset) / total_samples) * subset_entropy
    
    return total_entropy - weighted_entropy


# Function to find the best split
def find_best_split(data, target_index):
    best_feature = None
    max_gain = -float('inf')

    for feature_index in range(len(data[0])):
        if feature_index == target_index:
            continue
        gain = information_gain(data, feature_index, target_index)
        if gain > max_gain:
            max_gain = gain
            best_feature = feature_index

    return best_feature


# Recursive function to build the tree
def build_tree(data, target_index, features):
    # Base case: if all data belongs to one class, return the class
    target_values = [row[target_index] for row in data]
    if len(set(target_values)) == 1:
        return target_values[0]

    # If no features left to split, return the most common class
    if len(features) == 0:
        return max(set(target_values), key=target_values.count)

    # Find the best feature to split on
    best_feature = find_best_split(data, target_index)
    tree = {columns[best_feature]: {}}

    # Partition data by the best feature and build subtrees
    partitions = {}
    for row in data:
        feature_value = row[best_feature]
        if feature_value not in partitions:
            partitions[feature_value] = []
        partitions[feature_value].append(row)

    for value, subset in partitions.items():
        subtree = build_tree(subset, target_index, features - {best_feature})
        tree[columns[best_feature]][value] = subtree

    return tree


# Build the decision tree
target_index = len(data[0]) - 1
features = set(range(len(data[0]) - 1))
decision_tree = build_tree(data, target_index, features)

# Print the decision tree
import pprint
pprint.pprint(decision_tree)



