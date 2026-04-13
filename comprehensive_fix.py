import os

def fix_binary(path):
    print(f"Binary fixing {path}...")
    with open(path, 'rb') as f:
        data = f.read()

    # Define replacements as bytes
    # These are common "double encoded" UTF-8 characters
    replacements = [
        # Emojis (corrupted versions seen in logs)
        (b'\xc3\xb0\xc5\xb8\xe2\x20\x9d', b'\xf0\x9f\x94\x8d'), # 🔍
        (b'\xc3\xb0\xc5\xb8\xe2\x20\x9c', b'\xf0\x9f\x93\x8a'), # 📊
        (b'\xc3\xb0\xc5\xb8\xe2\x20\x98', b'\xf0\x9f\x93\x88'), # 📈
        (b'\xc3\xb0\xc5\xb8\xca\xbd\xef\xbf\xbd', b'\xf0\x9f\x8e\xaf'), # 🎯
        (b'\xc3\xb0\xc5\xb8\xe2\x20\x99', b'\xf0\x9f\x93\x89'), # 📉
        (b'\xc3\xb0\xc5\xb8\xe2\x20\x9d', b'\xf0\x9f\x94\x8d'), # 🔍 (redundant check)
        
        # Spanish characters (Latin-1 read as UTF-8 then re-saved)
        (b'\xc3\x83\xc2\xa1', b'\xc3\xa1'), # á
        (b'\xc3\x83\xc2\xa9', b'\xc3\xa9'), # é
        (b'\xc3\x83\xc2\xad', b'\xc3\xad'), # í
        (b'\xc3\x83\xc2\xb3', b'\xc3\xb3'), # ó
        (b'\xc3\x83\xc2\xba', b'\xc3\xba'), # ú
        (b'\xc3\x83\xc2\xb1', b'\xc3\xb1'), # ñ
        (b'\xc3\x82\xc2\xa1', b'\xc2\xa1'), # ¡
        (b'\xc3\x82\xc2\xbf', b'\xc2\xbf'), # ¿
        (b'\xc3\x82\xc2\xb7', b'\xc2\xb7'), # ·
        (b'\xc3\x82\xc2\xa9', b'\xc2\xa9'), # ©
        
        # Border symbols
        (b'\xc3\xa2\xe2\u20ac\x15\xc3\xa2\xe2\u20ac\x15\xc3\xa2\xe2\u20ac\x15', b'\xe2\x95\x90\xe2\x95\x90\xe2\x95\x90'), # ═══
        (b'\xc3\xa2\xe2\u20ac\x15', b'\xe2\x95\x90'), # ═
        (b'\xc3\xa2\xe2\u20ac\x1c', b'\xe2\x94\x80'), # ─
    ]

    for wrong, correct in replacements:
        data = data.replace(wrong, correct)
    
    # Also fix the literal "Ã¡" etc if they were already turned into separate ASCII chars
    # This happens if the text was copy-pasted as literal text
    text_replacements = {
        'Ã¡': 'á', 'Ã©': 'é', 'Ã­': 'í', 'Ã³': 'ó', 'Ãº': 'ú', 'Ã±': 'ñ',
        'Â·': '·', 'Â©': '©', 'Â¡': '¡', 'Â¿': '¿', 'â•': '═', 'â”€': '─',
        'Ã\x81': 'Á', 'Ã\x89': 'É', 'Ã\x8d': 'Í', 'Ã\x93': 'Ó', 'Ã\x9a': 'Ú', 'Ã\x91': 'Ñ'
    }
    
    try:
        final_text = data.decode('utf-8')
        for w, c in text_replacements.items():
            final_text = final_text.replace(w, c)
        
        with open(path, 'w', encoding='utf-8', newline='\r\n') as f:
            f.write(final_text)
        print(f"Fixed {path} successfully.")
    except Exception as e:
        print(f"Text-phase fix failed for {path}: {str(e)}")
        # If decode fails, write the data as is (might still be improved)
        with open(path, 'wb') as f:
            f.write(data)

fix_binary('frontend/src/App.jsx')
fix_binary('backend/main.py')
