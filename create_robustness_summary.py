
import matplotlib.pyplot as plt

# Agreement with the original KMeans clustering
experiments = [
    "Alternative representation",
    "Hierarchical clustering",
    "Feature ablation",
    "Controlled feature ablation"
]

ari_scores = [
    0.0888,
    -0.0010,
    -0.0068,
    -0.0298
]

fig, ax = plt.subplots(figsize=(10, 5))

bars = ax.barh(experiments, ari_scores)

ax.axvline(
    0,
    linewidth=1,
    linestyle="--"
)

ax.set_title(
    "How Stable Were the Clustering Results?",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Adjusted Rand Index (ARI)")
ax.set_ylabel("Robustness Experiment")

ax.set_xlim(-0.05, 0.12)

for bar, score in zip(bars, ari_scores):
    ax.text(
        score + 0.003,
        bar.get_y() + bar.get_height() / 2,
        f"{score:.4f}",
        va="center"
    )

fig.text(
    0.5,
    0.02,
    "ARI measures agreement with the original clustering. "
    "Values near zero indicate little agreement.",
    ha="center",
    fontsize=9
)

plt.tight_layout(rect=[0, 0.08, 1, 1])

plt.savefig(
    "robustness_summary.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Robustness summary saved as robustness_summary.png")
