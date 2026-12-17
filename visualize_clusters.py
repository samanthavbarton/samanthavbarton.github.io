
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import PCA

# Load the clustered narratives
posts = pd.read_csv("narrative_clusters_local.csv")

# Convert narratives into TF-IDF numerical features
vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    max_features=1000
)

X = vectorizer.fit_transform(
    posts["main_narrative"].fillna("")
)

# Reduce the data to two dimensions using PCA
pca = PCA(n_components=2)

coordinates = pca.fit_transform(
    X.toarray()
)

# Add the coordinates to the dataset
posts["x"] = coordinates[:, 0]
posts["y"] = coordinates[:, 1]

# Create the visualization
plt.figure(figsize=(10, 7))

for cluster in sorted(posts["cluster"].unique()):

    cluster_posts = posts[posts["cluster"] == cluster]

    plt.scatter(
        cluster_posts["x"],
        cluster_posts["y"],
        label=f"Cluster {cluster}",
        s=120
    )

    # Label each point with its post ID
    for _, row in cluster_posts.iterrows():
        plt.annotate(
            f"Post {row['id']}",
            (row["x"], row["y"]),
            xytext=(6, 6),
            textcoords="offset points"
        )

# Add chart details
plt.title("Mental-Health Narrative Clusters")
plt.xlabel("PCA Component 1")
plt.ylabel("PCA Component 2")
plt.legend(title="Narrative Groups")
plt.grid(alpha=0.3)

plt.tight_layout()

# Save the visualization
plt.savefig("narrative_clusters_visualization.png", dpi=300)

# Display the visualization
plt.show()

print("\nVisualization complete!")
print("Saved as narrative_clusters_visualization.png")
