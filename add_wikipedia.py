import os
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

# Map each file to its Wikipedia URL
WIKI_MAP = {
    # Python
    'variables.html':     'https://en.wikipedia.org/wiki/Variable_(computer_science)',
    'datatypes.html':     'https://en.wikipedia.org/wiki/Data_type',
    'lists.html':         'https://en.wikipedia.org/wiki/List_(abstract_data_type)',
    'tuples.html':        'https://en.wikipedia.org/wiki/Tuple',
    'dictionaries.html':  'https://en.wikipedia.org/wiki/Associative_array',
    'sets.html':          'https://en.wikipedia.org/wiki/Set_(abstract_data_type)',
    'loops.html':         'https://en.wikipedia.org/wiki/Control_flow#Loops',
    'functions.html':     'https://en.wikipedia.org/wiki/Function_(computer_programming)',
    'exception.html':     'https://en.wikipedia.org/wiki/Exception_handling',
    'file_handling.html': 'https://en.wikipedia.org/wiki/File_handling_in_C',

    # English
    'noun.html':          'https://en.wikipedia.org/wiki/Noun',
    'pronoun.html':       'https://en.wikipedia.org/wiki/Pronoun',
    'verb.html':          'https://en.wikipedia.org/wiki/Verb',
    'adjective.html':     'https://en.wikipedia.org/wiki/Adjective',
    'adverb.html':        'https://en.wikipedia.org/wiki/Adverb',
    'preposition.html':   'https://en.wikipedia.org/wiki/Preposition_and_postposition',
    'subject.html':       'https://en.wikipedia.org/wiki/Subject_(grammar)',
    'object.html':        'https://en.wikipedia.org/wiki/Object_(grammar)',
    'active.html':        'https://en.wikipedia.org/wiki/Active_voice',
    'passive.html':       'https://en.wikipedia.org/wiki/Passive_voice',
    'direct.html':        'https://en.wikipedia.org/wiki/Direct_speech',
    'indirect.html':      'https://en.wikipedia.org/wiki/Indirect_speech',
    'tenses_table.html':  'https://en.wikipedia.org/wiki/Grammatical_tense',
    'ifclause.html':      'https://en.wikipedia.org/wiki/Conditional_sentence',
    'error.html':         'https://en.wikipedia.org/wiki/Error_(linguistics)',
}

WIKI_BTN_TEMPLATE = '''    <div style="text-align:center; margin: 24px 0 8px;">
      <a href="{url}" target="_blank" rel="noopener noreferrer"
         style="display:inline-flex; align-items:center; gap:10px;
                padding: 13px 28px;
                background: linear-gradient(135deg, #3b82f6, #6366f1);
                color: white; text-decoration: none;
                border-radius: 50px; font-weight: 700; font-size: 15px;
                box-shadow: 0 6px 20px rgba(99,102,241,0.4);
                transition: transform 0.2s, box-shadow 0.2s;"
         onmouseover="this.style.transform='translateY(-3px)';this.style.boxShadow='0 10px 28px rgba(99,102,241,0.5)'"
         onmouseout="this.style.transform='';this.style.boxShadow='0 6px 20px rgba(99,102,241,0.4)'">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="white">
          <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14H9V8h2v8zm4 0h-2V8h2v8z"/>
        </svg>
        Read More on Wikipedia
      </a>
    </div>'''

folders = [
    r'e:\MINI PROJECT\templates\python',
    r'e:\MINI PROJECT\templates\english',
]

for folder in folders:
    for filename in os.listdir(folder):
        if not filename.endswith('.html'):
            continue
        path = os.path.join(folder, filename)
        url = WIKI_MAP.get(filename)
        if not url:
            print(f'NO URL mapped for {filename}, skipping.')
            continue

        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        # Avoid duplicating
        if 'wikipedia.org' in content:
            print(f'ALREADY HAS wiki link: {filename}')
            continue

        wiki_html = WIKI_BTN_TEMPLATE.format(url=url)

        # Inject after the "If You Still Have Any Doubt" heading
        pattern = re.compile(r'(<h2[^>]*>.*?[Dd]oubt.*?</h2>)', re.DOTALL)
        if pattern.search(content):
            new_content = pattern.sub(r'\1\n' + wiki_html, content, count=1)
        else:
            # Fallback: inject before </div>\n</body>
            new_content = content.replace('</body>', wiki_html + '\n</body>', 1)

        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'UPDATED {filename} -> {url}')

print('\nDone!')
