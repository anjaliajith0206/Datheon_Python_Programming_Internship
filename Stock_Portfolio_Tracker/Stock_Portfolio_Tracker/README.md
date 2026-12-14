# Stock Portfolio Performance Tracker

A terminal-based Python utility that stores stock holdings, retrieves the latest
available price through Yahoo Finance (`yfinance`), calculates portfolio
performance, and appends a transaction summary to a CSV file.

## Requirements
- Python 3.8+
- Internet connection for fetching market prices

## Installation
```bash
python -m pip install -r requirements.txt
```

## Run
```bash
python portfolio.py
```

## Usage
1. Choose **Add Stock**.
2. Enter a ticker symbol (for example, `AAPL`), purchase price, and share quantity.
3. Choose **View Portfolio Performance** to calculate current value and gain/loss.
4. The program creates/appends `portfolio_summary.csv` in the same folder.

## Notes
- `csv`, `os`, and `datetime` are part of Python's standard library.
- Yahoo Finance data may be delayed, unavailable, or subject to provider limits;
  it is not guaranteed real-time financial data.
- The S&P 500 constituents CSV contains company/ticker information, not live prices.
- This project is for educational use and is not investment advice.
