import pandas as pd

df = pd.read_csv("data/news_sentiment.csv")

report = df.groupby("keyword")["sentiment"].mean()

print(report)