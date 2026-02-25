
import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the LAST script tag's content (which is usually the main logic)
scripts = re.findall(r'<script>(.*?)</script>', content, re.DOTALL)
if scripts:
    script = scripts[-1] # Check the last one
    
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
    print("No script tag with content found")
