import json
import re

# Read the extracted historical data
with open('historical_data_extracted.json', 'r', encoding='utf-8') as f:
    historical_data = json.load(f)

# Read dashboard entries if available
try:
    with open('dashboard_entries.json', 'r', encoding='utf-8') as f:
        dashboard_entries = json.load(f)
except:
    dashboard_entries = []

# Convert to dashboard format if not already done
if not dashboard_entries:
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

print(f"Total dashboard entries: {len(dashboard_entries)}")

# Read dashboard.html
with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Create JavaScript code for the historical data
js_entries = json.dumps(dashboard_entries[:500], ensure_ascii=False)  # Limit to first 500 for file size

new_function = f'''function injectSampleData() {{
                    const historicalEntries = {js_entries};
                    
                    historicalEntries.forEach(entry => {{
                        const key = cellKey(entry.period, entry.row, entry.col);
                        entriesMap.set(key, entry);
                    }});
                    
                    console.log("Historical data injected:", historicalEntries.length, "entries");
                }}'''

# Find and replace the entire injectSampleData function
old_function_pattern = r'function injectSampleData\(\) \{.*?console\.log\("Historical data injected:", historicalEntries\.length, "entries"\);\s*\}'

content = re.sub(old_function_pattern, new_function, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Replaced injectSampleData with historical data (first 500 entries)")
