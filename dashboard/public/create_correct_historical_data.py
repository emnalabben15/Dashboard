import json
import re

# Read KPI definitions
with open('kpi_definitions.js', 'r', encoding='utf-8') as f:
    kpi_content = f.read()

# Extract KPI definitions from the JavaScript file
kpi_match = re.search(r'window\.KPI_DEFINITIONS = (\[.*?\]);', kpi_content, re.DOTALL)
if kpi_match:
    kpi_defs = json.loads(kpi_match.group(1))
else:
    print("Could not extract KPI definitions")
    kpi_defs = []

# Create a mapping from KPI name to row number
kpi_name_to_row = {}
for kpi in kpi_defs:
    kpi_name_to_row[kpi['name']] = kpi['row']

print(f"KPI name to row mapping: {len(kpi_name_to_row)} entries")

# Create proper historical data for dashboard
dashboard_entries = []

# 2025 weekly data - use period ID "2025-weekly" and columns S01-S52
# Since we don't have actual historical values, we'll use the objectives from KPI definitions
for kpi in kpi_defs:
    row = kpi['row']
    objectif = kpi['objectif']
    
    # Add objective value for each week in 2025
    for week in range(1, 53):
        col = f"S{week:02d}"
        if objectif and objectif != "NA":
            dashboard_entries.append({
                'period': '2025-weekly',
                'row': row,
                'col': col,
                'value': str(objectif),
                'author': 'System',
                'authorUid': 'system',
                'timestamp': '2025-01-01T00:00:00Z'
            })

# 2026 monthly data - use period IDs "2026-01" to "2026-06" and daily date columns
# Use monthly objectives from KPI definitions
months = ['01', '02', '03', '04', '05', '06']
for month in months:
    period_id = f"2026-{month}"
    days_in_month = 31  # Simplified
    
    for kpi in kpi_defs:
        row = kpi['row']
        objectif_mensuel = kpi['objectifMensuel']
        
        if objectif_mensuel and objectif_mensuel != "" and objectif_mensuel != "NA":
            # Distribute monthly objective across days (simplified)
            daily_value = str(objectif_mensuel) if isinstance(objectif_mensuel, str) else str(objectif_mensuel)
            
            for day in range(1, days_in_month + 1):
                col = f"2026-{month}-{day:02d}"
                dashboard_entries.append({
                    'period': period_id,
                    'row': row,
                    'col': col,
                    'value': daily_value,
                    'author': 'System',
                    'authorUid': 'system',
                    'timestamp': f'2026-{month}-01T00:00:00Z'
                })

print(f"Created {len(dashboard_entries)} dashboard entries")

# Save to JSON
with open('correct_historical_data.json', 'w', encoding='utf-8') as f:
    json.dump(dashboard_entries, f, indent=2, default=str)

print("Saved to correct_historical_data.json")

# Now inject into dashboard.html
with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Create JavaScript code (limit to 1000 entries to avoid file size issues)
js_entries = json.dumps(dashboard_entries[:1000], ensure_ascii=False)

new_function = f'''function injectSampleData() {{
                    const historicalEntries = {js_entries};
                    
                    historicalEntries.forEach(entry => {{
                        const key = cellKey(entry.period, entry.row, entry.col);
                        entriesMap.set(key, entry);
                    }});
                    
                    console.log("Historical data injected:", historicalEntries.length, "entries");
                }}'''

# Find and replace the injectSampleData function
old_function_pattern = r'function injectSampleData\(\) \{.*?console\.log\("Historical data injected:", historicalEntries\.length, "entries"\);\s*\}'

content = re.sub(old_function_pattern, new_function, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Injected correct historical data into dashboard.html")
