import os

path = "frontend/src/App.jsx"
with open(path, "rb") as f:
    content = f.read()

# Try to find the broken string in bytes or just replace the last few chars
# Since I know the end of the file is corrupted, I will just rewrite the last part properly.

# Let's read it as text and fix it
try:
    text = content.decode('utf-8')
except:
    text = content.decode('latin-1')

# Fix the specific "e x p o r t" issue
import re
text = re.sub(r'e\s+x\s+p\s+o\s+r\s+t\s+d\s+e\s+f\s+a\s+u\s+l\s+t\s+A\s+p\s+p\s*;', 'export default App;', text)

# Ensure the file ends correctly
if "export default App;" not in text:
    text += "\nexport default App;"

with open(path, "w", encoding="utf-8") as f:
    f.write(text)
