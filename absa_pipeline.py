import pandas as pd

ASPECT_KEYWORDS = {
    "UI": ["interface", "design", "layout", "theme"],
    "Performance": ["lag", "slow", "fast", "crash"],
    "Battery": ["battery", "power", "drain"],
    "Login": ["login", "signin", "authentication"],
    "Ads": ["ads", "advertisement", "popup"]
}

def detect_aspects(review):
    found = []
    for aspect, keywords in ASPECT_KEYWORDS.items():
        if any(word in review.lower() for word in keywords):
            found.append(aspect)
    return found if found else ["General"]

def simple_sentiment(review):
    review = review.lower()
    if any(word in review for word in ["love", "great", "amazing", "good", "smooth"]):
        return "Positive"
    elif any(word in review for word in ["bad", "hate", "crash", "bug", "slow"]):
        return "Negative"
    else:
        return "Neutral"

def analyze_reviews(df):
    results = []
    for review in df["review"]:
        aspects = detect_aspects(review)
        sentiment = simple_sentiment(review)
        for aspect in aspects:
            results.append({
                "Review": review,
                "Aspect": aspect,
                "Sentiment": sentiment
            })
    return pd.DataFrame(results)
