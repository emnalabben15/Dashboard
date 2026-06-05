import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Expand auth card size and styling
old_auth_card = r'#authScreen \.auth-card \{\s*width: min\(400px, 92vw\);\s*padding: 1\.1rem 1\.3rem 1\.3rem;'

new_auth_card = '''#authScreen .auth-card {
                width: min(500px, 92vw);
                padding: 2rem 2.5rem 2.5rem;'''

content = re.sub(old_auth_card, new_auth_card, content, flags=re.DOTALL)

# Add more spacing and visual elements to the auth screen
old_auth_field = r'<div class="auth-field">\s*<label>Votre nom</label>\s*<input\s*type="text"\s*id="authUser"\s*placeholder="Entrez votre nom"\s*autocomplete="username"\s*onkeydown="if \(event\.key === \'Enter\'\) doLogin\(\);"\s*/>\s*</div>'

new_auth_field = '''<div class="auth-field">
                    <label>Votre nom</label>
                    <input
                        type="text"
                        id="authUser"
                        placeholder="Entrez votre nom complet"
                        autocomplete="username"
                        onkeydown="if (event.key === 'Enter') doLogin();"
                        style="font-size: 1.1rem; padding: 0.9rem;"
                    />
                </div>

                <div style="text-align: center; margin: 1.5rem 0; color: var(--text-muted); font-size: 0.85rem;">
                    <p style="margin: 0;">🔐 Connexion simplifiée - Mot de passe non requis</p>
                    <p style="margin: 0.5rem 0 0; opacity: 0.7;">Sélectionnez votre département et entrez votre nom pour accéder</p>
                </div>'''

content = re.sub(old_auth_field, new_auth_field, content, flags=re.DOTALL)

# Make the auth button larger and more prominent
old_auth_btn = r'<button class="auth-btn" onclick="doLogin\(\)">\s*🚀 Entrer\s*</button>'

new_auth_btn = '''<button class="auth-btn" onclick="doLogin()" style="font-size: 1.2rem; padding: 1rem; margin-top: 1rem;">
                    🚀 Entrer
                </button>'''

content = re.sub(old_auth_btn, new_auth_btn, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Expanded auth page UI with larger card and better styling')
