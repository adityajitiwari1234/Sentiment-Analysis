import nltk
nltk.download("vader_lexicon")
from nltk.sentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyzer_sentiment(text):

    score= analyzer.polarity_scores(text)

    compound_score = score['compound']

    if compound_score >= 0.05:

        return "Positive"
    elif compound_score <= -0.05:

        return "NEgative"

    else:
        return "neutral"