import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the init function to ensure it always calls renderGrid
old_init = r'''function init\(\) \{
                        renderTabs\(\);
                        // Bypass Firebase - always use local data
                        subscribeToPeriod\(currentPeriodId\);
                        
                        // Original Firebase code \(disabled\)
                        // if \(window\.fbDb && window\.fbCurrentUser\) \{
                        //     subscribeToPeriod\(currentPeriodId\);
                        // \} else \{
                        //     // Dev/preview mode: render the grid empty, no Firestore subscription
                        //     const statusEl = \$\("saisieStatus"\);
                        //     if \(statusEl\) \{
                        //         statusEl\.classList\.remove\("online"\);
                        //         const t = \$\("saisieStatusText"\);
                        //         // if \(t\) t\.textContent = "mode preview \(auth désactivée\)";
                        //     \}
                        //     renderGrid\(\);
                        // \}
                    \}'''

new_init = '''function init() {
                        console.log("Initializing dashboard...");
                        renderTabs();
                        // Bypass Firebase - always use local data
                        subscribeToPeriod(currentPeriodId);
                    }'''

content = re.sub(old_init, new_init, content, flags=re.DOTALL)

# Fix subscribeToPeriod to ensure it always calls renderGrid
old_subscribe = r'''async function subscribeToPeriod\(periodId\) \{
                        const statusEl = \$\("saisieStatus"\);
                        const textEl = \$\("saisieStatusText"\);
                        if \(statusEl\) statusEl\.classList\.remove\("online"\);
                        // Bypass Firebase - work with local data only
                        if \(textEl\) textEl\.textContent = "Mode local \(données injectées\)";
                        renderGrid\(\);
                        return;
                        
                        // Original Firebase code \(disabled\)
                        if \(window\.fbDb && window\.fbCurrentUser\) \{'''

new_subscribe = '''async function subscribeToPeriod(periodId) {
                        console.log("Subscribing to period:", periodId);
                        const statusEl = $("saisieStatus");
                        const textEl = $("saisieStatusText");
                        if (statusEl) statusEl.classList.remove("online");
                        // Bypass Firebase - work with local data only
                        if (textEl) textEl.textContent = "Mode local (données injectées)";
                        
                        // Ensure KPI_DEFINITIONS is loaded
                        if (!window.KPI_DEFINITIONS || !window.KPI_DEFINITIONS.length) {
                            console.error("KPI_DEFINITIONS not loaded!");
                            if (textEl) textEl.textContent = "Erreur: KPI_DEFINITIONS non chargé";
                            return;
                        }
                        
                        console.log("KPI_DEFINITIONS loaded:", window.KPI_DEFINITIONS.length, "KPIs");
                        console.log("entriesMap size:", entriesMap.size, "entries");
                        
                        renderGrid();
                        return;
                        
                        // Original Firebase code (disabled)
                        if (window.fbDb && window.fbCurrentUser) {'''

content = re.sub(old_subscribe, new_subscribe, content, flags=re.DOTALL)

# Add a fallback to call init() directly if the event listeners don't work
# Find the end of the script and add a direct init call
fallback_init = '''
// Fallback: Ensure init is called
setTimeout(() => {
    if (typeof init === 'function') {
        console.log("Calling init() as fallback...");
        init();
    }
}, 500);'''

# Add the fallback before the closing script tag
content = content.replace('</script>', fallback_init + '</script>', 1)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fixed loading issue - added console logging and fallback init call')
