import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find and modify the doLogin function to set window.simpleAuthUser
# Look for the part where it hides the auth screen and add the simple auth user setup
old_pattern = r'(authScreen\.style\.display = "none";)'

new_pattern = r'''authScreen.style.display = "none";
                    // Set simplified auth user
                    window.simpleAuthUser = {
                        name: user,
                        department: dept.label,
                        deptKey: selectedDept
                    };
                    console.log("Simplified auth activated for:", user, dept.label);'''

content = re.sub(old_pattern, new_pattern, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Modified doLogin to set window.simpleAuthUser')
