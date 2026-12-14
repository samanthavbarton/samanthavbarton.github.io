# Mental-Health Narrative Mapper: Research Log

## Dataset
- Source: Zenodo, 2018 Reddit mental-health dataset
- Subreddit: r/mentalhealth
- Posts analyzed: 3,360
- Date range: January 1 – April 20, 2018
- Unique authors: 3,360
- Text representation: 256 precomputed, L2-normalized TF-IDF features

## Initial clustering
- Algorithm: KMeans
- Clusters: 2
- Cluster 0: 2,954 posts
- Cluster 1: 406 posts
- Silhouette score: 0.0538

## Robustness experiments

### Alternative text representation
- Adjusted Rand Index: 0.0888
- Silhouette score: 0.0078

### Hierarchical clustering
- Cluster sizes: 3,358 and 2
- Adjusted Rand Index: -0.0010
- Silhouette score: 0.1110

### Author repetition
- Unique authors: 3,360
- Authors with multiple posts: 0

### Feature ablation
- Removed: tfidf_mental and tfidf_health
- New cluster sizes: 1,451 and 1,909
- Adjusted Rand Index: -0.0068
- Silhouette score: 0.0139

### Controlled feature ablation
- Original clustering reproducibility ARI: 1.0000
- Reduced-feature clustering sizes: 2,065 and 1,295
- Agreement with original assignments: -0.0298
- Cosine silhouette score: 0.0183

## Preliminary interpretation
The original KMeans clustering is reproducible but sensitive to changes in feature representation and feature selection. Alternative clustering produces substantially different groupings, and silhouette scores indicate weak separation.

The current evidence does not establish two distinct categories of mental-health narratives. Further analysis is needed to determine whether the observed patterns reflect meaningful differences in language or artifacts of the feature representation and clustering method.

## Limitations
- The dataset represents one subreddit and a limited historical period.
- TF-IDF measures lexical importance, not meaning or narrative structure.
- Clustering results depend on feature selection and algorithm settings.
- A clustering result should not be interpreted as a psychological category or diagnosis.
- Results cannot be generalized to all Reddit users or contemporary online mental-health communities.
