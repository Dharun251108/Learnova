import os
files_to_edit = [
    'e:/MINI PROJECT/templates/games/tictactoe.html',
    'e:/MINI PROJECT/templates/games/rps.html',
    'e:/MINI PROJECT/templates/games/chess.html',
    'e:/MINI PROJECT/templates/tools/calculator.html',
    'e:/MINI PROJECT/templates/tools/currency.html'
]

html_to_inject = '<a href="/dashboard" style="position: absolute; top: 20px; left: 20px; text-decoration: none; color: white; background: rgba(255,255,255,0.1); padding: 10px 15px; border-radius: 8px; font-weight: bold; border: 1px solid rgba(255,255,255,0.2); z-index: 1000;">🏠 Dashboard</a>'

for filepath in files_to_edit:
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        if '🏠 Dashboard' not in content:
            content = content.replace('<body>', '<body>\n' + html_to_inject)
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f'Injected in {filepath}')
