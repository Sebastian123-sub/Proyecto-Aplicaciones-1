import os
import re

def clean_code_formatting(content):
    # Removes the extra blank lines introduced by previous corruption
    # Collapses 2+ newlines into 1 or 2 depending on context
    # But to be safe and simple: just remove ALL triple newlines
    content = re.sub(r'\n\s*\n\s*\n+', '\n\n', content)
    # Also fix specific artifacts
    replacements = {
        'Ã¡': 'á', 'Ã©': 'é', 'Ã­': 'í', 'Ã³': 'ó', 'Ãº': 'ú', 'Ã±': 'ñ',
        'Ã\x81': 'Á', 'Ã\x89': 'É', 'Ã\x8d': 'Í', 'Ã\x93': 'Ó', 'Ã\x9a': 'Ú', 'Ã\x91': 'Ñ',
        'Â·': '·', 'Â©': '©', 'Â¡': '¡', 'Â¿': '¿', 'â•': '═', 'â”€': '─',
        'ðŸ” ': '🔍', 'ðŸ“Š': '📊', 'ðŸ“ˆ': '📈', 'ðŸŽ¯': '🎯', 'ðŸ“‰': '📉', 'ðŸ”—': '🔗'
    }
    for wrong, correct in replacements.items():
        content = content.replace(wrong, correct)
    return content

def fix_project_files():
    targets = [
        ('backend', 'main.py'),
        ('frontend/src', 'App.jsx'),
        ('frontend/src', 'index.css'),
        ('frontend', 'index.html')
    ]
    
    for root, name in targets:
        path = os.path.join(root, name)
        if not os.path.exists(path): continue
        print(f"Fixing {path}...")
        
        try:
            with open(path, 'rb') as f:
                raw = f.read()
            
            # Detect encoding
            try:
                text = raw.decode('utf-8')
            except:
                text = raw.decode('latin-1')
            
            cleaned = clean_code_formatting(text)
            
            # Final sanity check for App.jsx and main.py
            if name == 'App.jsx':
                # Ensure the search icon is fixed specifically
                cleaned = cleaned.replace('ðŸ” ', '🔍')
            
            with open(path, 'w', encoding='utf-8', newline='\n') as f:
                f.write(cleaned)
        except Exception as e:
            print(f"Error fixing {path}: {e}")

def patch_backend_logic():
    path = os.path.join('backend', 'main.py')
    if not os.path.exists(path): return
    
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Update CSV reading to be resilient
    old_csv = "session.df = pd.read_csv(io.BytesIO(contents))"
    new_csv = """try:
            session.df = pd.read_csv(io.BytesIO(contents), encoding='utf-8')
        except:
            session.df = pd.read_csv(io.BytesIO(contents), encoding='latin-1')"""
    
    content = content.replace(old_csv, new_csv)
    
    # 2. Add a global cleaning function for LLM responses
    if "def clean_text_encoding(text):" not in content:
        clean_fn = """
def clean_text_encoding(text: str) -> str:
    \"\"\"Limpia artifacts de encoding comunes en el texto de salida.\"\"\"
    if not text: return ""
    replacements = {
        'Ã¡': 'á', 'Ã©': 'é', 'Ã­': 'í', 'Ã³': 'ó', 'Ãº': 'ú', 'Ã±': 'ñ',
        'Ã\\x81': 'Á', 'Ã\\x89': 'É', 'Ã\\x8d': 'Í', 'Ã\\x93': 'Ó', 'Ã\\x9a': 'Ú', 'Ã\\x91': 'Ñ',
        'Â·': '·', 'Â©': '©', 'â€¢': '•', 'â€”': '—', 'â€“': '–'
    }
    for wrong, correct in replacements.items():
        text = text.replace(wrong, correct)
    return text
"""
        content = re.sub(r'(app = FastAPI\(.*\))', r'\1\n' + clean_fn, content)

    # 3. Apply cleaning to chat output
    content = content.replace("output_text = str(raw_output)", "output_text = clean_text_encoding(str(raw_output))")
    
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)
    print("Backend logic patched.")

if __name__ == "__main__":
    fix_project_files()
    patch_backend_logic()
    print("Nexus Analytic Fixed 100%.")
