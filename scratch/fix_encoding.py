import os

def fix_content(content):
    # Fix common mojibake
    replacements = {
        'â€“': '–',
        'â€¦': '...',
        'â†’': '→',
        'ðŸ•': '🆕',
        'ðŸŒ¾': '🌾',
        'ðŸ§¡': '🧡',
        'ðŸŒŸ': '🌟',
        'ðŸ”¥': '🔥',
        'ðŸ ›': '🍛',
        'ðŸš›': '🚛',
        'ðŸ’»': '💻',
        'ðŸ —ï¸ ': '🏗️',
        'ðŸ ª': '🏪',
        'ðŸ ¥': '⚕️',
        'â­ ': '⭐',
        'âœ•': '×',
        'à¨ªà©°à¨œà¨¾à¨¬à©€': 'ਪੰਜਾਬੀ',
        'FranÃ§ais': 'Français',
        'EspaÃ±ol': 'Español',
        'âœ…': '✅',
        'â˜…': '★',
        'Â©': '©',
        'ðŸ‡®ðŸ‡³': '🇮🇳',
        'ðŸ‡¨ðŸ‡¦': '🇨🇦',
        'ðŸ‡ºðŸ‡¸': '🇺🇸'
    }
    for old, new in replacements.items():
        content = content.replace(old, new)
    
    # Remove WhatsApp
    content = content.replace('<li>✅ WhatsApp application alerts</li>', '')
    content = content.replace('Get WhatsApp alerts instantly when employers respond.', 'Connect directly through the platform.')
    content = content.replace('Phone (WhatsApp)', 'Phone Number')
    content = content.replace('<i class="fab fa-whatsapp"></i> Join Group', 'Join Community')
    content = content.replace('<a class="social-btn" href="#"><i class="fab fa-whatsapp"></i></a>', '')
    
    # Fix footer bug
    content = content.replace('Terms of Service</a></li>`n        <li><a href="imprint.html">Imprint</a></li>', 'Terms of Service</a></li>\n        <li><a href="imprint.html">Imprint</a></li>')
    
    # Fix remaining PunjabConnect
    content = content.replace('PunjabConnect', 'Calidesi')
    
    return content

files = [
    'f:/MILLIONAIRE-ROHITASH/CALIDESI/frontend/index.html',
    'f:/MILLIONAIRE-ROHITASH/CALIDESI/frontend/index-pa.html',
    'f:/MILLIONAIRE-ROHITASH/CALIDESI/frontend/index-fr.html',
    'f:/MILLIONAIRE-ROHITASH/CALIDESI/frontend/index-es.html',
    'f:/MILLIONAIRE-ROHITASH/CALIDESI/frontend/terms.html',
    'f:/MILLIONAIRE-ROHITASH/CALIDESI/frontend/privacy.html',
    'f:/MILLIONAIRE-ROHITASH/CALIDESI/frontend/imprint.html'
]

for f in files:
    if not os.path.exists(f): continue
    try:
        with open(f, 'r', encoding='latin-1') as file:
            content = file.read()
        
        fixed = fix_content(content)
        
        with open(f, 'w', encoding='utf-8') as file:
            file.write(fixed)
        print(f"Fixed {f}")
    except Exception as e:
        print(f"Error fixing {f}: {e}")
