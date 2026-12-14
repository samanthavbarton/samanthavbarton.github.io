
import pandas as pd

# Load the original dataset and anonymous cluster assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
clusters = pd.read_csv("research_cluster_assignments.csv")

# Match each post to its cluster using the original row order
if len(df) != len(clusters):
    raise ValueError("The datasets have different numbers of rows.")

df["cluster"] = clusters["cluster"].to_numpy()

# Variables to compare
features = [
    "sent_neg",
    "sent_neu",
    "sent_pos",
    "sent_compound",
    "liwc_anxiety",
    "liwc_sadness",
    "liwc_anger",
    "liwc_negative_emotion",
    "liwc_positive_emotion",
    "liwc_social_processes",
    "liwc_insight",
    "liwc_cognitive",
    "isolation_total",
    "economic_stress_total",
    "substance_use_total",
    "suicidality_total",
    "n_words",
    "n_chars",
    "n_unique_words"
]

# Keep only features available in the dataset
features = [column for column in features if column in df.columns]

# Calculate average values for each cluster
comparison = df.groupby("cluster")[features].mean().T

print("\nCLUSTER COMPARISON")
print("=" * 65)
print(comparison.round(4).to_string())

# Calculate the difference between clusters
if 0 in comparison.columns and 1 in comparison.columns:
    comparison["difference (Cluster 1 - Cluster 0)"] = (
        comparison[1] - comparison[0]
    )

    print("\n\nDIFFERENCES BETWEEN CLUSTERS")
    print("=" * 65)
    print(
        comparison[["difference (Cluster 1 - Cluster 0)"]]
        .sort_values(
            by="difference (Cluster 1 - Cluster 0)",
            key=abs,
            ascending=False
        )
        .round(4)
        .to_string()
    )

# Save the comparison
comparison.to_csv("research_cluster_comparison.csv")

print("\n\nAnalysis complete!")
print("Saved results to research_cluster_comparison.csv")
