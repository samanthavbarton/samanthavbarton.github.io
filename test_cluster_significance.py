
import pandas as pd
from scipy.stats import mannwhitneyu

# Load dataset and cluster assignments
df = pd.read_csv("mentalhealth_2018_features_tfidf_256.csv")
clusters = pd.read_csv("research_cluster_assignments.csv")

if len(df) != len(clusters):
    raise ValueError("Dataset and cluster assignments do not match.")

df = df.copy()
df["cluster"] = clusters["cluster"].to_numpy()

# Features to test
features = [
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
    "n_words"
]

results = []

group0 = df[df["cluster"] == 0]
group1 = df[df["cluster"] == 1]

for feature in features:
    x = group0[feature].dropna()
    y = group1[feature].dropna()

    if len(x) == 0 or len(y) == 0:
        continue

    test = mannwhitneyu(x, y, alternative="two-sided")

    # Rank-biserial effect size
    effect_size = (2 * test.statistic) / (len(x) * len(y)) - 1

    results.append({
        "feature": feature,
        "cluster_0_mean": x.mean(),
        "cluster_1_mean": y.mean(),
        "cluster_0_median": x.median(),
        "cluster_1_median": y.median(),
        "p_value": test.pvalue,
        "effect_size": effect_size
    })

results = pd.DataFrame(results)

# Benjamini-Hochberg correction for multiple comparisons
results = results.sort_values("p_value").reset_index(drop=True)

m = len(results)
results["adjusted_p_value"] = [
    min(1, results.loc[i, "p_value"] * m / (i + 1))
    for i in range(m)
]

# Enforce monotonic adjusted p-values
for i in range(m - 2, -1, -1):
    results.loc[i, "adjusted_p_value"] = min(
        results.loc[i, "adjusted_p_value"],
        results.loc[i + 1, "adjusted_p_value"]
    )

print("\nSTATISTICAL CLUSTER COMPARISON")
print("=" * 85)
print(results.round(4).to_string(index=False))

results.to_csv("cluster_significance_results.csv", index=False)

print("\nAnalysis complete!")
print("Saved results to cluster_significance_results.csv")
