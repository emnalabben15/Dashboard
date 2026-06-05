import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove all Firebase checks in subscribeToPeriod to make it work with local data only
old_subscribe = r'''async function subscribeToPeriod\(periodId\) \{
                        const statusEl = \$\("saisieStatus"\);
                        const textEl = \$\("saisieStatusText"\);
                        if \(statusEl\) statusEl\.classList\.remove\("online"\);
                        // No auth → render grid with local data
                        // if \(!window\.fbDb \|\| !window\.fbCurrentUser\) \{
                        //     if \(textEl\) textEl\.textContent = "mode preview \(auth désactivée\)";
                        //     renderGrid\(\);
                        //     return;
                        // \}
                        if \(window\.fbDb && window\.fbCurrentUser\) \{'''

new_subscribe = '''async function subscribeToPeriod(periodId) {
                        const statusEl = $("saisieStatus");
                        const textEl = $("saisieStatusText");
                        if (statusEl) statusEl.classList.remove("online");
                        // Bypass Firebase - work with local data only
                        if (textEl) textEl.textContent = "Mode local (données injectées)";
                        renderGrid();
                        return;
                        
                        // Original Firebase code (disabled)
                        if (window.fbDb && window.fbCurrentUser) {'''

content = re.sub(old_subscribe, new_subscribe, content, flags=re.DOTALL)

# Also bypass the init function Firebase check
old_init = r'''function init\(\) \{
                        renderTabs\(\);
                        if \(window\.fbDb && window\.fbCurrentUser\) \{
                            subscribeToPeriod\(currentPeriodId\);
                        \} else \{
                            // Dev/preview mode: render the grid empty, no Firestore subscription
                            const statusEl = \$\("saisieStatus"\);
                            if \(statusEl\) \{
                                statusEl\.classList\.remove\("online"\);
                                const t = \$\("saisieStatusText"\);
                                // if \(t\) t\.textContent = "mode preview \(auth désactivée\)";
                            \}
                            renderGrid\(\);
                        \}
                    \}'''

new_init = '''function init() {
                        renderTabs();
                        // Bypass Firebase - always use local data
                        subscribeToPeriod(currentPeriodId);
                        
                        // Original Firebase code (disabled)
                        // if (window.fbDb && window.fbCurrentUser) {
                        //     subscribeToPeriod(currentPeriodId);
                        // } else {
                        //     // Dev/preview mode: render the grid empty, no Firestore subscription
                        //     const statusEl = $("saisieStatus");
                        //     if (statusEl) {
                        //         statusEl.classList.remove("online");
                        //         const t = $("saisieStatusText");
                        //         // if (t) t.textContent = "mode preview (auth désactivée)";
                        //     }
                        //     renderGrid();
                        // }
                    }'''

content = re.sub(old_init, new_init, content, flags=re.DOTALL)

# Remove Firebase requirement from writeCell completely
old_writecell = r'''async function writeCell\(periodId, row, col, rawVal\) \{
                        // Bypass Firebase requirement for standalone operation
                        // if \(!window\.fbDb\) \{
                        //     toastSaisie\("Non connecté \(mode preview\)", "error"\);
                        //     return;
                        // \}
                        const \{ doc, setDoc, deleteDoc, serverTimestamp \} = await loadFirestore\(\);'''

new_writecell = '''async function writeCell(periodId, row, col, rawVal) {
                        // Bypass Firebase - save to local entriesMap only
                        const entry = {
                            period: periodId,
                            row: row,
                            col: col,
                            value: rawVal,
                            author: window.simpleAuthUser?.name || "Local User",
                            authorUid: "local",
                            timestamp: new Date().toISOString()
                        };
                        const key = cellKey(periodId, row, col);
                        entriesMap.set(key, entry);
                        console.log("Saved locally:", key, rawVal);
                        renderGrid();
                        return;
                        
                        // Original Firebase code (disabled)
                        // const { doc, setDoc, deleteDoc, serverTimestamp } = await loadFirestore();'''

content = re.sub(old_writecell, new_writecell, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Completely bypassed Firebase - dashboard now works with local data only')
