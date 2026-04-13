import os, sys

target_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frontend', 'src', 'App.jsx')

with open(target_file, 'r', encoding='utf-8') as f:
    content = f.read()

print("File loaded. Size:", len(content), "chars")

try:
    fixed = content.encode('latin-1').decode('utf-8')
    print("Full re-encode succeeded!")
    with open(target_file, 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(fixed)
    print("SUCCESS: Encoding fixed in", target_file)
except Exception as e:
    print("Full re-encode failed:", str(e))
    print("Applying manual replacement map...")
    
    rmap = [
        ('\xc3\xa1', 'a\u0301'), # fallback
    ]
    
    replacements = {}
    replacements['Ã\xa1'] = '\xe1'   # a with tilde
    replacements['Ã©'] = '\xe9'       # e accent
    replacements['Ã­'] = '\xed'       # i accent
    replacements['Ã³'] = '\xf3'       # o accent
    replacements['Ãº'] = '\xfa'       # u accent
    replacements['Ã±'] = '\xf1'       # n tilde
    replacements['Â¡'] = '\xa1'       # inverted !
    replacements['Â¿'] = '\xbf'       # inverted ?
    
    fixed = content
    for wrong, correct in replacements.items():
        fixed = fixed.replace(wrong, correct)
    
    with open(target_file, 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(fixed)
    print("Manual replacements applied.")

print("Done.")
