import os

def final_polish():
    path = os.path.join('frontend', 'src', 'App.jsx')
    if not os.path.exists(path): return
    
    with open(path, 'r', encoding='utf-8') as f:
        # read the whole text and fix the multiple newlines issue
        text = f.read()
        
    # Replace multiple newlines caused by the previous script error
    # We want to replace triple or double newlines that are just empty space
    # but be careful not to eat intentionally spaced code.
    # Actually, a better way is to just filter lines.
    lines = text.splitlines()
    cleaned_lines = []
    for line in lines:
        stripped = line.strip()
        # Fix the emoji one more time
        if 'label:' in line and 'Análisis Exhaustivo' in line:
            line = "  { label: '🔍 Análisis Exhaustivo', query: 'Realiza un análisis exhaustivo y profundo de estos datos: estadísticas descriptivas completas, correlaciones entre variables, patrones clave, segmentación y recomendaciones estratégicas.' },"
        
        # If the line is empty and the previous line was also empty, skip it.
        # But we also have these weird gaps.
        if stripped == "" and cleaned_lines and cleaned_lines[-1].strip() == "":
            continue
        cleaned_lines.append(line)
        
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write("\n".join(cleaned_lines))
    print("Fixed App.jsx newlines and emojis")

final_polish()
