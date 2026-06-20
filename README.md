# 💹 Stock Portfolio Tracker — CodeAlpha Python Internship

A terminal-based stock portfolio management system with simulated live prices, buy/sell transactions, profit/loss tracking, sector allocation, and CSV export.

---

## 📌 Project Overview

This project simulates a real-world stock portfolio tracker built entirely in Python. Users can buy and sell stocks, track their investments in real-time (simulated price fluctuations), monitor profit/loss per holding, view sector-wise allocation, and export their portfolio to a CSV file with full transaction history.

---

## ✨ Features

- 📈 **20 Stocks** — Mix of US tech giants (AAPL, TSLA, NVDA) and Indian blue-chips (INFY, TCS, WIPRO, HDFC)
- 🔄 **Simulated Live Prices** — Prices fluctuate ±3% each session to mimic real market behavior
- 💰 **Buy & Sell System** — Full transaction support with average buy price tracking
- 📊 **Profit/Loss Tracking** — Per-stock and overall P/L with percentage
- 📂 **Sector Allocation Chart** — Visual bar chart of portfolio distribution by sector
- 💾 **CSV Export** — Saves portfolio summary + full transaction history with timestamps
- 🎨 **Colored Terminal UI** — Green for gains, red for losses, clean tabular layout
- 🔁 **Menu-Driven Interface** — Keeps running until user exits

---

## 🗂️ Project Structure

```
CodeAlpha_StockPortfolioTracker/
│
├── stock_portfolio_tracker_v2.py   # Main application file
└── README.md                       # Project documentation
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.x installed

### Steps
```bash
# Clone the repository
git clone https://github.com/luckyyydude/CodeAlpha_StockPortfolioTracker.git

# Navigate into the folder
cd CodeAlpha_StockPortfolioTracker

# Run the tracker
python3 stock_portfolio_tracker_v2.py
```

> **Note:** No external libraries required. Uses only Python built-ins (`csv`, `random`, `datetime`).

---

## 🖥️ Menu Options

| Option | Description |
|---|---|
| 1. Buy Stocks | View live market and purchase shares |
| 2. Sell Stocks | Sell owned shares and see instant P/L |
| 3. View Portfolio | Full summary with P/L and sector chart |
| 4. View Market | Browse all 20 available stocks with live prices |
| 5. Save to CSV | Export portfolio + transaction history |
| 6. Exit | Quit the application |

---

## 🧠 Key Concepts Used

| Concept | Usage |
|---|---|
| `dictionary` | Stock data, portfolio holdings, transactions |
| `random` | Simulated price fluctuation |
| `csv` module | Portfolio and transaction export |
| `datetime` | Timestamping transactions and exports |
| `functions` | Modular design (buy, sell, display, save) |
| `f-strings` | ANSI colored terminal formatting |
| `while` loop | Menu-driven application loop |
| `arithmetic` | Invested value, P/L, average buy price |
| `list comprehension` | Filtering active holdings |

---

## 📸 Sample Output

```
===================================================
   📊 PORTFOLIO SUMMARY — 18 Jun 2025, 03:45 PM
===================================================
Symbol     Shares  Avg Buy   Current     Invested  Current Value      P/L
---------------------------------------------------------------------------
AAPL           10   $189.50   $192.30    $1895.00      $1923.00   +$28.00
INFY           50    $21.40    $20.85    $1070.00      $1042.50   -$27.50
---------------------------------------------------------------------------
TOTAL                                   $2965.00      $2965.50    +$0.50

  📂 Sector Allocation:
  Technology      ████████████░░░░░░░░ 63.9%  ($1923.00)
  IT Services     ████████░░░░░░░░░░░░ 36.1%  ($1042.50)
```

---

## 👨‍💻 Author

**Lucky** — BCA Student, Amity University Jharkhand
GitHub: [@luckyyydude](https://github.com/luckyyydude)
Internship: CodeAlpha Python Programming Internship