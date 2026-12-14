
import pandas as pd
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.preprocessing import normalize
from sklearn.metrics import adjusted_rand_score, silhouette_score

# Load dataset and original cluster assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
original = pd.read_csv("research_cluster_assignments.csv")

if len(df) != len(original):
    raise ValueError("Dataset and cluster assignments do not match.")

texts = df["post"].fillna("").astype(str)

# Create a fresh TF-IDF representation of the original posts
vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    max_features=2000,
    min_df=5,
    max_df=0.85,
    sublinear_tf=True
)

X = vectorizer.fit_transform(texts)

# Normalize each post vector to unit length
X_normalized = normalize(X, norm="l2")

# Run KMeans with the same number of clusters
model = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

new_clusters = model.fit_predict(X_normalized)

# Compare original and new assignments
ari = adjusted_rand_score(
    original["cluster"],
    new_clusters
)

silhouette = silhouette_score(
    X_normalized,
    new_clusters,
    sample_size=1500,
    random_state=42
)

print("\nLENGTH-NORMALIZED CLUSTERING")
print("=" * 55)

print(f"Posts analyzed: {len(df)}")
print(f"Original clusters: 2")
print(f"New cluster sizes: {np.bincount(new_clusters)}")

print(f"\nAdjusted Rand Index: {ari:.4f}")
print(f"New silhouette score: {silhouette:.4f}")

print("\nInterpretation of Adjusted Rand Index:")
print("1.00 = identical clustering")
print("0.00 = agreement comparable to random assignments")
print("Negative = less agreement than expected by chance")

# Save new assignments
results = pd.DataFrame({
    "post_id": range(len(df)),
    "original_cluster": original["cluster"],
    "normalized_cluster": new_clusters
})

results.to_csv(
    "length_normalized_cluster_assignments.csv",
    index=False
)

print("\nAnalysis complete!")
print("Saved length_normalized_cluster_assignments.csv")
