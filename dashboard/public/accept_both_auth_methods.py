import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Modify init() to accept both Firebase auth and simplified auth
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
                                if \(t\) t\.textContent = "mode preview \(auth désactivée\)";
                            \}
                            renderGrid\(\);
                        \}
                    \}'''

new_init = '''function init() {
                        console.log("Initializing dashboard...");
                        renderTabs();
                        // Accept both Firebase auth and simplified auth
                        if (window.fbDb && (window.fbCurrentUser || window.simpleAuthUser)) {
                            console.log("User authenticated, subscribing to period");
                            subscribeToPeriod(currentPeriodId);
                        } else {
                            // Dev/preview mode: render the grid with local data
                            console.log("No Firebase auth, using local mode");
                            const statusEl = $("saisieStatus");
                            if (statusEl) {
                                statusEl.classList.remove("online");
                                const t = $("saisieStatusText");
                                if (t) t.textContent = "Mode local (auth simplifiée)";
                            }
                            renderGrid();
                        }
                    }'''

content = re.sub(old_init, new_init, content, flags=re.DOTALL)

# Modify subscribeToPeriod to accept both auth methods
old_subscribe = r'''async function subscribeToPeriod\(periodId\) \{
                        const statusEl = \$\("saisieStatus"\);
                        const textEl = \$\("saisieStatusText"\);
                        if \(statusEl\) statusEl\.classList\.remove\("online"\);
                        // No auth → just render the empty grid, no Firestore call \(avoids "permission denied"\)
                        if \(!window\.fbDb \|\| !window\.fbCurrentUser\) \{
                            if \(textEl\) textEl\.textContent = "mode preview \(auth désactivée\)";
                            renderGrid\(\);
                            return;
                        \}
                        if \(window\.fbDb && window\.fbCurrentUser\) \{'''

new_subscribe = '''async function subscribeToPeriod(periodId) {
                        console.log("Subscribing to period:", periodId);
                        const statusEl = $("saisieStatus");
                        const textEl = $("saisieStatusText");
                        if (statusEl) statusEl.classList.remove("online");
                        
                        // Accept both Firebase auth and simplified auth
                        if (!window.fbDb || (!window.fbCurrentUser && !window.simpleAuthUser)) {
                            if (textEl) textEl.textContent = "Mode local (auth simplifiée)";
                            renderGrid();
                            return;
                        }
                        
                        // If Firebase auth exists, use it for real-time sync
                        if (window.fbDb && window.fbCurrentUser) {'''

content = re.sub(old_subscribe, new_subscribe, content, flags=re.DOTALL)

# Modify writeCell to accept both auth methods
old_writecell = r'''async function writeCell\(periodId, row, col, rawVal\) \{
    if \(!window\.fbDb \|\| !window\.fbCurrentUser\) \{
        toastSaisie\("Non connecté \(mode preview\)", "error"\);
        return;
    \}
    const \{ doc, setDoc, deleteDoc, serverTimestamp \} = await loadFirestore\(\);'''

new_writecell = '''async function writeCell(periodId, row, col, rawVal) {
    // Accept both Firebase auth and simplified auth
    if (!window.fbDb || (!window.fbCurrentUser && !window.simpleAuthUser)) {
        toastSaisie("Non connecté", "error");
        return;
    }
    
    // If using simplified auth, save to local entriesMap only
    if (window.simpleAuthUser && !window.fbCurrentUser) {
        const entry = {
            period: periodId,
            row: row,
            col: col,
            value: rawVal,
            author: window.simpleAuthUser.name,
            authorUid: "local",
            timestamp: new Date().toISOString()
        };
        const key = cellKey(periodId, row, col);
        entriesMap.set(key, entry);
        console.log("Saved locally:", key, rawVal);
        renderGrid();
        return;
    }
    
    // If using Firebase auth, save to Firestore for real-time sync
    const { doc, setDoc, deleteDoc, serverTimestamp } = await loadFirestore();'''

content = re.sub(old_writecell, new_writecell, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Modified dashboard to accept both Firebase auth and simplified auth')
