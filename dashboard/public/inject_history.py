"""
Script to inject sample history data into Firestore for testing.
This will add sample KPI entries for historical periods.
"""

import json
import random
from datetime import datetime, timedelta

# Sample history data structure
# This simulates what would be stored in Firestore kpiEntries collection
# Document ID format: periodId__row__col

def generate_sample_data():
    """Generate sample KPI data for historical periods"""
    sample_entries = []
    
    # Historical periods (2025 weeks S01-S52)
    for week in range(1, 53):
        period_id = f"2025-weekly"
        col_id = f"S{str(week).zfill(2)}"
        
        # Add data for a few KPI rows (rows 7-20 from kpi_definitions.js)
        for row in [7, 8, 11, 12, 13, 14]:
            # Generate random values
            value = random.randint(0, 30)
            
            entry = {
                "period": period_id,
                "row": row,
                "col": col_id,
                "value": str(value),
                "author": "System",
                "authorUid": "system",
                "timestamp": datetime(2025, 1, 1) + timedelta(weeks=week-1),
                "note": ""
            }
            sample_entries.append(entry)
    
    # Historical months for 2026 (Jan-May)
    for month in range(1, 6):  # Jan to May
        period_id = f"2026-{str(month).zfill(2)}"
        days_in_month = (datetime(2026, month + 1, 1) - datetime(2026, month, 1)).days if month < 12 else 31
        
        for day in range(1, days_in_month + 1):
            col_id = f"2026-{str(month).zfill(2)}-{str(day).zfill(2)}"
            
            # Add data for a few KPI rows
            for row in [7, 8, 11, 12, 13, 14]:
                value = random.randint(0, 30)
                
                entry = {
                    "period": period_id,
                    "row": row,
                    "col": col_id,
                    "value": str(value),
                    "author": "System",
                    "authorUid": "system",
                    "timestamp": datetime(2026, month, day),
                    "note": ""
                }
                sample_entries.append(entry)
    
    return sample_entries

# Generate and save sample data
if __name__ == "__main__":
    data = generate_sample_data()
    print(f"Generated {len(data)} sample history entries")
    
    # Save to JSON file for reference
    with open("sample_history_data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=str)
    
    print("Sample data saved to sample_history_data.json")
    print("\nTo inject this data into Firestore, you would need to:")
    print("1. Set up Firebase Admin SDK with proper credentials")
    print("2. Use the Firestore client to batch write these documents")
    print("3. Document IDs would be: f'{entry['period']}__{entry['row']}__{entry['col']}'")
