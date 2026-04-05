from transformers import pipeline
import nltk

nltk.download("punkt")

# load model properly (IMPORTANT FIX)
classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment",
    device=-1
)

def summarize_review(text):
    try:
        if not text or len(text.strip()) == 0:
            return "Neutral", 0.0

        result = classifier(text[:200])[0]

        label = result["label"]
        score = result["score"]

        # Map labels correctly
        label_map = {
            "LABEL_0": "Negative",
            "LABEL_1": "Neutral",
            "LABEL_2": "Positive"
        }

        sentiment = label_map.get(label, label)

        return sentiment, round(score, 2)

    except Exception as e:
        print("LLM ERROR:", e)
        return "Error", 0.0