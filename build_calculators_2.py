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
    # (SIP, LTCG, Indexation already defined above)
    {
        "id": "compound-interest-calculator", "title": "Compound Interest", "desc": "Calculate exact future value of an investment over time.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Principal (₹)</label><input type="number" id="p" class="input-3d text-2xl font-bold generic-input" value="100000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Rate (%)</label><input type="number" id="r" class="input-3d text-2xl font-bold generic-input" value="10"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Years</label><input type="number" id="t" class="input-3d text-2xl font-bold generic-input" value="5"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Compound Frequency</label>
            <select id="n" class="input-3d text-lg generic-input"><option value="1">Annually</option><option value="4">Quarterly</option><option value="12">Monthly</option></select></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Future Value</p><p id="fv" class="text-4xl font-black text-amber-400">₹0</p></div>
            <div class="mt-4 flex justify-between text-sm text-slate-400"><span>Total Interest Gained:</span><span id="interest" class="font-bold text-profit">₹0</span></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const P = parseFloat(document.getElementById('p').value) || 0;
                const r = parseFloat(document.getElementById('r').value)/100 || 0;
                const t = parseFloat(document.getElementById('t').value) || 0;
                const n = parseFloat(document.getElementById('n').value) || 1;
                const A = P * Math.pow(1 + (r/n), n*t);
                document.getElementById('fv').innerText = formatCurrency(A);
                document.getElementById('interest').innerText = formatCurrency(A - P);
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "goal-based-planner", "title": "Goal-Based Planner", "desc": "Find out exactly how much you need to invest monthly to reach a goal.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Goal Amount (₹)</label><input type="number" id="g" class="input-3d text-2xl font-bold generic-input" value="10000000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Years to Goal</label><input type="number" id="y" class="input-3d text-2xl font-bold generic-input" value="10"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Expected Rate (%)</label><input type="number" id="r" class="input-3d text-2xl font-bold generic-input" value="12"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Required Monthly SIP</p><p id="sip" class="text-4xl font-black text-amber-400">₹0</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const G = parseFloat(document.getElementById('g').value) || 0;
                const y = parseFloat(document.getElementById('y').value) || 0;
                const r = parseFloat(document.getElementById('r').value)/100 || 0;
                if(r>0 && y>0) {
                    const i = r/12;
                    const n = y*12;
                    const P = G / ( ((Math.pow(1+i, n) - 1)/i) * (1+i) );
                    document.getElementById('sip').innerText = formatCurrency(P);
                }
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "dividend-tax-calculator", "title": "Dividend Tax Calculator", "desc": "Estimate taxes on dividend income based on your slab.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Total Dividend Income (₹)</label><input type="number" id="d" class="input-3d text-2xl font-bold generic-input" value="50000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Your Income Slab (%)</label><input type="number" id="s" class="input-3d text-2xl font-bold generic-input" value="30"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Estimated Tax</p><p id="tax" class="text-4xl font-black text-loss">₹0</p></div>
            <p class="text-xs text-slate-500 mt-4">*Dividends are taxed at your applicable income tax slab rate. TDS of 10% applies if dividend > ₹5000.</p>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const d = parseFloat(document.getElementById('d').value) || 0;
                const s = parseFloat(document.getElementById('s').value)/100 || 0;
                document.getElementById('tax').innerText = formatCurrency(d * s);
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "stt-estimator", "title": "STT Estimator", "desc": "Estimate Securities Transaction Tax strictly.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Trade Value (₹)</label><input type="number" id="tv" class="input-3d text-2xl font-bold generic-input" value="1000000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Trade Type</label>
            <select id="type" class="input-3d text-lg generic-input"><option value="delivery">Delivery (0.1% on Buy & Sell)</option><option value="intraday">Intraday (0.025% on Sell)</option><option value="fo">F&O Futures (0.0125% on Sell)</option></select></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">STT Amount</p><p id="stt" class="text-4xl font-black text-amber-400">₹0</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const tv = parseFloat(document.getElementById('tv').value) || 0;
                const t = document.getElementById('type').value;
                let stt = 0;
                if(t==='delivery') stt = tv * 0.001;
                else if(t==='intraday') stt = tv * 0.00025;
                else if(t==='fo') stt = tv * 0.000125;
                document.getElementById('stt').innerText = formatCurrency(stt);
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "margin-leverage-calculator", "title": "Margin & Leverage", "desc": "Calculate total buying power based on broker leverage.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Available Capital (₹)</label><input type="number" id="cap" class="input-3d text-2xl font-bold generic-input" value="50000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Broker Leverage (x)</label><input type="number" id="lev" class="input-3d text-2xl font-bold generic-input" value="5"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Total Buying Power</p><p id="bp" class="text-4xl font-black text-amber-400">₹0</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const c = parseFloat(document.getElementById('cap').value) || 0;
                const l = parseFloat(document.getElementById('lev').value) || 1;
                document.getElementById('bp').innerText = formatCurrency(c * l);
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "risk-reward-ratio", "title": "Risk-Reward Ratio", "desc": "Analyze the potential ratio of a trade setup.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Entry Price</label><input type="number" id="en" class="input-3d text-2xl font-bold generic-input" value="100"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Target Price</label><input type="number" id="tg" class="input-3d text-2xl font-bold generic-input" value="110"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Stop Loss</label><input type="number" id="sl" class="input-3d text-2xl font-bold generic-input" value="95"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Risk : Reward Ratio</p><p id="rr" class="text-4xl font-black text-amber-400">1 : 0</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const en = parseFloat(document.getElementById('en').value) || 0;
                const tg = parseFloat(document.getElementById('tg').value) || 0;
                const sl = parseFloat(document.getElementById('sl').value) || 0;
                const risk = Math.abs(en - sl);
                const reward = Math.abs(tg - en);
                if(risk > 0) {
                    const ratio = reward / risk;
                    document.getElementById('rr').innerText = "1 : " + ratio.toFixed(2);
                }
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "stop-loss-target-calculator", "title": "Stop-Loss & Target", "desc": "Determine exact exit prices based on percentage risk.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Entry Price</label><input type="number" id="en" class="input-3d text-2xl font-bold generic-input" value="100"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Risk % (Stop Loss)</label><input type="number" id="r" class="input-3d text-2xl font-bold generic-input" value="2"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Reward % (Target)</label><input type="number" id="rw" class="input-3d text-2xl font-bold generic-input" value="6"></div>
        """,
        "outputs": """
            <div class="grid grid-cols-2 gap-4">
                <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Stop Loss at</p><p id="sl" class="text-3xl font-black text-loss">₹0</p></div>
                <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Target at</p><p id="tg" class="text-3xl font-black text-profit">₹0</p></div>
            </div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const en = parseFloat(document.getElementById('en').value) || 0;
                const r = parseFloat(document.getElementById('r').value)/100 || 0;
                const rw = parseFloat(document.getElementById('rw').value)/100 || 0;
                document.getElementById('sl').innerText = formatCurrency(en * (1 - r));
                document.getElementById('tg').innerText = formatCurrency(en * (1 + rw));
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "stock-average-calculator", "title": "Stock Average Calculator", "desc": "Calculate average price after multiple buys.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Buy 1 Price</label><input type="number" id="p1" class="input-3d text-2xl font-bold generic-input" value="100"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Buy 1 Qty</label><input type="number" id="q1" class="input-3d text-2xl font-bold generic-input" value="50"></div>
            <div class="pt-2"><label class="block text-sm font-semibold mb-2 text-slate-300">Buy 2 Price</label><input type="number" id="p2" class="input-3d text-2xl font-bold generic-input" value="80"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Buy 2 Qty</label><input type="number" id="q2" class="input-3d text-2xl font-bold generic-input" value="50"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Average Price</p><p id="avg" class="text-4xl font-black text-amber-400">₹0</p></div>
            <div class="mt-4 flex justify-between text-sm text-slate-400"><span>Total Quantity:</span><span id="tq" class="font-bold text-white">0</span></div>
            <div class="flex justify-between text-sm text-slate-400"><span>Total Value:</span><span id="tv" class="font-bold text-white">₹0</span></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const p1 = parseFloat(document.getElementById('p1').value) || 0;
                const q1 = parseFloat(document.getElementById('q1').value) || 0;
                const p2 = parseFloat(document.getElementById('p2').value) || 0;
                const q2 = parseFloat(document.getElementById('q2').value) || 0;
                const tq = q1 + q2;
                const tv = (p1*q1) + (p2*q2);
                if(tq > 0) {
                    document.getElementById('avg').innerText = formatCurrency(tv/tq);
                    document.getElementById('tq').innerText = tq;
                    document.getElementById('tv').innerText = formatCurrency(tv);
                }
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "breakeven-calculator", "title": "Breakeven Calculator", "desc": "Determine the exact exit price to incur zero loss.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Buy Price</label><input type="number" id="buy" class="input-3d text-2xl font-bold generic-input" value="100"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Total Charges/Taxes (%)</label><input type="number" id="ch" class="input-3d text-2xl font-bold generic-input" value="0.5"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Breakeven Sell Price</p><p id="be" class="text-4xl font-black text-amber-400">₹0</p></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const buy = parseFloat(document.getElementById('buy').value) || 0;
                const ch = parseFloat(document.getElementById('ch').value)/100 || 0;
                // Breakeven = Buy + (Buy * ch)
                document.getElementById('be').innerText = formatCurrency(buy * (1 + ch));
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "profit-loss-calculator", "title": "Raw Profit/Loss Calculator", "desc": "Simple raw P&L calculator.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Buy Price</label><input type="number" id="b" class="input-3d text-2xl font-bold generic-input" value="100"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Sell Price</label><input type="number" id="s" class="input-3d text-2xl font-bold generic-input" value="120"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Quantity</label><input type="number" id="q" class="input-3d text-2xl font-bold generic-input" value="50"></div>
        """,
        "outputs": """
            <div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Net P&L</p><p id="pnl" class="text-4xl font-black">₹0</p></div>
            <div class="mt-4 flex justify-between text-sm text-slate-400"><span>Return %:</span><span id="pct" class="font-bold text-white">0%</span></div>
        """,
        "extra_scripts": "",
        "js_logic": """
            function calculate() {
                const b = parseFloat(document.getElementById('b').value) || 0;
                const s = parseFloat(document.getElementById('s').value) || 0;
                const q = parseFloat(document.getElementById('q').value) || 0;
                const pnl = (s - b) * q;
                const pnlEl = document.getElementById('pnl');
                pnlEl.innerText = formatCurrency(pnl);
                pnlEl.className = "text-4xl font-black " + (pnl >= 0 ? "text-profit" : "text-loss");
                if(b > 0) document.getElementById('pct').innerText = (((s-b)/b)*100).toFixed(2) + '%';
            }
            document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();
        """
    },
    {
        "id": "pe-ratio-calculator", "title": "P/E Ratio", "desc": "Price to Earnings Ratio.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Current Share Price</label><input type="number" id="p" class="input-3d text-2xl font-bold generic-input" value="1500"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Earnings Per Share (EPS)</label><input type="number" id="eps" class="input-3d text-2xl font-bold generic-input" value="50"></div>
        """,
        "outputs": """<div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">P/E Ratio</p><p id="pe" class="text-4xl font-black text-amber-400">0</p></div>""",
        "extra_scripts": "",
        "js_logic": "function calculate() { const p = parseFloat(document.getElementById('p').value)||0; const eps = parseFloat(document.getElementById('eps').value)||0; if(eps) document.getElementById('pe').innerText = (p/eps).toFixed(2); } document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();"
    },
    {
        "id": "pb-ratio-calculator", "title": "P/B Ratio", "desc": "Price to Book Ratio.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Current Share Price</label><input type="number" id="p" class="input-3d text-2xl font-bold generic-input" value="1500"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Book Value Per Share</label><input type="number" id="bvps" class="input-3d text-2xl font-bold generic-input" value="300"></div>
        """,
        "outputs": """<div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">P/B Ratio</p><p id="pb" class="text-4xl font-black text-amber-400">0</p></div>""",
        "extra_scripts": "",
        "js_logic": "function calculate() { const p = parseFloat(document.getElementById('p').value)||0; const bv = parseFloat(document.getElementById('bvps').value)||0; if(bv) document.getElementById('pb').innerText = (p/bv).toFixed(2); } document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();"
    },
    {
        "id": "dividend-yield-calculator", "title": "Dividend Yield", "desc": "Annual Dividend Yield percentage.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Annual Dividend Per Share (₹)</label><input type="number" id="d" class="input-3d text-2xl font-bold generic-input" value="45"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Current Share Price (₹)</label><input type="number" id="p" class="input-3d text-2xl font-bold generic-input" value="1500"></div>
        """,
        "outputs": """<div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Dividend Yield</p><p id="dy" class="text-4xl font-black text-profit">0%</p></div>""",
        "extra_scripts": "",
        "js_logic": "function calculate() { const d = parseFloat(document.getElementById('d').value)||0; const p = parseFloat(document.getElementById('p').value)||0; if(p) document.getElementById('dy').innerText = ((d/p)*100).toFixed(2) + '%'; } document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();"
    },
    {
        "id": "eps-calculator", "title": "Earnings Per Share (EPS)", "desc": "Calculate EPS from Net Income.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Net Income (₹)</label><input type="number" id="ni" class="input-3d text-2xl font-bold generic-input" value="5000000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Total Outstanding Shares</label><input type="number" id="s" class="input-3d text-2xl font-bold generic-input" value="100000"></div>
        """,
        "outputs": """<div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">EPS</p><p id="eps" class="text-4xl font-black text-amber-400">0</p></div>""",
        "extra_scripts": "",
        "js_logic": "function calculate() { const ni = parseFloat(document.getElementById('ni').value)||0; const s = parseFloat(document.getElementById('s').value)||0; if(s) document.getElementById('eps').innerText = (ni/s).toFixed(2); } document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();"
    },
    {
        "id": "roe-roce-calculator", "title": "ROE & ROCE", "desc": "Return on Equity & Capital Employed.",
        "inputs": """
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Net Income (₹)</label><input type="number" id="ni" class="input-3d text-2xl font-bold generic-input" value="100000"></div>
            <div><label class="block text-sm font-semibold mb-2 text-slate-300">Shareholders Equity (₹)</label><input type="number" id="se" class="input-3d text-2xl font-bold generic-input" value="500000"></div>
        """,
        "outputs": """<div class="bg-zinc-900 rounded-xl p-6 shadow-inner text-center"><p class="text-slate-400 text-sm">Return on Equity</p><p id="roe" class="text-4xl font-black text-amber-400">0%</p></div>""",
        "extra_scripts": "",
        "js_logic": "function calculate() { const ni = parseFloat(document.getElementById('ni').value)||0; const se = parseFloat(document.getElementById('se').value)||0; if(se) document.getElementById('roe').innerText = ((ni/se)*100).toFixed(2) + '%'; } document.querySelectorAll('.generic-input').forEach(i=>i.addEventListener('input', calculate)); calculate();"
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

print("Batch 2 calculators generated!")
