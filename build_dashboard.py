import re

calc_list = [
    ("brokerage-calculator", "Brokerage & P&L", "Calculate exact intraday/delivery STT, charges, and break-even points."),
    ("cagr-calculator", "CAGR / Absolute", "Measure portfolio returns accurately over irregular intervals."),
    ("position-sizing-calculator", "Position Sizing", "Strict risk management. Know exactly how many shares to buy."),
    ("sip-calculator", "SIP Calculator", "Calculate returns for Systematic Investment Plans."),
    ("ltcg-stcg-tax-calculator", "LTCG/STCG Tax", "Calculate Capital Gains Tax on Equity using latest 12.5% rules."),
    ("indexation-calculator", "Indexation", "Calculate indexed cost of acquisition for property/gold."),
    ("compound-interest-calculator", "Compound Interest", "Calculate exact future value of an investment over time."),
    ("goal-based-planner", "Goal-Based Planner", "Find out exactly how much you need to invest monthly to reach a goal."),
    ("dividend-tax-calculator", "Dividend Tax", "Estimate taxes on dividend income based on your slab."),
    ("stt-estimator", "STT Estimator", "Estimate Securities Transaction Tax strictly."),
    ("margin-leverage-calculator", "Margin & Leverage", "Calculate total buying power based on broker leverage."),
    ("risk-reward-ratio", "Risk-Reward Ratio", "Analyze the potential ratio of a trade setup."),
    ("stop-loss-target-calculator", "Stop-Loss & Target", "Determine exact exit prices based on percentage risk."),
    ("stock-average-calculator", "Stock Average", "Calculate average price after multiple buys."),
    ("breakeven-calculator", "Breakeven", "Determine the exact exit price to incur zero loss."),
    ("profit-loss-calculator", "Profit/Loss", "Simple raw P&L calculator."),
    ("options-pnl-calculator", "Options P&L", "Calculate profit/loss for Options trades."),
    ("futures-pnl-calculator", "Futures P&L", "Calculate profit/loss for Futures trades."),
    ("pe-ratio-calculator", "P/E Ratio", "Price to Earnings Ratio."),
    ("pb-ratio-calculator", "P/B Ratio", "Price to Book Ratio."),
    ("dividend-yield-calculator", "Dividend Yield", "Annual Dividend Yield percentage."),
    ("eps-calculator", "EPS", "Earnings Per Share."),
    ("roe-roce-calculator", "ROE & ROCE", "Return on Equity & Capital Employed."),
    ("dcf-intrinsic-value-calculator", "DCF / Intrinsic Value", "Discounted Cash Flow to find Intrinsic Value."),
    ("portfolio-allocation-breakdown", "Portfolio Allocation", "Breakdown your portfolio into percentages."),
    ("portfolio-rebalancing-calculator", "Portfolio Rebalancing", "Determine how much to buy/sell to hit target weights."),
    ("xirr-calculator", "XIRR Calculator", "Calculate annualized return for cashflows.")
]

cards_html = ""
colors = ["amber", "yellow", "orange"]

for i, (cid, title, desc) in enumerate(calc_list):
    color = colors[i % 3]
    card = f"""
                <div class="glass-card p-6 group hover:-translate-y-1 transition-transform duration-300 glowing-border shadow-md">
                    <h2 class="text-xl font-bold mb-2 text-white">{title}</h2>
                    <p class="text-slate-400 mb-6 text-sm h-10">{desc}</p>
                    <a href="{cid}.html" class="btn-3d w-full text-sm py-2">Open Tool</a>
                </div>"""
    cards_html += card + "\n"

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace everything inside the grid
content = re.sub(r'<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 relative z-10">.*?</div>\s*</section>', f'<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 relative z-10">\n{cards_html}\n</div>\n</section>', content, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Dashboard updated with 27 tools!")
