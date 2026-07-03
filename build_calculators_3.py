import os

TEMPLATE = """<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | TradeMath</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap" rel="stylesheet">
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{
            theme: {{
                extend: {{
                    fontFamily: {{ sans: ['Inter', 'sans-serif'] }},
                    colors: {{ navy: '#003366', profit: '#22C55E', loss: '#EF4444' }}
                }}
            }}
        }}
    </script>
    <link rel="stylesheet" href="style.css">
</head>
<body class="bg-zinc-950 text-slate-100 font-sans antialiased min-h-screen flex flex-col relative overflow-x-hidden">
    <div class="fixed inset-0 pointer-events-none z-0">
        <div class="deco-line deco-line-h top-[20%]"></div>
        <div class="deco-line deco-line-v left-[15%]"></div>
        <div class="deco-line deco-line-v left-[85%]"></div>
    </div>
    <nav class="glass-card !rounded-none !border-x-0 !border-t-0 z-50 sticky top-0">
        <div class="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center relative">
            <a href="index.html" class="flex items-center gap-3 text-2xl font-extrabold tracking-tight">
                <div class="w-8 h-8 bg-amber-600 rounded-lg transform rotate-12 shadow-lg shadow-amber-500/50"></div>
                TradeMath
            </a>
            <div class="hidden md:flex gap-8 font-semibold text-sm">
                <a href="brokerage-calculator.html" class="hover:text-amber-400 transition-colors">Brokerage</a>
                <a href="cagr-calculator.html" class="hover:text-amber-400 transition-colors">CAGR</a>
                <a href="position-sizing-calculator.html" class="hover:text-amber-400 transition-colors">Position Sizing</a>
            </div>
        </div>
    </nav>
    <main class="flex-grow z-10 max-w-7xl mx-auto px-6 py-12 w-full flex flex-col lg:flex-row gap-12">
        <section class="flex-1">
            <a href="index.html" class="inline-flex items-center text-slate-400 hover:text-white mb-8 transition-colors font-semibold"><svg class="w-4 h-4 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path></svg> Back to Dashboard</a>
            <h1 class="text-4xl font-black mb-2 drop-shadow-lg text-transparent bg-clip-text bg-gradient-to-r from-amber-400 to-white">{title}</h1>
            <p class="text-slate-400 mb-8 font-light">{desc}</p>
            <div class="glass-card p-8 glowing-border border-amber-500/30 shadow-[0_0_15px_rgba(245,158,11,0.1)]">
                <div class="space-y-6">
                    {inputs}
                </div>
            </div>
        </section>
        <section class="flex-1">
            <div class="glass-card p-8 mt-16 sticky top-28 border-t-4 border-t-amber-500">
                <h2 class="text-2xl font-bold mb-6 text-white border-b border-zinc-800 pb-4">Results Summary</h2>
                {outputs}
            </div>
        </section>
    </main>
    <footer class="border-t border-zinc-800 bg-zinc-950/80 backdrop-blur-md z-50 mt-auto">
        <div class="max-w-7xl mx-auto px-6 py-12">
            <div class="border-t border-zinc-800 pt-8 flex flex-col md:flex-row justify-between items-center text-slate-500 text-xs font-semibold">
                <p>&copy; 2026 TradeMath Terminal. All rights reserved.</p>
                <p class="mt-4 md:mt-0">Not SEBI Registered. For educational purposes only. Not financial advice.</p>
            </div>
        </div>
    </footer>
    {extra_scripts}
    <script type="module">
        const formatCurrency = (val) => new Intl.NumberFormat('en-IN', {{ style: 'currency', currency: 'INR' }}).format(val);
        {js_logic}
    </script>
</body>
</html>
"""

CALCULATORS = [
    {
        "id": "options-pnl-calculator", "title": "Options P&L Calculator", "desc": "Calculate profit/loss for Options trades.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Buy Premium</label><input type="number" id="b" class="input-3d text-2xl font-bold generic-input" value="100"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Sell Premium</label><input type="number" id="s" class="input-3d text-2xl font-bold generic-input" value="120"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Lot Size</label><input type="number" id="l" class="input-3d text-2xl font-bold generic-input" value="50"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Number of Lots</label><input type="number" id="q" class="input-3d text-2xl font-bold generic-input" value="1"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Net Options P&L</p><p id="pnl" class="text-4xl font-black">₹0</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const b = parseFloat(document.getElementById('b').value) || 0;
                const s = parseFloat(document.getElementById('s').value) || 0;
                const l = parseFloat(document.getElementById('l').value) || 0;
                const q = parseFloat(document.getElementById('q').value) || 0;
                const pnl = (s - b) * (l * q);
                const el = document.getElementById('pnl');
                el.innerText = formatCurrency(pnl);
                el.className = "text-4xl font-black " + (pnl >= 0 ? "text-profit" : "text-loss");
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "futures-pnl-calculator", "title": "Futures P&L Calculator", "desc": "Calculate profit/loss for Futures trades.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Buy Price</label><input type="number" id="b" class="input-3d text-2xl font-bold generic-input" value="15000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Sell Price</label><input type="number" id="s" class="input-3d text-2xl font-bold generic-input" value="15200"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Lot Size</label><input type="number" id="l" class="input-3d text-2xl font-bold generic-input" value="50"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Number of Lots</label><input type="number" id="q" class="input-3d text-2xl font-bold generic-input" value="1"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Net Futures P&L</p><p id="pnl" class="text-4xl font-black">₹0</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const b = parseFloat(document.getElementById('b').value) || 0;
                const s = parseFloat(document.getElementById('s').value) || 0;
                const l = parseFloat(document.getElementById('l').value) || 0;
                const q = parseFloat(document.getElementById('q').value) || 0;
                const pnl = (s - b) * (l * q);
                const el = document.getElementById('pnl');
                el.innerText = formatCurrency(pnl);
                el.className = "text-4xl font-black " + (pnl >= 0 ? "text-profit" : "text-loss");
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "dcf-intrinsic-value-calculator", "title": "DCF / Intrinsic Value", "desc": "Discounted Cash Flow to find Intrinsic Value.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Free Cash Flow (Yr 1)</label><input type="number" id="fcf" class="input-3d text-2xl font-bold generic-input" value="1000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Expected Growth Rate (%)</label><input type="number" id="g" class="input-3d text-2xl font-bold generic-input" value="10"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Discount Rate (%)</label><input type="number" id="d" class="input-3d text-2xl font-bold generic-input" value="12"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Terminal Growth Rate (%)</label><input type="number" id="tg" class="input-3d text-2xl font-bold generic-input" value="3"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Years of Projection</label><input type="number" id="y" class="input-3d text-2xl font-bold generic-input" value="5"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Estimated Intrinsic Value</p><p id="iv" class="text-4xl font-black text-amber-400">₹0</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const fcf = parseFloat(document.getElementById('fcf').value) || 0;
                const g = parseFloat(document.getElementById('g').value)/100 || 0;
                const d = parseFloat(document.getElementById('d').value)/100 || 0;
                const tg = parseFloat(document.getElementById('tg').value)/100 || 0;
                const y = parseFloat(document.getElementById('y').value) || 0;
                let pv = 0;
                let cf = fcf;
                for(let i=1; i<=y; i++) {
                    pv += cf / Math.pow(1+d, i);
                    cf = cf * (1+g);
                }
                const tv = (cf * (1+tg)) / (d - tg);
                const pv_tv = tv / Math.pow(1+d, y);
                document.getElementById('iv').innerText = formatCurrency(pv + pv_tv);
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "portfolio-allocation-breakdown", "title": "Portfolio Allocation", "desc": "Breakdown your portfolio into percentages.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Equity Value</label><input type="number" id="e" class="input-3d text-2xl font-bold generic-input" value="60000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Debt Value</label><input type="number" id="d" class="input-3d text-2xl font-bold generic-input" value="30000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Gold/Commodity Value</label><input type="number" id="g" class="input-3d text-2xl font-bold generic-input" value="10000"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Total Value</p><p id="tot" class="text-4xl font-black text-amber-400">₹0</p></div>
            <div class="mt-4 grid grid-cols-3 gap-2 text-center text-sm font-bold">
                <div><p class="text-slate-400">Equity</p><p id="ep" class="text-profit">0%</p></div>
                <div><p class="text-slate-400">Debt</p><p id="dp" class="text-blue-400">0%</p></div>
                <div><p class="text-slate-400">Gold</p><p id="gp" class="text-yellow-500">0%</p></div>
            </div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const e = parseFloat(document.getElementById('e').value) || 0;
                const d = parseFloat(document.getElementById('d').value) || 0;
                const g = parseFloat(document.getElementById('g').value) || 0;
                const t = e+d+g;
                if(t>0) {
                    document.getElementById('tot').innerText = formatCurrency(t);
                    document.getElementById('ep').innerText = ((e/t)*100).toFixed(1)+'%';
                    document.getElementById('dp').innerText = ((d/t)*100).toFixed(1)+'%';
                    document.getElementById('gp').innerText = ((g/t)*100).toFixed(1)+'%';
                }
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "portfolio-rebalancing-calculator", "title": "Portfolio Rebalancing", "desc": "Determine how much to buy/sell to hit target weights.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Total Portfolio Value</label><input type="number" id="tot" class="input-3d text-2xl font-bold generic-input" value="100000"></div>
            <div class="grid grid-cols-2 gap-4">
                <div><label class="block text-sm font-semibold mb-2 text-slate-300">Current Eq Value</label><input type="number" id="ce" class="input-3d text-lg font-bold generic-input" value="70000"></div>
                <div><label class="block text-sm font-semibold mb-2 text-slate-300">Target Eq %</label><input type="number" id="te" class="input-3d text-lg font-bold generic-input" value="60"></div>
            </div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Action to take on Equity</p><p id="act" class="text-4xl font-black">₹0</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const t = parseFloat(document.getElementById('tot').value) || 0;
                const ce = parseFloat(document.getElementById('ce').value) || 0;
                const te = parseFloat(document.getElementById('te').value)/100 || 0;
                const targetVal = t * te;
                const diff = targetVal - ce;
                const el = document.getElementById('act');
                if(diff > 0) { el.innerText = "Buy " + formatCurrency(diff); el.className = "text-4xl font-black text-profit"; }
                else if (diff < 0) { el.innerText = "Sell " + formatCurrency(Math.abs(diff)); el.className = "text-4xl font-black text-loss"; }
                else { el.innerText = "Balanced"; el.className = "text-4xl font-black text-white"; }
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "xirr-calculator", "title": "XIRR Calculator", "desc": "Calculate annualized return for irregular cashflows.",
        "inputs": """
            <p class="text-slate-400 mb-4 text-sm">For a real XIRR, you need dates. This is a simplified IRR proxy for equal periods until full date support is added.</p>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Total Invested</label><input type="number" id="inv" class="input-3d text-2xl font-bold generic-input" value="500000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Current Value</label><input type="number" id="val" class="input-3d text-2xl font-bold generic-input" value="700000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Years Active</label><input type="number" id="y" class="input-3d text-2xl font-bold generic-input" value="3"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Approx. Annual Return (CAGR/IRR Proxy)</p><p id="xirr" class="text-4xl font-black text-amber-400">0%</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const inv = parseFloat(document.getElementById('inv').value) || 0;
                const val = parseFloat(document.getElementById('val').value) || 0;
                const y = parseFloat(document.getElementById('y').value) || 0;
                if(inv>0 && y>0) {
                    const r = (Math.pow(val/inv, 1/y) - 1)*100;
                    document.getElementById('xirr').innerText = r.toFixed(2) + '%';
                }
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    }
]

for calc in CALCULATORS:
    html = TEMPLATE.format(
        title=calc['title'],
        desc=calc['desc'],
        inputs=calc['inputs'],
        outputs=calc['outputs'],
        extra_scripts=calc['extra_scripts'],
        js_logic=calc['js_logic']
    )
    with open(f"{calc['id']}.html", "w", encoding="utf-8") as f:
        f.write(html)

print("Batch 3 calculators generated!")
