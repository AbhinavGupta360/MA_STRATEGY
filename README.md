# Golden Cross Trend-Following Strategy

## Overview

This repository implements a **long-term trend-following strategy** based on the classic **Golden Cross** concept (50-day SMA crossing above 200-day SMA).

The strategy is designed to:

* Capture **major multi-month / multi-year trends**
* Avoid short-term noise
* Work on **daily timeframe**
* Be simple, rule-based, and reproducible

This is **research-grade code**, not a signal-selling gimmick.

## Strategy Logic

### 📥 Entry Rules

A **long position** is entered when:

* 50-day Simple Moving Average (SMA) crosses **above** 200-day SMA
* Position size = full available capital (no leverage)

### 📤 Exit Rules

An open position is exited when **any one** of the following occurs:

* 50-day SMA crosses **below** 200-day SMA
* Stop-loss of **20%** from entry price is hit
* Target of **200%** from entry price is hit
* Maximum holding period of **365 trading days** is reached
* Forced exit at the end of the dataset (for open trades)

## Backtesting Assumptions & Limitations

⚠️ **Important — Read This Carefully**

* ❌ **Brokerage, taxes, STT, exchange charges, stamp duty, GST, and slippage are NOT included**
* ❌ No transaction costs of any kind are considered
* ❌ Survivorship bias exists (current NIFTY 50 stocks only)
* ❌ No partial position sizing (all-in trades)
* ❌ No intraday execution assumptions (uses daily close prices)

Results shown are **theoretical** and not meant for live trading.
