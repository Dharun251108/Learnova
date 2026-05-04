import os
import re

files_to_update = [
    'templates/games/snake.html',
    'templates/games/rps.html',
    'templates/games/tictactoe.html',
    'templates/games/chess.html',
    'templates/tools/calculator.html',
    'templates/tools/currency.html'
]

replacement = '<a href="/dashboard" style="position: absolute; top: 20px; right: 20px; text-decoration: none; color: inherit; font-weight: bold; font-size: 16px; opacity: 0.8; transition: 0.3s; z-index: 1000;" onmouseover="this.style.opacity=\'1\'" onmouseout="this.style.opacity=\'0.8\'">🏠 Dashboard</a>'

for file_path in files_to_update:
    full_path = os.path.join(r'e:\MINI PROJECT', file_path)
    if os.path.exists(full_path):
        with open(full_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Regex to match the old Dashboard links
        pattern = r'<a href="/dashboard"[^>]*>🏠\s*Dashboard</a>'
        new_content = re.sub(pattern, replacement, content)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'Updated {file_path}')

# Now fix games.html
games_path = r'e:\MINI PROJECT\templates\games.html'
with open(games_path, 'r', encoding='utf-8') as f:
    games_content = f.read()

games_replacement = """<nav style="position: absolute; top: 20px; right: 20px; display: flex; gap: 20px;">
    <a href="/dashboard" style="text-decoration: none; color: white; font-weight: bold; font-size: 16px; opacity: 0.8; transition: 0.3s;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.8'">🏠 Dashboard</a>
    <a href="/logout" style="text-decoration: none; color: #ef4444; font-weight: bold; font-size: 16px; opacity: 0.8; transition: 0.3s;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.8'">🚪 Logout</a>
</nav>"""

games_content = re.sub(r'<nav>.*?</nav>', games_replacement, games_content, flags=re.DOTALL)
with open(games_path, 'w', encoding='utf-8') as f:
    f.write(games_content)
print("Updated games.html")
