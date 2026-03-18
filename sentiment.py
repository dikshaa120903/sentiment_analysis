import pandas as pd
from textblob import TextBlob

df = pd.read_csv("data/news.csv")

df["sentiment"] = df["title"].apply(
    lambda x: TextBlob(str(x)).sentiment.polarity
)

df.to_csv("data/news_sentiment.csv", index=False)

print("Sentiment done")