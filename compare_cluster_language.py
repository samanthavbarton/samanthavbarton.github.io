
import pandas as pd

# Load original dataset and cluster assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
assignments = pd.read_csv("research_cluster_assignments.csv")

if len(df) != len(assignments):
    raise ValueError("Dataset and cluster assignments do not match.")

# Attach cluster labels
df["cluster"] = assignments["cluster"].values

# Identify TF-IDF features
tfidf_columns = [c for c in df.columns if c.startswith("tfidf_")]

# Calculate average feature values in each cluster
cluster_means = df.groupby("cluster")[tfidf_columns].mean()

# Display the strongest terms within each cluster
print("\nLANGUAGE PATTERNS BY CLUSTER")
print("=" * 50)

for cluster in sorted(cluster_means.index):
    top_terms = cluster_means.loc[cluster].sort_values(
        ascending=False
    ).head(20)

    print(f"\nCLUSTER {cluster}:")
    print("-" * 30)

    for term, score in top_terms.items():
        print(f"{term.replace('tfidf_', ''):25s} {score:.4f}")

# Find terms with the greatest difference between clusters
differences = cluster_means.loc[0] - cluster_means.loc[1]

print("\nTERMS THAT MOST DISTINGUISH THE CLUSTERS")
print("=" * 50)

print("\nMore prominent in Cluster 0:")
for term, score in differences.sort_values(ascending=False).head(15).items():
    print(f"{term.replace('tfidf_', ''):25s} {score:.4f}")

print("\nMore prominent in Cluster 1:")
for term, score in differences.sort_values().head(15).items():
    print(f"{term.replace('tfidf_', ''):25s} {abs(score):.4f}")

print("\nAnalysis complete!")
