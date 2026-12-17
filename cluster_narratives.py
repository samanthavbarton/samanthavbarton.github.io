import os
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI
from sklearn.cluster import KMeans

# Load API key
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Read our AI-analyzed dataset
posts = pd.read_csv("analyzed_posts.csv")

# Create embeddings for each narrative
embeddings = []

for index, row in posts.iterrows():

    text = row["main_narrative"]

    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )

    embeddings.append(response.data[0].embedding)

    print(f"Embedded post {row['id']}")

# Create 2 narrative clusters
kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)

clusters = kmeans.fit_predict(embeddings)

# Add the cluster number to our dataset
posts["cluster"] = clusters

# Save the results
posts.to_csv("narrative_clusters.csv", index=False)

print("\nDone!")
print("Saved results to narrative_clusters.csv")