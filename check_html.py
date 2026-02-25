
import re

with open(r'c:\Users\roman\OneDrive\Desktop\profesor-universitar-main\profesor-universitar-main (2)\profesor-universitar-main\StorageManager\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

tags = re.findall(r'<([a-zA-Z0-9]+)', content)
closed_tags = re.findall(r'</([a-zA-Z0-9]+)', content)

tag_counts = {}
for t in tags:
    tag_counts[t.lower()] = tag_counts.get(t.lower(), 0) + 1

for t in closed_tags:
    tag_counts[t.lower()] = tag_counts.get(t.lower(), 0) - 1

# Exclude self-closing tags or tags that don't need closing in HTML5
exclude = ['meta', 'link', 'br', 'hr', 'img', 'input', 'input', '!', 'doctype']

for t, count in tag_counts.items():
    if count != 0 and t not in exclude:
        print(f"Tag <{t}> is unbalanced by {count}")
