import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix doLogin to set window.simpleAuthUser
old_dologin = r'applyDeptRestrictions\(selectedDept\);\s*hideAuthScreen\(\);'

new_dologin = '''applyDeptRestrictions(selectedDept);
                    // Set simplified auth user
                    window.simpleAuthUser = {
                        name: user,
                        department: dept.label,
                        deptKey: selectedDept
                    };
                    console.log("Simplified auth activated for:", user, dept.label);
                    hideAuthScreen();'''

content = re.sub(old_dologin, new_dologin, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fixed doLogin to set window.simpleAuthUser')
