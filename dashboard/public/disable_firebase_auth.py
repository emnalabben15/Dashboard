import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Disable Firebase Auth by commenting out the entire Firebase Auth section
# Find the Firebase Auth import and initialization section
firebase_auth_pattern = r'(import \{.*?getAuth.*?firebase-auth\.js.*?;)'

# Comment out Firebase Auth imports
content = re.sub(firebase_auth_pattern, r'// \1', content, flags=re.DOTALL)

# Also disable the Firebase Auth initialization and email validation
# Find and comment out the ALLOWED_DOMAIN check
allowed_domain_pattern = r"(const ALLOWED_DOMAIN = 'figeac-aero\.com';)"
content = re.sub(allowed_domain_pattern, r'// \1  // Disabled - simplified auth', content)

# Disable email validation in the auth logic
email_validation_pattern = r"(if \(!email \|\| !email\.endsWith\(ALLOWED_DOMAIN\)\) \{.*?return;.*?\})"
content = re.sub(email_validation_pattern, r'// Email validation disabled', content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Firebase Auth email requirements disabled')
