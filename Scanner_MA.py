import yfinance as yf
import pandas as pd

#  Putting Values

SHORT_MA = 50
LONG_MA = 200

# Symbols under Nifty50 (2026)

symbols = [
    "TECHM.NS","INDIGO.NS","KOTAKBANK.NS","BAJFINANCE.NS","HINDUNILVR.NS",
    "MARUTI.NS","HINDALCO.NS","HCLTECH.NS","AXISBANK.NS","ASIANPAINT.NS",
    "ITC.NS","SUNPHARMA.NS","BEL.NS","HDFCLIFE.NS","POWERGRID.NS",
    "BHARTIARTL.NS","EICHERMOT.NS","TATASTEEL.NS","COALINDIA.NS",
    "SBILIFE.NS","ULTRACEMCO.NS","SBIN.NS","DRREDDY.NS","NESTLEIND.NS",
    "GRASIM.NS","CIPLA.NS","HDFCBANK.NS","INFY.NS","M&M.NS",
    "JSWSTEEL.NS","LT.NS","TATACONSUM.NS","BAJAJ-AUTO.NS","APOLLOHOSP.NS",
    "NTPC.NS","TITAN.NS","ADANIENT.NS","TCS.NS","ONGC.NS",
    "ADANIPORTS.NS","ICICIBANK.NS","RELIANCE.NS","WIPRO.NS",
    "SHRIRAMFIN.NS","JIOFIN.NS","BAJAJFINSV.NS","ETERNAL.NS","TRENT.NS"
]

# Trades Stored

buy_signals = []

# Strategy Backend

for symbol in symbols:
    try:
        df = yf.download(symbol, start="1990-01-01", interval="1d",progress=False)

        if df.empty or len(df) < LONG_MA + 50:
            continue

        df["SMA50"] = df["Close"].rolling(SHORT_MA).mean()
        df["SMA200"] = df["Close"].rolling(LONG_MA).mean()
        df.dropna(inplace=True)

        df["signal"] = (df["SMA50"] > df["SMA200"]).astype(int)
        df["position"] = df["signal"].diff()

        if df["position"].iloc[-1] == 1:
            buy_signals.append(symbol)

    except Exception as e:
        print(f"Failed: {symbol}, reason: {e}")

# Buying Signal for Today

print("\n BUY SIGNALS — GOLDEN CROSS (SMA50 > SMA200)")

if df["position"].iloc[-1] == 1:
    entry_price = df["Close"].iloc[-1]

if buy_signals:
    for stock in buy_signals:
        print(stock)
        print(f"Keep STOP LOSS at {entry_price*.5}.\nTake TARGET {entry_price*20}.\nDo NOT hold fore more than 1 YEAR.\nExit on SMA50 < SMA 200")
else:
    print("No fresh Golden Cross today.")
