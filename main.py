from scraper import get_reviews
from preprocess import clean_text
from llm import summarize_review
import pandas as pd

url = input("Enter Flipkart review URL: ")

print("\nStarting pipeline...\n")

reviews = get_reviews(url)

data = []

for r in reviews:
    cleaned = clean_text(r["text"])

    sentiment, confidence = summarize_review(cleaned)

    print("Review:", r["text"])
    print("Sentiment:", sentiment)
    print("Confidence:", confidence)
    print("-" * 50)

    data.append({
        "review": r["text"],
        "sentiment": sentiment,
        "confidence": confidence
    })

df = pd.DataFrame(data)
df.to_csv("output.csv", index=False)

print("\nSaved to output.csv ")