import csv
import random
from datetime import datetime

# Colors
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
BOLD = "\033[1m"
RESET = "\033[0m"
DIM = "\033[2m"

# Extended stock data: symbol -> (price, sector, company_name)
STOCKS = {
    "AAPL":     (189.50, "Technology",  "Apple Inc."),
    "MSFT":     (415.20, "Technology",  "Microsoft Corp."),
    "GOOGL":    (175.30, "Technology",  "Alphabet Inc."),
    "AMZN":     (192.80, "E-Commerce",  "Amazon.com Inc."),
    "TSLA":     (248.75, "Automotive",  "Tesla Inc."),
    "META":     (512.40, "Social Media","Meta Platforms"),
    "NVDA":     (875.60, "Technology",  "NVIDIA Corp."),
    "NFLX":     (628.90, "Streaming",   "Netflix Inc."),
    "PYPL":     (68.40,  "Fintech",     "PayPal Holdings"),
    "UBER":     (74.20,  "Transport",   "Uber Technologies"),
    "INFY":     (21.40,  "IT Services", "Infosys Ltd."),
    "TCS":      (45.60,  "IT Services", "Tata Consultancy"),
    "WIPRO":    (6.85,   "IT Services", "Wipro Ltd."),
    "HCLTECH":  (19.30,  "IT Services", "HCL Technologies"),
    "RELIANCE": (15.20,  "Conglomerate","Reliance Industries"),
    "HDFC":     (18.90,  "Banking",     "HDFC Bank"),
    "ICICIBANK":(27.50,  "Banking",     "ICICI Bank"),
    "BAJFINANCE":(38.70, "Finance",     "Bajaj Finance"),
    "ADANIPORTS":(13.80, "Ports",       "Adani Ports"),
    "TATAMOTORS":(24.90, "Automotive",  "Tata Motors"),
}

def simulate_price_change(price):
    """Simulate slight price fluctuation (+/- 3%)"""
    change_pct = random.uniform(-3.0, 3.0)
    new_price = round(price * (1 + change_pct / 100), 2)
    return new_price, change_pct

def get_live_prices():
    """Simulate live prices with random fluctuation"""
    live = {}
    for symbol, (price, sector, name) in STOCKS.items():
        new_price, change = simulate_price_change(price)
        live[symbol] = {
            "base_price": price,
            "current_price": new_price,
            "change_pct": change,
            "sector": sector,
            "name": name,
        }
    return live

def color_change(pct):
    arrow = "▲" if pct >= 0 else "▼"
    color = GREEN if pct >= 0 else RED
    return f"{color}{arrow} {abs(pct):.2f}%{RESET}"

def display_market(live_prices):
    print(f"\n{BOLD}{CYAN}{'=' * 75}")
    print(f"   📈 LIVE MARKET PRICES (Simulated)")
    print(f"{'=' * 75}{RESET}")
    print(f"{BOLD}{'Symbol':<12} {'Company':<22} {'Sector':<14} {'Price':>9} {'Change':>12}{RESET}")
    print(f"{DIM}{'-' * 75}{RESET}")

    for symbol, data in live_prices.items():
        price_str = f"${data['current_price']:.2f}"
        change_str = color_change(data['change_pct'])
        print(f"{YELLOW}{symbol:<12}{RESET} {data['name']:<22} {DIM}{data['sector']:<14}{RESET} {WHITE}{price_str:>9}{RESET} {change_str:>20}")

def portfolio_menu():
    print(f"\n{BOLD}{MAGENTA}{'=' * 45}")
    print("   💼 PORTFOLIO MENU")
    print(f"{'=' * 45}{RESET}")
    print(f"  {GREEN}1.{RESET} Buy stocks")
    print(f"  {RED}2.{RESET} Sell stocks")
    print(f"  {CYAN}3.{RESET} View portfolio summary")
    print(f"  {YELLOW}4.{RESET} View market prices")
    print(f"  {BLUE}5.{RESET} Save portfolio to CSV")
    print(f"  {WHITE}6.{RESET} Exit")

def buy_stock(portfolio, live_prices):
    symbol = input(f"\n  {BOLD}Enter stock symbol to BUY: {RESET}").upper().strip()
    if symbol not in live_prices:
        print(f"  {RED}❌ '{symbol}' not found in market.{RESET}")
        return

    price = live_prices[symbol]['current_price']
    print(f"  {CYAN}Current price of {symbol}: ${price:.2f}{RESET}")

    try:
        qty = int(input(f"  {BOLD}How many shares? {RESET}"))
        if qty <= 0:
            print(f"  {RED}Quantity must be positive.{RESET}")
            return
    except ValueError:
        print(f"  {RED}Invalid quantity.{RESET}")
        return

    cost = qty * price
    if symbol not in portfolio:
        portfolio[symbol] = {"qty": 0, "avg_buy_price": 0, "transactions": []}

    # Update average buy price
    old_qty = portfolio[symbol]["qty"]
    old_avg = portfolio[symbol]["avg_buy_price"]
    new_qty = old_qty + qty
    new_avg = ((old_avg * old_qty) + (price * qty)) / new_qty

    portfolio[symbol]["qty"] = new_qty
    portfolio[symbol]["avg_buy_price"] = round(new_avg, 2)
    portfolio[symbol]["transactions"].append({
        "type": "BUY", "qty": qty, "price": price,
        "total": round(cost, 2), "time": datetime.now().strftime("%Y-%m-%d %H:%M")
    })

    print(f"\n  {GREEN}✅ Bought {qty} shares of {symbol} @ ${price:.2f} | Total: ${cost:.2f}{RESET}")

def sell_stock(portfolio, live_prices):
    if not portfolio:
        print(f"  {RED}Portfolio is empty.{RESET}")
        return

    symbol = input(f"\n  {BOLD}Enter stock symbol to SELL: {RESET}").upper().strip()
    if symbol not in portfolio or portfolio[symbol]["qty"] == 0:
        print(f"  {RED}You don't own any shares of {symbol}.{RESET}")
        return

    owned = portfolio[symbol]["qty"]
    price = live_prices[symbol]['current_price']
    avg_buy = portfolio[symbol]["avg_buy_price"]

    print(f"  {CYAN}You own {owned} shares of {symbol} | Avg buy: ${avg_buy:.2f} | Current: ${price:.2f}{RESET}")

    try:
        qty = int(input(f"  {BOLD}How many shares to sell? {RESET}"))
        if qty <= 0 or qty > owned:
            print(f"  {RED}Invalid quantity. You own {owned} shares.{RESET}")
            return
    except ValueError:
        print(f"  {RED}Invalid quantity.{RESET}")
        return

    revenue = qty * price
    profit = (price - avg_buy) * qty
    profit_color = GREEN if profit >= 0 else RED
    profit_label = "Profit" if profit >= 0 else "Loss"

    portfolio[symbol]["qty"] -= qty
    portfolio[symbol]["transactions"].append({
        "type": "SELL", "qty": qty, "price": price,
        "total": round(revenue, 2), "time": datetime.now().strftime("%Y-%m-%d %H:%M")
    })

    print(f"\n  {GREEN}✅ Sold {qty} shares of {symbol} @ ${price:.2f} | Revenue: ${revenue:.2f}{RESET}")
    print(f"  {profit_color}{profit_label}: ${abs(profit):.2f}{RESET}")

def display_portfolio(portfolio, live_prices):
    active = {s: d for s, d in portfolio.items() if d["qty"] > 0}
    if not active:
        print(f"\n  {YELLOW}⚠️  No active holdings.{RESET}")
        return

    total_invested = 0
    total_current = 0

    print(f"\n{BOLD}{CYAN}{'=' * 85}")
    print(f"   📊 PORTFOLIO SUMMARY — {datetime.now().strftime('%d %b %Y, %I:%M %p')}")
    print(f"{'=' * 85}{RESET}")
    print(f"{BOLD}{'Symbol':<10} {'Shares':>7} {'Avg Buy':>10} {'Current':>10} {'Invested':>13} {'Value':>13} {'P/L':>12}{RESET}")
    print(f"{DIM}{'-' * 85}{RESET}")

    for symbol, data in active.items():
        qty = data["qty"]
        avg = data["avg_buy_price"]
        curr = live_prices[symbol]["current_price"]
        invested = qty * avg
        value = qty * curr
        pl = value - invested
        pl_str = f"{GREEN}+${pl:.2f}{RESET}" if pl >= 0 else f"{RED}-${abs(pl):.2f}{RESET}"

        total_invested += invested
        total_current += value

        print(f"{YELLOW}{symbol:<10}{RESET} {qty:>7} ${avg:>9.2f} ${curr:>9.2f} ${invested:>12.2f} ${value:>12.2f} {pl_str:>20}")

    total_pl = total_current - total_invested
    total_pl_pct = ((total_current - total_invested) / total_invested * 100) if total_invested else 0
    pl_color = GREEN if total_pl >= 0 else RED

    print(f"{DIM}{'-' * 85}{RESET}")
    print(f"{BOLD}{'TOTAL':<10} {'':>7} {'':>10} {'':>10} ${total_invested:>12.2f} ${total_current:>12.2f} {pl_color}{'+' if total_pl >= 0 else ''}{total_pl:.2f} ({total_pl_pct:+.2f}%){RESET}")
    print(f"\n{BOLD}  Total Invested: {WHITE}${total_invested:.2f}{RESET}  |  Current Value: {WHITE}${total_current:.2f}{RESET}  |  Overall P/L: {pl_color}${total_pl:+.2f}{RESET}")

    # Sector breakdown
    sectors = {}
    for symbol, data in active.items():
        sector = live_prices[symbol]["sector"]
        value = data["qty"] * live_prices[symbol]["current_price"]
        sectors[sector] = sectors.get(sector, 0) + value

    print(f"\n{BOLD}{CYAN}  📂 Sector Allocation:{RESET}")
    for sector, val in sorted(sectors.items(), key=lambda x: -x[1]):
        pct = (val / total_current * 100) if total_current else 0
        bar_len = int(pct / 5)
        bar = f"{CYAN}{'█' * bar_len}{'░' * (20 - bar_len)}{RESET}"
        print(f"  {sector:<15} {bar} {pct:.1f}%  (${val:.2f})")

def save_to_csv(portfolio, live_prices):
    active = {s: d for s, d in portfolio.items() if d["qty"] > 0}
    if not active:
        print(f"  {RED}Nothing to save.{RESET}")
        return

    fname = f"portfolio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(fname, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Symbol", "Company", "Shares", "Avg Buy Price", "Current Price", "Invested", "Current Value", "P/L", "P/L %"])
        total_inv = total_val = 0
        for symbol, data in active.items():
            qty = data["qty"]
            avg = data["avg_buy_price"]
            curr = live_prices[symbol]["current_price"]
            inv = qty * avg
            val = qty * curr
            pl = val - inv
            pl_pct = (pl / inv * 100) if inv else 0
            writer.writerow([symbol, live_prices[symbol]["name"], qty, f"{avg:.2f}", f"{curr:.2f}", f"{inv:.2f}", f"{val:.2f}", f"{pl:.2f}", f"{pl_pct:.2f}%"])
            total_inv += inv
            total_val += val
        writer.writerow([])
        writer.writerow(["", "TOTAL", "", "", "", f"{total_inv:.2f}", f"{total_val:.2f}", f"{total_val-total_inv:.2f}", f"{((total_val-total_inv)/total_inv*100) if total_inv else 0:.2f}%"])

        # Transaction history
        writer.writerow([])
        writer.writerow(["--- TRANSACTION HISTORY ---"])
        writer.writerow(["Symbol", "Type", "Qty", "Price", "Total", "Time"])
        for symbol, data in portfolio.items():
            for t in data.get("transactions", []):
                writer.writerow([symbol, t["type"], t["qty"], f"{t['price']:.2f}", f"{t['total']:.2f}", t["time"]])

    print(f"\n  {GREEN}💾 Portfolio saved to '{fname}'{RESET}")

def main():
    print(f"\n{BOLD}{MAGENTA}{'=' * 55}")
    print("     💹 STOCK PORTFOLIO TRACKER — CodeAlpha")
    print("         (Simulated Live Prices Edition)")
    print(f"{'=' * 55}{RESET}")

    live_prices = get_live_prices()
    portfolio = {}

    while True:
        portfolio_menu()
        choice = input(f"\n  {BOLD}Enter choice (1-6): {RESET}").strip()

        if choice == "1":
            display_market(live_prices)
            buy_stock(portfolio, live_prices)
        elif choice == "2":
            sell_stock(portfolio, live_prices)
        elif choice == "3":
            display_portfolio(portfolio, live_prices)
        elif choice == "4":
            display_market(live_prices)
        elif choice == "5":
            save_to_csv(portfolio, live_prices)
        elif choice == "6":
            print(f"\n{CYAN}👋 Thanks for using Stock Portfolio Tracker! Goodbye!{RESET}\n")
            break
        else:
            print(f"  {RED}Invalid choice. Enter 1-6.{RESET}")

        input(f"\n  {DIM}Press Enter to continue...{RESET}")

if __name__ == "__main__":
    main()
