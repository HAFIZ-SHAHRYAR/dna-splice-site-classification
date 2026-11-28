from ucimlrepo import fetch_ucirepo

# Download the real DNA splice-junction dataset
dataset = fetch_ucirepo(id=69)

# Separate DNA features from their class labels
X = dataset.data.features
y = dataset.data.targets

print("DNA SPLICE-SITE DATASET")
print("-----------------------")

print("Features shape:", X.shape)
print("Target shape:", y.shape)

print("\nFirst five DNA sequences:")
print(X.head())

print("\nFirst five labels:")
print(y.head())
# Count how many examples belong to each class
print("\nNumber of sequences in each class:")
print(y["class"].value_counts())

# Calculate the percentage of each class
print("\nClass distribution (%):")
print(y["class"].value_counts(normalize=True) * 100)