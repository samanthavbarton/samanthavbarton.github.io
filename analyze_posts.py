import os
import json
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

# Load API key
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Read our original dataset
posts = pd.read_csv("posts.csv")

# Store the AI analyses here
results = []

# Analyze each post
for index, row in posts.iterrows():

    text = row["text"]

    response = client.responses.create(
        model="gpt-5.6-luna",
        input=f"""
Analyze the following online mental-health narrative.

Post:
{text}

Return ONLY valid JSON with these five fields:

{{
    "main_narrative": "A short description of the main story or perspective",
    "themes": ["theme 1", "theme 2", "theme 3"],
    "treatment_stance": "positive, negative, mixed, or neutral",
    "evidence_type": "personal experience, opinion, research claim, or combination",
    "uncertainty": "Important limitations or uncertainty"
}}

Do not diagnose the person.
Analyze the narrative itself.
""",
    )

    # Convert the AI's response into Python data
    analysis = json.loads(response.output_text)

    # Add the original post information
    results.append({
        "id": row["id"],
        "text": text,
        "main_narrative": analysis["main_narrative"],
        "themes": ", ".join(analysis["themes"]),
        "treatment_stance": analysis["treatment_stance"],
        "evidence_type": analysis["evidence_type"],
        "uncertainty": analysis["uncertainty"]
    })

    print(f"Analyzed post {row['id']}")

# Turn our results into a dataframe
analyzed_posts = pd.DataFrame(results)

# Save the results
analyzed_posts.to_csv("analyzed_posts.csv", index=False)

print("\nDone!")
print("Saved results to analyzed_posts.csv")