import json
import re

# Read the historical data from JSON
with open('correct_historical_data.json', 'r', encoding='utf-8') as f:
    historical_data = json.load(f)

print(f"Loaded {len(historical_data)} historical entries from JSON")

# Read the dashboard HTML
with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Convert historical data to JavaScript array format
# Limit to first 2000 entries to avoid file size issues
historical_entries_js = json.dumps(historical_data[:2000], ensure_ascii=False)

# Replace the injectSampleData function
old_inject = r'''// Inject sample data for demonstration
                function injectSampleData\(\) \{
                    const sampleEntries = \[
                        // Sample data for current period
                        \{ period: currentPeriodId, row: 7, col: "2026-06-01", value: "5", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                    \];
                    sampleEntries\.forEach\(entry => \{
                        const key = cellKey\(entry\.period, entry\.row, entry\.col\);
                        entriesMap\.set\(key, entry\);
                    \}\);
                    console\.log\("Sample data injected:", sampleEntries\.length, "entries"\);
                \}'''

new_inject = f'''// Inject historical data from Excel file
                function injectSampleData() {{
                    const historicalEntries = {historical_entries_js};
                    
                    historicalEntries.forEach(entry => {{
                        const key = cellKey(entry.period, entry.row, entry.col);
                        entriesMap.set(key, entry);
                    }});
                    
                    console.log("Historical data injected:", historicalEntries.length, "entries");
                }}'''

content = re.sub(old_inject, new_inject, content, flags=re.DOTALL)

# Write the modified dashboard HTML
with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Historical data injected into dashboard.html')
print(f'Total entries: {len(historical_data[:2000])}')
