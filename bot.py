import yfinance as yf
import tweepy
import schedule
import time
from datetime import datetime
import pytz

# BURAYA X KEY'LERİNİ YAPIŞTIR
client = tweepy.Client(
    bearer_token="AAAAAAAAAAAAAAAAAAAAAI2D5gEAAAAAeVMp168WEswEHC%2B1bOTApzfIGvY%3DXBEFWzX7R6u1tUAdPmz9ZIKLgonjxast5qJjzhpA3v6plczBvG",
    consumer_key="IcSGlSuKJ5hMhs2sL7a1YyaRk",
    consumer_secret="ANahKDLBSiyCQ65U3vxAzwJW4DgqntzXqJZPTdrDcIpsOPNVB4y",
    access_token="1993328479639629825-Ma5D23mtvsdDPXnV0xdoc0MZkColbV",
    access_token_secret="XMY2xRYSEtbnJNzku2K42rHk09RaBJFHuWTzVMWOnGN5w"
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
