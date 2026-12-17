
import pandas as pd
import numpy as np

# Load the original research dataset
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")

# Select the original 256 TF-IDF features
tfidf_columns = [c for c in df.columns if c.startswith("tfidf_")]
X = df[tfidf_columns].fillna(0).to_numpy()

# Calculate the length (L2 norm) of each post's TF-IDF vector
row_norms = np.linalg.norm(X, axis=1)

print("\nORIGINAL TF-IDF NORMALIZATION")
print("=" * 45)
print(f"Posts analyzed: {len(X)}")
print(f"TF-IDF features: {len(tfidf_columns)}")
print(f"Average vector norm: {np.mean(row_norms):.4f}")
print(f"Minimum vector norm: {np.min(row_norms):.4f}")
print(f"Maximum vector norm: {np.max(row_norms):.4f}")
print(f"Standard deviation: {np.std(row_norms):.4f}")

print("\nINTERPRETATION")
if np.allclose(row_norms, 1.0, atol=0.01):
    print("The original TF-IDF vectors appear to already be L2-normalized.")
else:
    print("The original TF-IDF vectors are not all L2-normalized.")
