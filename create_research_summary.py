
import matplotlib.pyplot as plt

# Aggregate results from the research experiments
clusters = ["Cluster 0", "Cluster 1"]

post_counts = [2954, 406]
average_words = [261.41, 162.29]
average_sentiment = [-0.2649, -0.0226]

silhouette_score = 0.0538
total_posts = sum(post_counts)

# Create a two-panel research summary
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

fig.suptitle(
    "Mental-Health Narrative Mapper",
    fontsize=17,
    fontweight="bold"
)

# Panel 1: Cluster distribution
axes[0].bar(clusters, post_counts)
axes[0].set_title("Distribution of Posts")
axes[0].set_ylabel("Number of Posts")
axes[0].set_ylim(0, max(post_counts) * 1.2)

for i, value in enumerate(post_counts):
    percentage = value / total_posts * 100
    axes[0].text(
        i,
        value + 35,
        f"{value:,} ({percentage:.1f}%)",
        ha="center"
    )

# Panel 2: Average post length
axes[1].bar(clusters, average_words)
axes[1].set_title("Average Post Length")
axes[1].set_ylabel("Average Number of Words")

for i, value in enumerate(average_words):
    axes[1].text(
        i,
        value + 5,
        f"{value:.1f}",
        ha="center"
    )

# Add research context below the charts
fig.text(
    0.5,
    0.12,
    f"Dataset: {total_posts:,} historical Reddit posts | "
    f"Average sentiment: {average_sentiment[0]:.3f} (Cluster 0), "
    f"{average_sentiment[1]:.3f} (Cluster 1)",
    ha="center",
    fontsize=9
)

fig.text(
    0.5,
    0.065,
    f"Initial clustering silhouette score: {silhouette_score:.4f} "
    f"| Weak cluster separation",
    ha="center",
    fontsize=10,
    fontweight="bold"
)

fig.text(
    0.5,
    0.025,
    "Exploratory analysis. Clusters are computational groupings, "
    "not established psychological or narrative categories.",
    ha="center",
    fontsize=8
)

plt.tight_layout(rect=[0, 0.17, 1, 0.91])

plt.savefig(
    "research_summary.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Research summary saved as research_summary.png")
