import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove the aggressive initialization code
aggressive_init_pattern = r'// Aggressive initialization - force dashboard to load.*?setTimeout\(forceLoad, 2000\);\n\}\)\(\);'
content = re.sub(aggressive_init_pattern, '', content, flags=re.DOTALL)

# Restore original subscribeToPeriod function
old_subscribe = r'''async function subscribeToPeriod\(periodId\) \{
                        console\.log\("Subscribing to period:", periodId\);
                        const statusEl = \$\("saisieStatus"\);
                        const textEl = \$\("saisieStatusText"\);
                        if \(statusEl\) statusEl\.classList\.remove\("online"\);
                        // Bypass Firebase - work with local data only
                        if \(textEl\) textEl\.textContent = "Mode local \(données injectées\)";
                        
                        // Ensure KPI_DEFINITIONS is loaded
                        if \(!window\.KPI_DEFINITIONS \|\| !window\.KPI_DEFINITIONS\.length\) \{
                            console\.error\("KPI_DEFINITIONS not loaded!"\);
                            if \(textEl\) textEl\.textContent = "Erreur: KPI_DEFINITIONS non chargé";
                            return;
                        \}
                        
                        console\.log\("KPI_DEFINITIONS loaded:", window\.KPI_DEFINITIONS\.length, "KPIs"\);
                        console\.log\("entriesMap size:", entriesMap\.size, "entries"\);
                        
                        renderGrid\(\);
                        return;
                        
                        // Original Firebase code \(disabled\)
                        if \(window\.fbDb && window\.fbCurrentUser\) \{'''

new_subscribe = '''async function subscribeToPeriod(periodId) {
                        const statusEl = $("saisieStatus");
                        const textEl = $("saisieStatusText");
                        if (statusEl) statusEl.classList.remove("online");
                        // No auth → just render the empty grid, no Firestore call (avoids "permission denied")
                        if (!window.fbDb || !window.fbCurrentUser) {
                            if (textEl) textEl.textContent = "mode preview (auth désactivée)";
                            renderGrid();
                            return;
                        }
                        if (window.fbDb && window.fbCurrentUser) {'''

content = re.sub(old_subscribe, new_subscribe, content, flags=re.DOTALL)

# Restore original init function
old_init = r'''function init\(\) \{
                        console\.log\("Initializing dashboard\.\.\."\);
                        renderTabs\(\);
                        // Bypass Firebase - always use local data
                        subscribeToPeriod\(currentPeriodId\);
                    \}'''

new_init = '''function init() {
                        renderTabs();
                        if (window.fbDb && window.fbCurrentUser) {
                            subscribeToPeriod(currentPeriodId);
                        } else {
                            // Dev/preview mode: render the grid empty, no Firestore subscription
                            const statusEl = $("saisieStatus");
                            if (statusEl) {
                                statusEl.classList.remove("online");
                                const t = $("saisieStatusText");
                                if (t) t.textContent = "mode preview (auth désactivée)";
                            }
                            renderGrid();
                        }
                    }'''

content = re.sub(old_init, new_init, content, flags=re.DOTALL)

# Restore original writeCell function
old_writecell = r'''async function writeCell\(periodId, row, col, rawVal\) \{
                        // Bypass Firebase - save to local entriesMap only
                        const entry = \{
                            period: periodId,
                            row: row,
                            col: col,
                            value: rawVal,
                            author: window\.simpleAuthUser\?\.name \|\| "Local User",
                            authorUid: "local",
                            timestamp: new Date\(\)\.toISOString\(\)
                        \};
                        const key = cellKey\(periodId, row, col\);
                        entriesMap\.set\(key, entry\);
                        console\.log\("Saved locally:", key, rawVal\);
                        renderGrid\(\);
                        return;
                        
                        // Original Firebase code \(disabled\)
                        // const \{ doc, setDoc, deleteDoc, serverTimestamp \} = await loadFirestore\(\);'''

new_writecell = '''async function writeCell(periodId, row, col, rawVal) {
    if (!window.fbDb || !window.fbCurrentUser) {
        toastSaisie("Non connecté (mode preview)", "error");
        return;
    }
    const { doc, setDoc, deleteDoc, serverTimestamp } = await loadFirestore();'''

content = re.sub(old_writecell, new_writecell, content, flags=re.DOTALL)

# Remove the fallback init call
fallback_pattern = r'// Fallback: Ensure init is called.*?setTimeout\(\(\) => \{.*?\}, 500\);'
content = re.sub(fallback_pattern, '', content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Restored Firebase functionality - dashboard now requires Firebase for real-time syncing')
