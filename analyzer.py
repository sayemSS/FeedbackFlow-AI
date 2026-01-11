def analyze_feedback(text):
    """
    Simple keyword-based sentiment analysis
    Real AI না, তবে data flow বোঝার জন্য perfect
    """
    text_lower = text.lower()
    
    # Sentiment detection
    positive_words = ["good", "great", "excellent", "love", "best"]
    negative_words = ["bad", "worst", "hate", "poor", "terrible"]
    
    sentiment = "neutral"
    if any(word in text_lower for word in positive_words):
        sentiment = "positive"
    elif any(word in text_lower for word in negative_words):
        sentiment = "negative"
    
    # Extract keywords (first 3 words)
    words = text.split()
    keywords = ", ".join(words[:3])
    
    return {
        "sentiment": sentiment,
        "keywords": keywords
    }