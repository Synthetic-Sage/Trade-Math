import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and f not in ['privacy-policy.html', 'terms-of-service.html', 'disclaimer.html', 'about.html', 'contact.html']]

new_footer = """    <footer class="border-t border-slate-800 bg-slate-900/80 backdrop-blur-md z-50 mt-auto">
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
    </footer>"""

for f in html_files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # regex to replace footer
    content = re.sub(r'<footer.*?</footer>', new_footer, content, flags=re.DOTALL)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
print('Footers updated!')
