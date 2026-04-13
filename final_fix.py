import os
import re

def fix_app_jsx():
    path = os.path.join('frontend', 'src', 'App.jsx')
    if not os.path.exists(path): return
    
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    new_lines = []
    for line in lines:
        # Fix the specific corrupted labels
        if 'Análisis Exhaustivo' in line and 'label:' in line:
            line = "  { label: '🔍 Análisis Exhaustivo', query: 'Realiza un análisis exhaustivo y profundo de estos datos: estadísticas descriptivas completas, correlaciones entre variables, patrones clave, segmentación y recomendaciones estratégicas.' },\n"
        if 'Francisco Navarro' in line:
            line = "          Francisco Navarro &nbsp;·&nbsp; Darien Morales &nbsp;·&nbsp; Johan Rubiano\n"
        if 'new Date().getFullYear()' in line and ('©' in line or 'Â©' in line):
            line = "          © {new Date().getFullYear()}\n"
        
        # General cleaning for double-encoded chars
        line = line.replace('Â·', '·')
        line = line.replace('Â©', '©')
        line = line.replace('â”€', '─')
        line = line.replace('â•', '═')
        line = line.replace('âœ…', '✅')
        line = line.replace('Ã¡', 'á').replace('Ã©', 'é').replace('Ã­', 'í').replace('Ã³', 'ó').replace('Ãº', 'ú').replace('Ã±', 'ñ')
        line = line.replace('Ã\x81', 'Á').replace('Ã\x89', 'É').replace('Ã\x8d', 'Í').replace('Ã\x93', 'Ó').replace('Ã\x9a', 'Ú').replace('Ã\x91', 'Ñ')
        
        new_lines.append(line)
        
    with open(path, 'w', encoding='utf-8', newline='\r\n') as f:
        f.writelines(new_lines)
    print("Fixed App.jsx")

def fix_main_py():
    path = os.path.join('backend', 'main.py')
    if not os.path.exists(path): return
    
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix the PDF generation issue
    # We'll replace the problematic line with a more robust version
    old_pdf_line = "texto_seguro = texto_analisis.encode('latin-1', 'replace').decode('latin-1')"
    new_pdf_line = "texto_seguro = texto_analisis.replace('·', '*').replace('©', '(c)').replace('—', '-').replace('–', '-').encode('latin-1', 'replace').decode('latin-1')"
    
    content = content.replace(old_pdf_line, new_pdf_line)
    
    with open(path, 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(content)
    print("Fixed main.py")

fix_app_jsx()
fix_main_py()
print("Done.")
