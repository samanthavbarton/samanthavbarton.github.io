
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Load the clustered dataset
posts = pd.read_csv("narrative_clusters_local.csv")

# Convert the narratives into TF-IDF features
vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    max_features=1000
)

X = vectorizer.fit_transform(
    posts["main_narrative"].fillna("")
)

# Get the vocabulary
terms = vectorizer.get_feature_names_out()

print("\nCLUSTER WORD ANALYSIS")
print("=" * 40)

# Identify the strongest terms in each cluster
for cluster in sorted(posts["cluster"].unique()):

    # Convert the cluster selection into a NumPy array
    cluster_rows = (posts["cluster"] == cluster).to_numpy()

    # Calculate average TF-IDF scores for this cluster
    average_scores = X[cluster_rows].mean(axis=0).A1

    # Find the 10 strongest terms
    top_indices = average_scores.argsort()[-10:][::-1]

    print(f"\nCLUSTER {cluster}")
    print("-" * 40)

    for index in top_indices:
        if average_scores[index] > 0:
            print(f"{terms[index]}: {average_scores[index]:.3f}")

    # Display the narratives assigned to this cluster
    print("\nPosts assigned to this cluster:")

    for narrative in posts.loc[
        cluster_rows, "main_narrative"
    ]:
        print(f"- {narrative}")

print("\nAnalysis complete!")

