
import re

with open(r'c:\Users\roman\OneDrive\Desktop\profesor-universitar-main\profesor-universitar-main (2)\profesor-universitar-main\StorageManager\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract the script content
script_match = re.search(r'<script>(.*?)</script>', content, re.DOTALL)
if script_match:
    script = script_match.group(1)
    
    braces = 0
    parens = 0
    brackets = 0
    
    for i, char in enumerate(script):
        if char == '{': braces += 1
        elif char == '}': braces -= 1
        elif char == '(': parens += 1
        elif char == ')': parens -= 1
        elif char == '[': brackets += 1
        elif char == ']': brackets -= 1
        
        if braces < 0: print(f"Unbalanced brace at char {i}")
        if parens < 0: print(f"Unbalanced paren at char {i}")
        if brackets < 0: print(f"Unbalanced bracket at char {i}")
        
    print(f"Final counts: Braces: {braces}, Parens: {parens}, Brackets: {brackets}")
else:
    print("No script tag found")
