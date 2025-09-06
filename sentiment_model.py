from transformers import pipeline

# Load sentiment analysis pipeline once
sentiment_pipe = pipeline("sentiment-analysis")

def analyze_sentiment(text):
    """
    Analyze sentiment of the given text
    Returns a structured dictionary with label and score
    """
    if not text.strip():
        return {
            "label": "neutral",
            "score": 0.0,
            "feedback": "No text found to analyze."
        }

    result = sentiment_pipe(text[:512])[0]  # limit to first 512 tokens for speed
    label = result["label"].lower()
    score = float(result["score"])

    feedback = ""
    if label == "positive":
        feedback = "The speaker expresses positive sentiment."
    elif label == "negative":
        feedback = "The speaker expresses negative sentiment."
    else:
        feedback = "The speaker expresses neutral sentiment."

    return {
        "label": label,
        "score": round(score, 2),
        "feedback": feedback
    }

# Optional test
if __name__ == "__main__":
    sample_text = "I really love tacos and the food is amazing!"
    print(analyze_sentiment(sample_text))
