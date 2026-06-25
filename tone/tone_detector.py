def detect_tone(text):
    text = text.lower()

    negative_words = ["angry", "complaint", "issue", "problem", "unhappy", "bad"]
    positive_words = ["thank", "thanks", "appreciate", "great", "excellent"]

    if any(word in text for word in negative_words):
        return "Negative"

    if any(word in text for word in positive_words):
        return "Positive"

    return "Neutral"
