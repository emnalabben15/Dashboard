import re
from datetime import datetime

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add a cache-busting timestamp to force browser reload
# Add this right after the opening <head> tag
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
cache_buster = f'''
    <!-- Cache buster - force reload on {timestamp} -->
    <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
    <meta http-equiv="Pragma" content="no-cache">
    <meta http-equiv="Expires" content="0">
'''

# Find the opening head tag and add cache-busting meta tags
head_pattern = r'(<head>)'
content = re.sub(head_pattern, r'\1' + cache_buster, content, count=1)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Added cache-busting meta tags to force browser reload')
