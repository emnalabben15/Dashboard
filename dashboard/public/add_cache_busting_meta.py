import re
from datetime import datetime

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add cache-busting meta tags after <head>
timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

old_head = r'<html lang="fr">\n    <head>'

new_head = f'''<html lang="fr">
    <head>
        <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
        <meta http-equiv="Pragma" content="no-cache">
        <meta http-equiv="Expires" content="0">
        <meta name="last-modified" content="{timestamp}">'''

content = re.sub(old_head, new_head, content)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Cache-busting meta tags added to dashboard.html')
