import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix canEditCurrent to accept simplified auth
old_can_edit = r'''function canEditCurrent\(\) \{
                        const p = periodById\(currentPeriodId\);
                        if \(!p\) return false;
                        if \(p\.editable\) return !!window\.fbCurrentUser;
                        return isAdmin\(\);
                    \}'''

new_can_edit = '''function canEditCurrent() {
                        const p = periodById(currentPeriodId);
                        if (!p) return false;
                        // Allow editing with simplified auth (name + department) or Firebase auth
                        if (p.editable) return !!(window.fbCurrentUser || window.simpleAuthUser);
                        return isAdmin();
                    }'''

content = re.sub(old_can_edit, new_can_edit, content, flags=re.DOTALL)

# Also fix writeCell to work with simplified auth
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

print('Fixed canEditCurrent and writeCell to work with simplified auth')
