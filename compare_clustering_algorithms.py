
import pandas as pd
import numpy as np

from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import adjusted_rand_score, silhouette_score

# Load original dataset and original KMeans assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
original = pd.read_csv("research_cluster_assignments.csv")

if len(df) != len(original):
    raise ValueError("Dataset and cluster assignments do not match.")

# Use the exact same 256 TF-IDF features
tfidf_columns = [c for c in df.columns if c.startswith("tfidf_")]
X = df[tfidf_columns].fillna(0).to_numpy()

# Confirm the original vectors are normalized
norms = np.linalg.norm(X, axis=1)
print(f"Average TF-IDF vector norm: {norms.mean():.4f}")

# Run hierarchical clustering with two clusters
model = AgglomerativeClustering(
    n_clusters=2,
    metric="cosine",
    linkage="average"
)

new_clusters = model.fit_predict(X)

# Compare the new assignments with the original KMeans assignments
ari = adjusted_rand_score(original["cluster"], new_clusters)

# Evaluate how well separated the new clusters are
silhouette = silhouette_score(
    X,
    new_clusters,
    metric="cosine",
    sample_size=1500,
    random_state=42
)

print("\nCLUSTERING ALGORITHM COMPARISON")
print("=" * 45)

print(f"Posts analyzed: {len(df)}")
print(f"Features used: {len(tfidf_columns)}")
print("\nOriginal KMeans cluster sizes:")
print(original["cluster"].value_counts().sort_index())

print("\nNew hierarchical cluster sizes:")
print(pd.Series(new_clusters).value_counts().sort_index())

print(f"\nAdjusted Rand Index: {ari:.4f}")
print(f"Hierarchical silhouette score: {silhouette:.4f}")

print("\nAnalysis complete!")

