def analyze_sentiment(text):
    from textblob import TextBlob

    # Create a TextBlob object
    blob = TextBlob(text)

    # Get the sentiment polarity and subjectivity
    sentiment_polarity = blob.sentiment.polarity
    sentiment_subjectivity = blob.sentiment.subjectivity

    # Determine the emotional tone
    if sentiment_polarity > 0:
        tone = "Positive"
    elif sentiment_polarity < 0:
        tone = "Negative"
    else:
        tone = "Neutral"

    return {
        "polarity": sentiment_polarity,
        "subjectivity": sentiment_subjectivity,
        "tone": tone
    }