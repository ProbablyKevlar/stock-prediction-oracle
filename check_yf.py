import yfinance as yf
import json

def check_ticker(symbol):
    t = yf.Ticker(symbol)
    print(f"--- {symbol} ---")
    print("News:")
    news = t.news
    if news:
        print(json.dumps(news[:2], indent=2))
    print("\nInfo Recommendations:")
    try:
        info = t.info
        print(f"Recommendation Key: {info.get('recommendationKey')}")
        print(f"Mean Recommendation: {info.get('recommendationMean')}")
        print(f"Target Mean Price: {info.get('targetMeanPrice')}")
    except Exception as e:
        print(f"Error fetching info: {e}")
        
    print("\nRecent News Titles:")
    news = t.news
    if news:
        for n in news[:5]:
            print(f"- {n.get('title')}")
    else:
        print("No news found.")

if __name__ == "__main__":
    check_ticker("NVDA")
    check_ticker("TSLA")
