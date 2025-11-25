import yfinance as yf
import tweepy
import schedule
import time
from datetime import datetime
import pytz

# BURAYA X KEY'LERİNİ YAPIŞTIR
client = tweepy.Client(
    bearer_token="Bearer Token",
    consumer_key="API Key",
    consumer_secret="API Secret Key",
    access_token="Acces Token",
    access_token_secret="Acces Token Street"
)

MAG7 = ["GOOGL", "MSFT", "META", "AMZN", "NVDA", "TSLA", "AAPL"]
ASSETS = ["BTC-USD", "ETH-USD", "GC=F", "SI=F"]
NAMES = ["Bitcoin", "Ethereum", "Gold", "Silver"]

et = pytz.timezone('US/Eastern')

def market_opens():
    if datetime.now(et).weekday() >= 5:
        return
    lines = []
    for t in MAG7:
        try:
            p = yf.Ticker(t).history(period="1d", interval="1m")["Open"].iloc[0]
            lines.append(f"${t} ${p:.2f}")
        except:
            lines.append(f"${t} N/A")
    tweet = "Market Opens\n" + "\n".join(lines)
    client.create_tweet(text=tweet)

def market_closes():
    if datetime.now(et).weekday() >= 5:
        return
    lines = []
    for t in MAG7:
        try:
            h = yf.Ticker(t).history(period="2d")
            close = h["Close"].iloc[-1]
            prev = h["Close"].iloc[-2]
            pct = (close - prev) / prev * 100
            emoji = "Green Circle" if pct >= 0 else "Red Circle"
            lines.append(f"${t} ${close:.2f} {emoji}{pct:+.2f}%")
        except:
            lines.append(f"${t} N/A")
    tweet = "Market Closes\n" + "\n".join(lines)
    client.create_tweet(text=tweet)

def crypto_update():
    prices = []
    for sym, name in zip(ASSETS, NAMES):
        try:
            p = yf.Ticker(sym).history(period="1d")["Close"].iloc[-1]
            prices.append(f"{name} ${p:.2f}")
        except:
            prices.append(f"{name} N/A")
    tweet = " ".join(prices) + "\n\n$BTC $ETH $XAU $XAG"
    client.create_tweet(text=tweet)

schedule.every().day.at("09:30", "US/Eastern").do(market_opens)
schedule.every().day.at("16:00", "US/Eastern").do(market_closes)
schedule.every().day.at("13:00", "US/Eastern").do(crypto_update)
schedule.every().day.at("19:00", "US/Eastern").do(crypto_update)
schedule.every().day.at("23:00", "US/Eastern").do(crypto_update)
schedule.every().day.at("04:30", "US/Eastern").do(crypto_update)

print("Bot çalışıyor...")
while True:
    schedule.run_pending()
    time.sleep(20)
