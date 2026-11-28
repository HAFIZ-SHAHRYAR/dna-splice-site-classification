
from ucimlrepo import fetch_ucirepo
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split

# Download the DNA dataset
dataset = fetch_ucirepo(id=69)

X = dataset.data.features
y = dataset.data.targets["class"]

# Convert DNA letters into numerical features
encoder = OneHotEncoder(handle_unknown="ignore")
X_encoded = encoder.fit_transform(X)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X_encoded,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Display the results
print("DATASET SPLITTING RESULTS")
print("-------------------------")

print("Complete dataset:", X_encoded.shape)
print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

print("\nTraining class distribution:")
print(y_train.value_counts())

print("\nTesting class distribution:")
print(y_test.value_counts())
