import json

# Read the correct historical data
with open('correct_historical_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total entries: {len(data)}")
print("\nFirst 10 entries:")
for entry in data[:10]:
    print(f"  Period: {entry['period']}, Row: {entry['row']}, Col: {entry['col']}, Value: {entry['value']}")

# Check what period IDs are used
periods = set(entry['period'] for entry in data)
print(f"\nPeriod IDs used: {sorted(periods)}")

# Check what columns are used for 2025-weekly
weekly_cols = set(entry['col'] for entry in data if entry['period'] == '2025-weekly')
print(f"\nColumns for 2025-weekly: {sorted(weekly_cols)[:20]}...")

# Check what columns are used for 2026-06
monthly_cols = set(entry['col'] for entry in data if entry['period'] == '2026-06')
print(f"\nColumns for 2026-06: {sorted(monthly_cols)[:20]}...")
