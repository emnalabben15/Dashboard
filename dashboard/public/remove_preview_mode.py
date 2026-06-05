import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove preview mode check in writeCell
old_writecell_check = r'''async function writeCell\(periodId, row, col, rawVal\) \{
                        // TEMPORARY: Bypass auth check for testing
                        if \(!window\.fbDb\) \{
                            toastSaisie\("Non connecté \(mode preview\)", "error"\);
                            return;
                        \}'''

new_writecell_check = '''async function writeCell(periodId, row, col, rawVal) {
                        // Bypass Firebase requirement for standalone operation
                        // if (!window.fbDb) {
                        //     toastSaisie("Non connecté (mode preview)", "error");
                        //     return;
                        // }'''

content = re.sub(old_writecell_check, new_writecell_check, content, flags=re.DOTALL)

# Remove preview mode check in subscribeToPeriod
old_subscribe_check = r'''// No auth → just render the empty grid, no Firestore call \(avoids "permission denied"\)
                        if \(!window\.fbDb \|\| !window\.fbCurrentUser\) \{
                            if \(textEl\) textEl\.textContent = "mode preview \(auth désactivée\)";
                            renderGrid\(\);
                            return;
                        \}'''

new_subscribe_check = '''// No auth → render grid with local data
                        // if (!window.fbDb || !window.fbCurrentUser) {
                        //     if (textEl) textEl.textContent = "mode preview (auth désactivée)";
                        //     renderGrid();
                        //     return;
                        // }'''

content = re.sub(old_subscribe_check, new_subscribe_check, content, flags=re.DOTALL)

# Remove preview mode check in init function
old_init_check = r'''if \(t\) t\.textContent = "mode preview \(auth désactivée\)";'''

new_init_check = '''// if (t) t.textContent = "mode preview (auth désactivée)";'''

content = re.sub(old_init_check, new_init_check, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Removed preview mode restrictions - dashboard now works without Firebase')
