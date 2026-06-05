import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Update auth screen with animation
old_auth_screen = r'''#authScreen \{
                position: fixed;
                inset: 0;
                z-index: 99999;
                background: radial-gradient\(ellipse at center, #0a0f1a 0%, #020408 100%\);
                display: flex;
                align-items: center;
                justify-content: center;
                font-family: "Inter", sans-serif;
            \}'''

new_auth_screen = '''#authScreen {
                position: fixed;
                inset: 0;
                z-index: 99999;
                background: radial-gradient(ellipse at center, #0a0f1a 0%, #020408 100%);
                display: flex;
                align-items: center;
                justify-content: center;
                font-family: "Inter", sans-serif;
                animation: fadeIn 0.5s ease;
            }
            @keyframes fadeIn {
                from { opacity: 0; }
                to { opacity: 1; }
            }'''

content = re.sub(old_auth_screen, new_auth_screen, content, flags=re.DOTALL)

# Update auth card
old_auth_card = r'''\.auth-card \{
                background: var\(--surface\);
                border: 1px solid var\(--border-glow\);
                border-radius: 24px;
                padding: 1\.5rem 1\.8rem 2rem;
                width: min\(480px, 92vw\);
                max-height: 96vh;
                overflow-y: auto;
                box-shadow:
                    0 30px 80px rgba\(0, 0, 0, 0\.7\),
                    0 0 60px rgba\(0, 212, 255, 0\.05\);
                position: relative;
            \}'''

new_auth_card = '''.auth-card {
                background: linear-gradient(135deg, rgba(15, 22, 35, 0.95) 0%, rgba(8, 12, 20, 0.98) 100%);
                border: 1px solid rgba(0, 212, 255, 0.15);
                border-radius: 20px;
                padding: 3rem 3.5rem;
                width: min(520px, 92vw);
                max-height: 96vh;
                overflow-y: auto;
                box-shadow:
                    0 30px 80px rgba(0, 0, 0, 0.7),
                    0 0 60px rgba(0, 212, 255, 0.15),
                    0 0 40px rgba(0, 212, 255, 0.1);
                position: relative;
                backdrop-filter: blur(20px);
                -webkit-backdrop-filter: blur(20px);
            }'''

content = re.sub(old_auth_card, new_auth_card, content, flags=re.DOTALL)

# Update auth logo text
old_auth_logo_text = r'''\.auth-logo-text \{
                font-family: "Syne", sans-serif;
                font-size: 1\.05rem;
                font-weight: 800;
                color: var\(--accent\);
                letter-spacing: 1px;
                margin-bottom: 0\.25rem;
            \}'''

new_auth_logo_text = '''.auth-logo-text {
                font-family: "Syne", sans-serif;
                font-size: 1.6rem;
                font-weight: 800;
                color: var(--text);
                letter-spacing: 2px;
                margin-bottom: 0.5rem;
                text-shadow: 0 0 30px rgba(0, 212, 255, 0.3);
            }'''

content = re.sub(old_auth_logo_text, new_auth_logo_text, content, flags=re.DOTALL)

# Update auth logo sub
old_auth_logo_sub = r'''\.auth-logo-sub \{
                font-size: 0\.7rem;
                color: var\(--text-muted\);
                letter-spacing: 2\.5px;
                text-transform: uppercase;
                font-weight: 600;
            \}'''

new_auth_logo_sub = '''.auth-logo-sub {
                font-size: 0.8rem;
                color: var(--accent);
                letter-spacing: 3px;
                text-transform: uppercase;
                font-weight: 600;
            }'''

content = re.sub(old_auth_logo_sub, new_auth_logo_sub, content, flags=re.DOTALL)

# Update auth badge
old_auth_badge = r'''\.auth-badge \{
                display: inline-block;
                padding: 0\.35rem 0\.9rem;
                border-radius: 8px;
                font-size: 0\.72rem;
                font-weight: 600;
                letter-spacing: 0\.5px;
            \}'''

new_auth_badge = '''.auth-badge {
                display: inline-block;
                padding: 0.6rem 1.5rem;
                border-radius: 12px;
                font-size: 0.85rem;
                font-weight: 700;
                letter-spacing: 1px;
                background: linear-gradient(135deg, rgba(0, 212, 255, 0.15) 0%, rgba(0, 102, 255, 0.15) 100%);
                border: 1px solid rgba(0, 212, 255, 0.3);
                box-shadow: 0 0 20px rgba(0, 212, 255, 0.2);
            }'''

content = re.sub(old_auth_badge, new_auth_badge, content, flags=re.DOTALL)

# Update auth department grid
old_auth_dept_grid = r'''\.auth-dept-grid \{
                display: grid;
                grid-template-columns: repeat\(3, 1fr\);
                gap: 0\.6rem;
                margin-bottom: 1\.2rem;
            \}
            \.auth-dept-btn \{
                background: var\(--surface2\);
                border: 1px solid var\(--border\);
                border-radius: 12px;
                padding: 0\.8rem 0\.4rem;
                text-align: center;
                cursor: pointer;
                transition: all 0\.2s ease;
                color: var\(--text-muted\);
            \}
            \.auth-dept-btn:hover \{
                background: var\(--surface3\);
                border-color: var\(--accent\);
                color: var\(--accent\);
                transform: translateY\(-2px\);
            \}
            \.auth-dept-btn\.selected \{
                background: rgba\(0, 212, 255, 0\.12\);
                border-color: var\(--accent\);
                color: var\(--accent\);
                box-shadow: 0 0 20px rgba\(0, 212, 255, 0\.25\);
            \}
            \.dept-icon \{
                font-size: 1\.3rem;
                margin-bottom: 0\.3rem;
                display: block;
            \}'''

new_auth_dept_grid = '''.auth-dept-grid {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 1rem;
                margin-bottom: 2rem;
            }
            .auth-dept-btn {
                background: linear-gradient(135deg, rgba(15, 22, 35, 0.8) 0%, rgba(8, 12, 20, 0.9) 100%);
                border: 1px solid rgba(0, 212, 255, 0.1);
                border-radius: 16px;
                padding: 1.25rem 0.75rem;
                text-align: center;
                cursor: pointer;
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                color: var(--text-muted);
                position: relative;
                overflow: hidden;
            }
            .auth-dept-btn::before {
                content: '';
                position: absolute;
                inset: 0;
                background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(0, 102, 255, 0.1) 100%);
                opacity: 0;
                transition: opacity 0.3s ease;
            }
            .auth-dept-btn:hover {
                border-color: var(--accent);
                color: var(--accent);
                transform: translateY(-4px) scale(1.02);
                box-shadow: 0 10px 30px rgba(0, 212, 255, 0.2);
            }
            .auth-dept-btn:hover::before {
                opacity: 1;
            }
            .auth-dept-btn.selected {
                background: linear-gradient(135deg, rgba(0, 212, 255, 0.2) 0%, rgba(0, 102, 255, 0.2) 100%);
                border-color: var(--accent);
                color: var(--accent);
                box-shadow: 0 0 30px rgba(0, 212, 255, 0.4), inset 0 0 20px rgba(0, 212, 255, 0.1);
                transform: scale(1.05);
            }
            .dept-icon {
                font-size: 2rem;
                margin-bottom: 0.5rem;
                display: block;
                filter: drop-shadow(0 0 10px rgba(0, 212, 255, 0.3));
            }'''

content = re.sub(old_auth_dept_grid, new_auth_dept_grid, content, flags=re.DOTALL)

# Update auth field
old_auth_field = r'''\.auth-field \{
                margin-bottom: 1\.2rem;
            \}
            \.auth-field label \{
                display: block;
                margin-bottom: 0\.4rem;
                font-size: 0\.8rem;
                color: var\(--text-muted\);
                font-weight: 500;
            \}
            \.auth-field input \{
                width: 100%;
                padding: 0\.75rem 1rem;
                background: var\(--surface2\);
                border: 1px solid var\(--border\);
                border-radius: 10px;
                color: var\(--text\);
                font-size: 1rem;
                font-family: inherit;
                transition: all 0\.2s ease;
            \}
            \.auth-field input:focus \{
                outline: none;
                border-color: var\(--accent\);
                box-shadow: 0 0 0 3px rgba\(0, 212, 255, 0\.1\);
            \}'''

new_auth_field = '''.auth-field {
                margin-bottom: 2rem;
            }
            .auth-field label {
                display: block;
                margin-bottom: 0.75rem;
                font-size: 0.9rem;
                color: var(--accent);
                font-weight: 600;
                letter-spacing: 0.5px;
                text-transform: uppercase;
            }
            .auth-field input {
                width: 100%;
                padding: 1rem 1.25rem;
                background: rgba(15, 22, 35, 0.8);
                border: 2px solid rgba(0, 212, 255, 0.15);
                border-radius: 14px;
                color: var(--text);
                font-size: 1.1rem;
                font-family: inherit;
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                backdrop-filter: blur(10px);
            }
            .auth-field input:focus {
                outline: none;
                border-color: var(--accent);
                box-shadow: 0 0 0 4px rgba(0, 212, 255, 0.15), 0 0 20px rgba(0, 212, 255, 0.2);
                transform: scale(1.01);
            }
            .auth-field input::placeholder {
                color: var(--text-muted);
                opacity: 0.5;
            }'''

content = re.sub(old_auth_field, new_auth_field, content, flags=re.DOTALL)

# Update auth button
old_auth_btn = r'''\.auth-btn \{
                width: 100%;
                padding: 0\.85rem 1\.5rem;
                background: var\(--gradient-1\);
                border: none;
                border-radius: 12px;
                color: white;
                font-size: 1rem;
                font-weight: 700;
                cursor: pointer;
                transition: all 0\.2s ease;
                text-transform: uppercase;
                letter-spacing: 1px;
            \}
            \.auth-btn:hover \{
                transform: translateY\(-2px\);
                box-shadow: 0 8px 24px rgba\(0, 212, 255, 0\.4\);
            \}'''

new_auth_btn = '''.auth-btn {
                width: 100%;
                padding: 1.25rem 2rem;
                background: linear-gradient(135deg, var(--accent) 0%, var(--accent2) 100%);
                border: none;
                border-radius: 16px;
                color: white;
                font-size: 1.2rem;
                font-weight: 800;
                cursor: pointer;
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                text-transform: uppercase;
                letter-spacing: 2px;
                position: relative;
                overflow: hidden;
                box-shadow: 0 10px 30px rgba(0, 212, 255, 0.3);
            }
            .auth-btn::before {
                content: '';
                position: absolute;
                inset: 0;
                background: linear-gradient(135deg, rgba(255, 255, 255, 0.2) 0%, rgba(255, 255, 255, 0.1) 100%);
                opacity: 0;
                transition: opacity 0.3s ease;
            }
            .auth-btn:hover {
                transform: translateY(-4px) scale(1.02);
                box-shadow: 0 15px 40px rgba(0, 212, 255, 0.5);
            }
            .auth-btn:hover::before {
                opacity: 1;
            }
            .auth-btn:active {
                transform: translateY(-2px) scale(0.98);
            }'''

content = re.sub(old_auth_btn, new_auth_btn, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Auth page design updated successfully')
