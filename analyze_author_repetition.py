
import pandas as pd

# Load the dataset and original cluster assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
clusters = pd.read_csv("research_cluster_assignments.csv")

if len(df) != len(clusters):
    raise ValueError("Dataset and cluster assignments do not match.")

df["cluster"] = clusters["cluster"].values

# Count posts per author
author_counts = df["author"].value_counts()

print("\nAUTHOR REPETITION ANALYSIS")
print("=" * 45)

print(f"Total posts: {len(df)}")
print(f"Unique authors: {df['author'].nunique()}")
print(f"Authors with multiple posts: {(author_counts > 1).sum()}")
print(f"Authors with 5+ posts: {(author_counts >= 5).sum()}")
print(f"Authors with 10+ posts: {(author_counts >= 10).sum()}")

print("\nPOST CONTRIBUTION")
print(f"Posts from repeat authors: {author_counts[author_counts > 1].sum()}")
print(
    "Percentage of posts from repeat authors: "
    f"{author_counts[author_counts > 1].sum() / len(df) * 100:.2f}%"
)

print("\nMOST FREQUENT POST COUNTS")
print(author_counts.head(10).to_string())

# Examine how often the same author appears in each cluster
author_cluster = df.groupby(["author", "cluster"]).size().unstack(fill_value=0)

author_cluster["total_posts"] = author_cluster.sum(axis=1)
author_cluster["cluster_count"] = (
    (author_cluster.get(0, 0) > 0).astype(int)
    + (author_cluster.get(1, 0) > 0).astype(int)
)

print("\nREPEAT AUTHORS ACROSS CLUSTERS")
repeat_authors = author_cluster[author_cluster["total_posts"] > 1]

print(f"Repeat authors: {len(repeat_authors)}")
print(
    "Authors appearing in both clusters: "
    f"{(repeat_authors['cluster_count'] == 2).sum()}"
)
print(
    "Authors appearing in only one cluster: "
    f"{(repeat_authors['cluster_count'] == 1).sum()}"
)

print("\nAnalysis complete!")
