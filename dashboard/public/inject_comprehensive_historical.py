import json
import re

# Read the extracted historical data
with open('historical_data_extracted.json', 'r', encoding='utf-8') as f:
    historical_data = json.load(f)

# Convert to dashboard format
dashboard_entries = []

# Process 2025 weekly data
for item in historical_data['2025_weekly']:
    period = item['period']
    row = item['row']
    
    # Add objective value
    if item['objective']:
        dashboard_entries.append({
            'period': period,
            'row': row,
            'col': 'objective',
            'value': item['objective'],
            'author': 'System',
            'authorUid': 'system',
            'timestamp': '2025-01-01T00:00:00Z'
        })
    
    # Add actual value
    if item['actual']:
        dashboard_entries.append({
            'period': period,
            'row': row,
            'col': 'actual',
            'value': item['actual'],
            'author': 'System',
            'authorUid': 'system',
            'timestamp': '2025-01-01T00:00:00Z'
        })

# Process 2026 monthly data
for item in historical_data['2026_monthly']:
    period = item['period']
    row = item['row']
    
    # Add weekly values
    for week_key, week_value in item['week_values'].items():
        # Convert week key to column format (e.g., w1 -> S01)
        week_num = week_key.replace('w', '')
        col = f"S{week_num.zfill(2)}"
        
        dashboard_entries.append({
            'period': period,
            'row': row,
            'col': col,
            'value': week_value,
            'author': 'System',
            'authorUid': 'system',
            'timestamp': '2026-01-01T00:00:00Z'
        })

print(f"Converted {len(dashboard_entries)} entries to dashboard format")

# Save to JSON for inspection
with open('dashboard_entries.json', 'w', encoding='utf-8') as f:
    json.dump(dashboard_entries, f, indent=2, default=str)

print("Dashboard entries saved to dashboard_entries.json")

# Now inject into dashboard.html
with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Create JavaScript code to inject the historical data
js_entries = json.dumps(dashboard_entries, ensure_ascii=False)

injection_code = f'''// Inject comprehensive historical data from Excel
                function injectHistoricalData() {{
                    const historicalEntries = {js_entries};
                    
                    historicalEntries.forEach(entry => {{
                        const key = cellKey(entry.period, entry.row, entry.col);
                        entriesMap.set(key, entry);
                    }});
                    
                    console.log("Historical data injected:", historicalEntries.length, "entries");
                }}
                
                // Call historical data injection on load
                injectHistoricalData();'''

# Replace the existing sample data injection
old_injection = r'// Inject sample data for demonstration.*?injectSampleData\(\);'

content = re.sub(old_injection, injection_code, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Injected comprehensive historical data into dashboard.html")
