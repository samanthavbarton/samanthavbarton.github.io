
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Load the research dataset
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")

# Use only the precomputed TF-IDF features.
# Exclude usernames, original post text, and other personal information.
tfidf_columns = [
    column for column in df.columns
    if column.startswith("tfidf_")
]

if not tfidf_columns:
    raise ValueError("No TF-IDF feature columns were found.")

X = df[tfidf_columns].fillna(0)

print("\nMENTAL HEALTH NARRATIVE CLUSTERING")
print("=" * 45)
print(f"Posts loaded: {len(df)}")
print(f"TF-IDF features: {len(tfidf_columns)}")

# Compare cluster counts from 2 through 8
print("\nCOMPARING CLUSTER COUNTS")
print("-" * 45)

scores = {}

for k in range(2, 9):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X)

    score = silhouette_score(
        X,
        labels,
        metric="cosine",
        sample_size=min(1000, len(X)),
        random_state=42
    )

    scores[k] = score

    print(f"{k} clusters: silhouette score = {score:.4f}")

# Select the highest-scoring option for an initial exploration
best_k = max(scores, key=scores.get)

print(f"\nBest exploratory cluster count: {best_k}")

# Run the final clustering model
final_model = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)

df["cluster"] = final_model.fit_predict(X)

# Display cluster sizes and their most prominent terms
print("\nCLUSTER RESULTS")
print("=" * 45)

for cluster_number in range(best_k):
    cluster_size = (df["cluster"] == cluster_number).sum()

    print(f"\nCLUSTER {cluster_number}")
    print(f"Number of posts: {cluster_size}")
    print("-" * 35)

    center = final_model.cluster_centers_[cluster_number]

    top_indices = center.argsort()[-10:][::-1]

    print("Most prominent terms:")

    for index in top_indices:
        print(f"- {tfidf_columns[index]}")

# Save only anonymous row numbers and cluster assignments.
# Do not include original post text or usernames.
results = pd.DataFrame({
    "post_number": range(1, len(df) + 1),
    "cluster": df["cluster"]
})

results.to_csv("research_cluster_assignments.csv", index=False)

print("\nAnalysis complete!")
print("Saved anonymous results to research_cluster_assignments.csv")
