import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add sample data injection after the entriesMap initialization
# Find the entriesMap initialization and add sample data after it
old_entries_map = r'let entriesMap = new Map\(\); // key = `\$\{period\}\|\$\{kpiRow\}\|\$\{col\}` → entry doc'

new_entries_map = '''let entriesMap = new Map(); // key = `${period}|${kpiRow}|${col}` → entry doc
                
                // Inject sample data for demonstration
                function injectSampleData() {
                    const sampleEntries = [
                        // Sample data for current period
                        { period: currentPeriodId, row: 7, col: "2026-06-01", value: "5", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 8, col: "2026-06-01", value: "2", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 11, col: "2026-06-01", value: "3", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 12, col: "2026-06-01", value: "15", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 13, col: "2026-06-01", value: "4", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 14, col: "2026-06-01", value: "20", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 7, col: "2026-06-02", value: "3", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 8, col: "2026-06-02", value: "1", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 11, col: "2026-06-02", value: "4", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 12, col: "2026-06-02", value: "18", author: "System", authorUid: "system", timestamp: new Date() },
                    ];
                    
                    sampleEntries.forEach(entry => {
                        const key = cellKey(entry.period, entry.row, entry.col);
                        entriesMap.set(key, entry);
                    });
                    
                    console.log("Sample data injected:", sampleEntries.length, "entries");
                }
                
                // Call sample data injection on load
                injectSampleData();'''

content = re.sub(old_entries_map, new_entries_map, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Injected sample data directly into dashboard')
