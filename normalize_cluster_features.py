
import pandas as pd

# Load original dataset and cluster assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
clusters = pd.read_csv("research_cluster_assignments.csv")

if len(df) != len(clusters):
    raise ValueError("Dataset and cluster assignments do not match.")

# Attach cluster labels without modifying the original data
df = df.copy()
df["cluster"] = clusters["cluster"].to_numpy()

# Linguistic measures to normalize
features = [
    "liwc_anxiety",
    "liwc_sadness",
    "liwc_anger",
    "liwc_negative_emotion",
    "liwc_positive_emotion",
    "liwc_social_processes",
    "liwc_insight",
    "liwc_cognitive"
]

# Keep available features
features = [f for f in features if f in df.columns]

# Calculate feature values per 100 words
for feature in features:
    df[feature + "_per_100_words"] = (
        df[feature] / df["n_words"].clip(lower=1) * 100
    )

normalized_features = [
    feature + "_per_100_words" for feature in features
]

# Compare normalized averages
comparison = df.groupby("cluster")[normalized_features].mean().T

print("\nNORMALIZED LANGUAGE COMPARISON")
print("=" * 65)
print(comparison.round(4).to_string())

# Save results
comparison.to_csv("normalized_cluster_comparison.csv")

print("\nAnalysis complete!")
print("Saved results to normalized_cluster_comparison.csv")
