
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

# Read the AI-analyzed dataset
posts = pd.read_csv("analyzed_posts.csv")

# Check that the dataset contains narratives
if posts.empty or posts["main_narrative"].isna().all():
    raise ValueError("No narratives found in analyzed_posts.csv")

# Convert narratives into numerical representations
vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    max_features=1000
)

X = vectorizer.fit_transform(
    posts["main_narrative"].fillna("")
)

# Group narratives into two clusters
n_clusters = min(2, len(posts))

kmeans = KMeans(
    n_clusters=n_clusters,
    random_state=42,
    n_init=10
)

posts["cluster"] = kmeans.fit_predict(X)

# Save the results
posts.to_csv("narrative_clusters_local.csv", index=False)

# Display a summary
print("\nNarrative clustering complete!")
print(f"Posts analyzed: {len(posts)}")
print(f"Number of clusters: {n_clusters}")

for cluster in sorted(posts["cluster"].unique()):
    print(f"\nCluster {cluster}:")
    for narrative in posts.loc[
        posts["cluster"] == cluster, "main_narrative"
    ]:
        print(f"- {narrative}")

print("\nSaved results to narrative_clusters_local.csv")
