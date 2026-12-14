
import pandas as pd
import numpy as np

from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

from scipy.stats import mannwhitneyu

# Load original dataset and cluster assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
clusters = pd.read_csv("research_cluster_assignments.csv")

if len(df) != len(clusters):
    raise ValueError("Dataset and cluster assignments do not match.")

df = df.copy()
df["cluster"] = clusters["cluster"].to_numpy()

# Compare post length between clusters
group0 = df[df["cluster"] == 0]["n_words"]
group1 = df[df["cluster"] == 1]["n_words"]

print("\nPOST LENGTH COMPARISON")
print("=" * 50)

print(f"Cluster 0 average: {group0.mean():.2f} words")
print(f"Cluster 1 average: {group1.mean():.2f} words")
print(f"Cluster 0 median: {group0.median():.2f} words")
print(f"Cluster 1 median: {group1.median():.2f} words")

test = mannwhitneyu(group0, group1, alternative="two-sided")
print(f"\nMann-Whitney p-value: {test.pvalue:.8g}")

# Test how well word count alone predicts cluster membership
X = df[["n_words"]]
y = df["cluster"]

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(class_weight="balanced", max_iter=1000)
)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

scores = cross_val_score(
    model,
    X,
    y,
    cv=cv,
    scoring="roc_auc"
)

print("\nPREDICTIVE POWER OF POST LENGTH ALONE")
print("=" * 50)
print(f"Average cross-validation ROC-AUC: {scores.mean():.4f}")
print(f"Standard deviation: {scores.std():.4f}")

print("\nInterpretation:")
print("0.50 = no better than chance")
print("1.00 = perfect separation")

# Save summary
summary = pd.DataFrame({
    "cluster": [0, 1],
    "average_words": [group0.mean(), group1.mean()],
    "median_words": [group0.median(), group1.median()],
    "number_of_posts": [len(group0), len(group1)]
})

summary.to_csv("post_length_analysis.csv", index=False)

print("\nAnalysis complete!")
print("Saved results to post_length_analysis.csv")
