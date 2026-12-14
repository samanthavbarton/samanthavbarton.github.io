
import pandas as pd
import numpy as np

from sklearn.cluster import KMeans
from sklearn.preprocessing import normalize
from sklearn.metrics import adjusted_rand_score, silhouette_score

# Load dataset and original assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
original = pd.read_csv("research_cluster_assignments.csv")

if len(df) != len(original):
    raise ValueError("Dataset and cluster assignments do not match.")

# Get original TF-IDF features
columns = [c for c in df.columns if c.startswith("tfidf_")]
X_original = df[columns].fillna(0).to_numpy()

# Remove the two features
removed = ["tfidf_mental", "tfidf_health"]
remaining = [c for c in columns if c not in removed]

X_reduced = df[remaining].fillna(0).to_numpy()

# Normalize the reduced vectors again
X_reduced = normalize(X_reduced, norm="l2")

# Re-run original KMeans to check reproducibility
original_model = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)
baseline_clusters = original_model.fit_predict(X_original)

# Run KMeans on reduced, normalized features
reduced_model = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)
reduced_clusters = reduced_model.fit_predict(X_reduced)

# Compare results
baseline_ari = adjusted_rand_score(
    original["cluster"], baseline_clusters
)

ablation_ari = adjusted_rand_score(
    original["cluster"], reduced_clusters
)

silhouette = silhouette_score(
    X_reduced,
    reduced_clusters,
    metric="cosine",
    sample_size=1500,
    random_state=42
)

print("\nCONTROLLED FEATURE ABLATION")
print("=" * 45)

print(f"Original features: {len(columns)}")
print(f"Remaining features: {len(remaining)}")

print("\nBaseline reproducibility ARI:")
print(f"{baseline_ari:.4f}")

print("\nNormalized ablation cluster sizes:")
print(pd.Series(reduced_clusters).value_counts().sort_index())

print("\nAblation agreement with original:")
print(f"{ablation_ari:.4f}")

print("\nCosine silhouette score:")
print(f"{silhouette:.4f}")

print("\nAnalysis complete!")
