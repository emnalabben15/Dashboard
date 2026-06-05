import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the saisie page script section and add a more aggressive initialization
# We'll add a direct call to render the grid right after the data injection

# First, let's add a simpler initialization that doesn't depend on events
aggressive_init = '''
// Aggressive initialization - force dashboard to load
(function() {
    console.log("Aggressive initialization starting...");
    
    function forceLoad() {
        console.log("Force load called");
        
        // Check if elements exist
        const wrap = document.getElementById("saisieGridWrap");
        const empty = document.getElementById("saisieEmpty");
        
        if (!wrap || !empty) {
            console.log("Elements not found, retrying...");
            setTimeout(forceLoad, 200);
            return;
        }
        
        console.log("Elements found, hiding loading message");
        empty.style.display = "none";
        
        // Check if KPI_DEFINITIONS is loaded
        if (!window.KPI_DEFINITIONS || !window.KPI_DEFINITIONS.length) {
            console.error("KPI_DEFINITIONS not loaded!");
            wrap.innerHTML = '<div class="saisie-empty">⚠ Erreur: KPI_DEFINITIONS non chargé</div>';
            return;
        }
        
        console.log("KPI_DEFINITIONS loaded:", window.KPI_DEFINITIONS.length, "KPIs");
        
        // Check if entriesMap exists
        if (typeof entriesMap === 'undefined') {
            console.error("entriesMap not defined!");
            return;
        }
        
        console.log("entriesMap size:", entriesMap.size, "entries");
        
        // Force renderGrid if it exists
        if (typeof renderGrid === 'function') {
            console.log("Calling renderGrid...");
            renderGrid();
        } else {
            console.error("renderGrid function not found!");
        }
    }
    
    // Try multiple times with different delays
    setTimeout(forceLoad, 100);
    setTimeout(forceLoad, 500);
    setTimeout(forceLoad, 1000);
    setTimeout(forceLoad, 2000);
})();
'''

# Insert this right after the injectSampleData call
insert_point = r'injectSampleData\(\);'

content = re.sub(insert_point, insert_point + aggressive_init, content, count=1)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Added aggressive initialization to force dashboard loading')
