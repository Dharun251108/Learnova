import os
import re
import sys

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

folders = [
    r'e:\MINI PROJECT\templates\games',
    r'e:\MINI PROJECT\templates\english',
    r'e:\MINI PROJECT\templates\python',
    r'e:\MINI PROJECT\templates\tools',
    r'e:\MINI PROJECT\templates\bulider',
]

NEW_BTN = '<a href="javascript:history.back()" style="position: absolute; top: 20px; right: 20px; text-decoration: none; color: inherit; font-weight: bold; font-size: 15px; opacity: 0.75; transition: opacity 0.2s; z-index: 1000;" onmouseover="this.style.opacity=\'1\'" onmouseout="this.style.opacity=\'0.75\'">&#8592; Back</a>'

# 1) Remove ALL existing back/dashboard anchor variants
REMOVE_PATTERNS = [
    # already converted: javascript:history.back() links
    re.compile(r'<a\s+href=["\']javascript:history\.back\(\)["\'][^>]*>.*?</a>', re.DOTALL | re.IGNORECASE),
    # Absolute-positioned dashboard links (games/tools style inline)
    re.compile(r'<a\s+href=["\']/dashboard["\'][^>]*style=["\'][^"\']*position:\s*absolute[^"\']*["\'][^>]*>.*?</a>', re.DOTALL | re.IGNORECASE),
    # class="back-btn" anchors (can span multiple lines)
    re.compile(r'<a\s[^>]*class=["\'][^"\']*\bback-btn\b[^"\']*["\'][^>]*>.*?</a>', re.DOTALL | re.IGNORECASE),
    # class="btn-back" anchors
    re.compile(r'<a\s[^>]*class=["\'][^"\']*\bbtn-back\b[^"\']*["\'][^>]*>.*?</a>', re.DOTALL | re.IGNORECASE),
    # class="back-link" anchors
    re.compile(r'<a\s[^>]*class=["\'][^"\']*\bback-link\b[^"\']*["\'][^>]*>.*?</a>', re.DOTALL | re.IGNORECASE),
    # Text-based: "Back to Dashboard" or "Return to Dashboard" anchors
    re.compile(r'<a\s[^>]+href=["\'][^"\']*dashboard["\'][^>]*>\s*(?:&#8592;|&larr;|⬅|←)?\s*(?:Back\s*to\s*|Return\s*to\s*)?Dashboard\s*</a>', re.DOTALL | re.IGNORECASE),
]

updated = []
skipped = []

for folder in folders:
    for root, dirs, files in os.walk(folder):
        for filename in files:
            if not filename.endswith('.html'):
                continue
            path = os.path.join(root, filename)
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()

            new_content = content
            for pat in REMOVE_PATTERNS:
                new_content = pat.sub('', new_content)

            # Now inject a single NEW_BTN right after <body>
            if new_content != content or '<a href="javascript:history.back()"' not in content:
                # Only inject if not already there
                if '<a href="javascript:history.back()"' not in new_content:
                    new_content = re.sub(r'(<body[^>]*>)', r'\1\n' + NEW_BTN + '\n', new_content, count=1, flags=re.IGNORECASE)

            if new_content != content:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                updated.append(filename)
            else:
                skipped.append(filename)

print("=== UPDATED ===")
for f in updated:
    print(" OK", f)

print("\n=== NO CHANGE ===")
for f in skipped:
    print(" -- ", f)
