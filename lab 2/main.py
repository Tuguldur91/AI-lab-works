import numpy as np
import pandas as pd

# Entropy calculation function
def calculate_entropy(y):
    class_counts = np.bincount(y)
    probabilities = class_counts / len(y)
    entropy = -np.sum([p * np.log2(p) for p in probabilities if p > 0])
    return entropy

# Information gain function
def information_gain(y, y_left, y_right):
    n = len(y)
    parent_entropy = calculate_entropy(y)
    n_left, n_right = len(y_left), len(y_right)
    weighted_entropy = (n_left / n) * calculate_entropy(y_left) + (n_right / n) * calculate_entropy(y_right)
    return parent_entropy - weighted_entropy

# Split the dataset based on feature and value
def split_dataset(X, y, feature_index, threshold):
    left_mask = X[:, feature_index] <= threshold
    right_mask = X[:, feature_index] > threshold
    return X[left_mask], X[right_mask], y[left_mask], y[right_mask]

# Find the best feature and threshold for the split
def find_best_split(X, y):
    best_gain = -1
    best_feature, best_threshold = None, None
    
    for feature_index in range(X.shape[1]):
        thresholds = np.unique(X[:, feature_index])
        for threshold in thresholds:
            X_left, X_right, y_left, y_right = split_dataset(X, y, feature_index, threshold)
            if len(y_left) > 0 and len(y_right) > 0:
                gain = information_gain(y, y_left, y_right)
                if gain > best_gain:
                    best_gain, best_feature, best_threshold = gain, feature_index, threshold
    return best_feature, best_threshold

# Recursive tree-building function
class Node:
    def __init__(self, feature=None, threshold=None, left=None, right=None, value=None):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.value = value

def build_tree(X, y, depth=0, max_depth=5):
    num_samples, num_features = X.shape
    if depth >= max_depth or len(np.unique(y)) == 1:
        leaf_value = np.argmax(np.bincount(y))
        return Node(value=leaf_value)
    
    feature, threshold = find_best_split(X, y)
    if feature is None:
        leaf_value = np.argmax(np.bincount(y))
        return Node(value=leaf_value)
    
    X_left, X_right, y_left, y_right = split_dataset(X, y, feature, threshold)
    left_child = build_tree(X_left, y_left, depth + 1, max_depth)
    right_child = build_tree(X_right, y_right, depth + 1, max_depth)
    return Node(feature=feature, threshold=threshold, left=left_child, right=right_child)

# Predict function to traverse the decision tree
def predict_tree(node, x):
    if node.value is not None:
        return node.value
    if x[node.feature] <= node.threshold:
        return predict_tree(node.left, x)
    else:
        return predict_tree(node.right, x)

# Predict on a dataset
def predict(X, tree):
    return [predict_tree(tree, x) for x in X]

# Sample usage with a dataset
# Load your dataset (replace 'loan_data.csv' with the path to your CSV)
data = pd.read_csv('D:\Download\loan_data.csv')
# Assume target is in the last column
X = data.iloc[:, :-1].values
y = data.iloc[:, -1].values

# Build tree and predict
tree = build_tree(X, y, max_depth=5)
predictions = predict(X, tree)

# Print the predictions
print(predictions)
