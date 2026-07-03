import os

def get_html(title, content):
    return f"""<!DOCTYPE html>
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
<body class="bg-slate-900 text-slate-100 font-sans antialiased min-h-screen flex flex-col relative overflow-x-hidden">

    <nav class="glass-card !rounded-none !border-x-0 !border-t-0 z-50 sticky top-0">
        <div class="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center relative">
            <a href="index.html" class="flex items-center gap-3 text-2xl font-extrabold tracking-tight">
                <div class="w-8 h-8 bg-blue-600 rounded-lg transform rotate-12 shadow-lg shadow-blue-500/50"></div>
                TradeMath
            </a>
            <div class="hidden md:flex gap-8 font-semibold text-sm">
                <a href="brokerage-calculator.html" class="hover:text-blue-400 transition-colors">Brokerage</a>
                <a href="cagr-calculator.html" class="hover:text-blue-400 transition-colors">CAGR</a>
                <a href="position-sizing-calculator.html" class="hover:text-blue-400 transition-colors">Position Sizing</a>
            </div>
        </div>
    </nav>

    <main class="flex-grow z-10 max-w-4xl mx-auto px-6 py-12 w-full">
        <h1 class="text-4xl font-black mb-8 drop-shadow-lg text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-white">{title}</h1>
        <div class="glass-card p-8 glowing-border prose prose-invert max-w-none text-slate-300">
            {content}
        </div>
    </main>

    <footer class="border-t border-slate-800 bg-slate-900/80 backdrop-blur-md z-50 mt-auto">
        <div class="max-w-7xl mx-auto px-6 py-12">
            <div class="grid grid-cols-1 md:grid-cols-4 gap-8 mb-8 text-sm">
                <div>
                    <h3 class="font-bold text-white mb-4">TradeMath</h3>
                    <p class="text-slate-500">Advanced financial calculators for day traders and investors. Precision analytics with zero compromise.</p>
                </div>
                <div>
                    <h3 class="font-bold text-white mb-4">Tools</h3>
                    <ul class="space-y-2 text-slate-500">
                        <li><a href="brokerage-calculator.html" class="hover:text-blue-400">Brokerage Calculator</a></li>
                        <li><a href="cagr-calculator.html" class="hover:text-blue-400">CAGR Calculator</a></li>
                        <li><a href="position-sizing-calculator.html" class="hover:text-blue-400">Position Sizing</a></li>
                    </ul>
                </div>
                <div>
                    <h3 class="font-bold text-white mb-4">Company</h3>
                    <ul class="space-y-2 text-slate-500">
                        <li><a href="about.html" class="hover:text-blue-400">About Us</a></li>
                        <li><a href="contact.html" class="hover:text-blue-400">Contact</a></li>
                    </ul>
                </div>
                <div>
                    <h3 class="font-bold text-white mb-4">Legal &amp; Compliance</h3>
                    <ul class="space-y-2 text-slate-500">
                        <li><a href="privacy-policy.html" class="hover:text-blue-400">Privacy Policy</a></li>
                        <li><a href="terms-of-service.html" class="hover:text-blue-400">Terms of Service</a></li>
                        <li><a href="disclaimer.html" class="hover:text-blue-400 font-bold text-slate-400">Financial Disclaimer</a></li>
                    </ul>
                </div>
            </div>
            <div class="border-t border-slate-800 pt-8 flex flex-col md:flex-row justify-between items-center text-slate-500 text-xs font-semibold">
                <p>&copy; 2026 TradeMath Terminal. All rights reserved.</p>
                <p class="mt-4 md:mt-0">Not SEBI Registered. For educational purposes only.</p>
            </div>
        </div>
    </footer>
</body>
</html>"""

pages = {
    'privacy-policy.html': ('Privacy Policy', '<p><strong>Last Updated: July 2026</strong></p><p>Your privacy is important to us. TradeMath ("we", "our") does not collect, store, or sell any of your financial data. All calculations are performed locally in your browser. We may collect basic analytics data (such as page views and browser type) to improve the quality of our service. By using this site, you consent to this standard data collection.</p>'),
    'terms-of-service.html': ('Terms of Service', '<p><strong>Last Updated: July 2026</strong></p><p>By accessing TradeMath, you agree to these Terms of Service. You agree to use the calculators for informational purposes only. We reserve the right to modify or terminate the service at any time without prior notice. We do not guarantee the accuracy or reliability of the tools provided.</p>'),
    'disclaimer.html': ('Financial Disclaimer', '<h2 class="text-2xl font-bold text-loss mb-4">CRITICAL WARNING</h2><p><strong>TradeMath is NOT SEBI Registered.</strong></p><p>The calculators and information provided on TradeMath are for educational and informational purposes only. They do not constitute financial advice, investment advice, trading advice, or any other sort of advice.</p><p>Trading in the stock market involves substantial risk. You should carefully consider whether trading is suitable for you in light of your circumstances, knowledge, and financial resources. You may lose all or more of your initial investment.</p>'),
    'about.html': ('About Us', '<p>TradeMath was built to solve a simple problem: Day traders and investors need fast, precise, and beautiful tools to calculate their risk, returns, and taxes without navigating clunky broker interfaces.</p><p>We provide advanced calculators with zero compromise on design or data privacy. Everything runs in your browser.</p>'),
    'contact.html': ('Contact', '<p>If you have any questions, bug reports, or feature requests for new calculators, please reach out to us at:</p><p class="font-bold text-white mt-4 text-xl">hello@trademath.local</p><p class="mt-8">We aim to respond to all inquiries within 48 hours.</p>')
}

for filename, (title, content) in pages.items():
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(get_html(title, content))

print("Compliance pages created!")
