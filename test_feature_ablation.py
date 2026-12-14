
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score

# Load dataset and original assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
original = pd.read_csv("research_cluster_assignments.csv")

if len(df) != len(original):
    raise ValueError("Dataset and cluster assignments do not match.")

# Select all 256 TF-IDF features
tfidf_columns = [c for c in df.columns if c.startswith("tfidf_")]

# Remove only the mental and health features
removed = ["tfidf_mental", "tfidf_health"]
remaining = [c for c in tfidf_columns if c not in removed]

X = df[remaining].fillna(0).to_numpy()

# Recluster using the remaining 254 features
model = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

new_clusters = model.fit_predict(X)

# Compare new and original cluster assignments
ari = adjusted_rand_score(original["cluster"], new_clusters)

silhouette = silhouette_score(
    X,
    new_clusters,
    sample_size=1500,
    random_state=42
)

print("\nFEATURE ABLATION EXPERIMENT")
print("=" * 45)

print(f"Original features: {len(tfidf_columns)}")
print(f"Removed features: {removed}")
print(f"Remaining features: {len(remaining)}")

print("\nNew cluster sizes:")
print(pd.Series(new_clusters).value_counts().sort_index())

print(f"\nAdjusted Rand Index: {ari:.4f}")
print(f"New silhouette score: {silhouette:.4f}")

print("\nAnalysis complete!")
