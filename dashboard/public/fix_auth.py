import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the password field section with simplified version
old_pattern = r'<div class="auth-field">\s*<label>Identifiant</label>.*?<div class="auth-error" id="authError"></div>'
new_text = '''<div class="auth-field">
                    <label>Votre nom</label>
                    <input
                        type="text"
                        id="authUser"
                        placeholder="Entrez votre nom"
                        autocomplete="username"
                        onkeydown="if (event.key === 'Enter') doLogin();"
                    />
                </div>

                <button class="auth-btn" onclick="doLogin()">
                    🚀 Entrer
                </button>
                <div class="auth-error" id="authError"></div>'''

content = re.sub(old_pattern, new_text, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Password field removed from auth screen')
