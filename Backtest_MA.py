import yfinance as yf
import pandas as pd

# Every symbol that are under Nifty50 currently

symbols = list(set([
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
]))

# Golden Crossover backtest

SHORT_MA = 50
LONG_MA = 200
INITIAL_CAPITAL = 1_000_000
MAX_BARS_IN_TRADE = 365
STOP_LOSS_PCT = 50
TARGET_PCT = 200

# Trades stored

all_trades = []

#  Backtesting backend

def ma(symbol):
    try:
        print(f"Backtesting {symbol}")

        df = yf.download(symbol, start="1990-01-01", interval="1d", progress=False)
        if df.empty or len(df) < LONG_MA + 10:
            return

        df["SMA50"] = df["Close"].rolling(SHORT_MA).mean()
        df["SMA200"] = df["Close"].rolling(LONG_MA).mean()

        df["signal"] = (df["SMA50"] > df["SMA200"]).astype(int)
        df["position_signal"] = df["signal"].diff()
        df.dropna(inplace=True)

        CAPITAL = INITIAL_CAPITAL
        POSITION = 0
        ENTRY_PRICE = 0
        ENTRY_BAR = 0

        for i in range(1, len(df)):
            price = df["Close"].iloc[i].item()

            # Entry

            if POSITION == 0 and df["position_signal"].iloc[i] == 1:
                POSITION = int(CAPITAL / price)
                ENTRY_PRICE = price
                ENTRY_BAR = i
                ENTRY_TIME = df.index[i]
                CAPITAL -= POSITION * price

            # Exit conditions
            elif POSITION > 0:
                exit_reason = None

                if df["position_signal"].iloc[i] == -1:
                    exit_reason = "MA Cross Down"
                elif i - ENTRY_BAR >= MAX_BARS_IN_TRADE:
                    exit_reason = "Time Exit"
                elif price <= ENTRY_PRICE * (1 - STOP_LOSS_PCT / 100):
                    exit_reason = "Stop Loss"
                elif price >= ENTRY_PRICE * (1 + TARGET_PCT / 100):
                    exit_reason = "Target Hit"

                if exit_reason:
                    CAPITAL += POSITION * price
                    all_trades.append({
                        "Stock": symbol,
                        "Entry Time": ENTRY_TIME,
                        "Exit Time": df.index[i],
                        "Entry Price": ENTRY_PRICE,
                        "Exit Price": price,
                        "PnL %": (price - ENTRY_PRICE) / ENTRY_PRICE * 100,
                        "Exit Reason": exit_reason
                    })
                    POSITION = 0

        # Forced Exit
        if POSITION > 0:
            price = df["Close"].iloc[-1].item()
            CAPITAL += POSITION * price
            all_trades.append({
                "Stock": symbol,
                "Entry Time": ENTRY_TIME,
                "Exit Time": df.index[-1],
                "Entry Price": ENTRY_PRICE,
                "Exit Price": price,
                "PnL %": (price - ENTRY_PRICE) / ENTRY_PRICE * 100,
                "Exit Reason": "Force Exit"
            })

    except Exception as e:
        print(f"Error in {symbol}: {e}")

# Run backtest
for symbol in symbols:
    ma(symbol)

# BAcktest results
trades_df = pd.DataFrame(all_trades)

if not trades_df.empty:
 
    returns= trades_df["PnL %"] / 100
    risk_free_rate= 0 # Assuming 0 risk-free rate due to trade-based return calculation and irregular trading capital.
    
    if returns.std() != 0:
        sharpe = (returns.mean() - risk_free_rate) / returns.std() 
    else:
        0

    start_date = trades_df["Entry Time"].min()
    end_date = trades_df["Exit Time"].max()

    years = (end_date - start_date).days / 365.25

    initial_capital = INITIAL_CAPITAL * trades_df["Stock"].nunique()
    final_capital = initial_capital * (1 + trades_df["PnL %"].sum() / 100)

    cagr = (final_capital / initial_capital) ** (1 / years) - 1 if years > 0 else 0

    print(trades_df.head())
    print("\nTotal Trades:", len(trades_df))
    print("Win Rate (%):", (trades_df['PnL %'] > 0).mean() * 100)
    print("Average PnL (%):", trades_df['PnL %'].mean())
    print("Total Return Approx (%):", trades_df['PnL %'].sum())
    print("Sharpe Ratio:", round(sharpe, 2))
    print("CAGR (%):", round(cagr * 100, 2))
else:
    print("No trades generated.")
