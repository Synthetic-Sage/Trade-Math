import os
import re

files_to_process = [
    'style.css',
    'index.html',
    'brokerage-calculator.html',
    'cagr-calculator.html',
    'position-sizing-calculator.html'
]

replacements = {
    'bg-slate-900': 'bg-zinc-950',
    'slate-900': 'zinc-950',
    'slate-800': 'zinc-900',
    'slate-700': 'zinc-800',
    'blue-600': 'amber-600',
    'blue-500': 'amber-500',
    'blue-400': 'amber-400',
    'blue-700': 'amber-700',
    'emerald-500': 'yellow-500', # changing card accents to warm tones
    'emerald-700': 'yellow-700',
    'purple-500': 'orange-500',
    'purple-700': 'orange-700',
    'purple-400': 'orange-400',
    '#003366': '#18181B', # zinc-950 hex
    '#1d4ed8': '#d97706', # amber-600 shadow hex
    'rgba(37, 99, 235,': 'rgba(245, 158, 11,', # amber-500 rgb
    'rgba(59, 130, 246,': 'rgba(245, 158, 11,' # another blue rgb
}

for f in files_to_process:
    if not os.path.exists(f):
        continue
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    for old, new in replacements.items():
        content = content.replace(old, new)
        
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)

print('Phase 1: Visual Differentiation Complete!')
