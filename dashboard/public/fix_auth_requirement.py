import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Modify canEditCurrent to allow editing without Firebase Auth
old_function = r'''function canEditCurrent\(\) \{
                const p = periodById\(currentPeriodId\);
                if \(!p\) return false;
                if \(p\.editable\) return !!window\.fbCurrentUser;
                return isAdmin\(\);
            \}'''

new_function = '''function canEditCurrent() {
                const p = periodById(currentPeriodId);
                if (!p) return false;
                // Simplified auth: allow editing if user has entered name and selected department
                if (p.editable) return !!(window.fbCurrentUser || window.simpleAuthUser);
                return isAdmin();
            }'''

content = re.sub(old_function, new_function, content, flags=re.DOTALL)

# Also modify writeCell to work without Firebase Auth
old_writecell = r'''async function writeCell\(periodId, row, col, rawVal\) \{
                        if \(!window\.fbDb \|\| !window\.fbCurrentUser\) \{
                            toastSaisie\("Non connecté \(mode preview\)", "error"\);
                            return;
                        \}'''

new_writecell = '''async function writeCell(periodId, row, col, rawVal) {
                        // Allow writing with simple auth or Firebase auth
                        if (!window.fbDb || (!window.fbCurrentUser && !window.simpleAuthUser)) {
                            toastSaisie("Non connecté (mode preview)", "error");
                            return;
                        }'''

content = re.sub(old_writecell, new_writecell, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Modified canEditCurrent and writeCell to work with simplified auth')
