import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Completely bypass auth check for canEditCurrent
old_can_edit = r'''function canEditCurrent\(\) \{
                        const p = periodById\(currentPeriodId\);
                        if \(!p\) return false;
                        // Allow editing with simplified auth \(name \+ department\) or Firebase auth
                        if \(p\.editable\) return !!\(window\.fbCurrentUser \|\| window\.simpleAuthUser\);
                        return isAdmin\(\);
                    \}'''

new_can_edit = '''function canEditCurrent() {
                        const p = periodById(currentPeriodId);
                        if (!p) return false;
                        // TEMPORARY: Bypass auth check for testing
                        if (p.editable) return true; // Always allow editing for now
                        return isAdmin();
                    }'''

content = re.sub(old_can_edit, new_can_edit, content, flags=re.DOTALL)

# Also bypass auth check for writeCell
old_writecell = r'''async function writeCell\(periodId, row, col, rawVal\) \{
                        // Allow writing with simple auth or Firebase auth
                        if \(!window\.fbDb \|\| \(!window\.fbCurrentUser && !window\.simpleAuthUser\)\) \{
                            toastSaisie\("Non connecté \(mode preview\)", "error"\);
                            return;
                        \}'''

new_writecell = '''async function writeCell(periodId, row, col, rawVal) {
                        // TEMPORARY: Bypass auth check for testing
                        if (!window.fbDb) {
                            toastSaisie("Non connecté (mode preview)", "error");
                            return;
                        }'''

content = re.sub(old_writecell, new_writecell, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Bypassed auth checks for canEditCurrent and writeCell')
