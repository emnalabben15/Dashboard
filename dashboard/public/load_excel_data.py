import pandas as pd
import json
from datetime import datetime

# Read the Excel file
excel_file = r"c:\Users\emnal\OneDrive\Desktop\PFE\Point perfo qualité_2025 (16).xlsm"

try:
    # Try reading the Excel file
    df = pd.read_excel(excel_file, sheet_name=None, engine='openpyxl')
    
    print(f"Found {len(df)} sheets in the Excel file")
    
    # Focus on the monthly sheets for 2026
    monthly_sheets = ['Janvier 2026', 'Fevrier 2026', 'MARS 2026', 'AVRIL 2026', 'Mai 2026', 'JUIN 2026']
    
    for sheet_name in monthly_sheets:
        if sheet_name in df:
            print(f"\n{sheet_name}: {df[sheet_name].shape}")
            print(f"Columns: {df[sheet_name].columns.tolist()[:10]}")  # Show first 10 columns
            print(f"First few rows:")
            print(df[sheet_name].head())
    
    # Save June 2026 data to JSON
    if 'JUIN 2026' in df:
        june_df = df['JUIN 2026']
        # Convert to records with datetime handling
        records = []
        for _, row in june_df.iterrows():
            record = {}
            for col, val in row.items():
                if isinstance(val, (datetime, pd.Timestamp)):
                    record[str(col)] = val.isoformat()
                elif pd.isna(val):
                    record[str(col)] = None
                else:
                    record[str(col)] = val
            records.append(record)
        
        with open('june_2026_data.json', 'w', encoding='utf-8') as f:
            json.dump(records, f, indent=2, default=str)
        
        print(f"\nJune 2026 data saved to june_2026_data.json ({len(records)} records)")
    
except Exception as e:
    print(f"Error reading Excel file: {e}")
    import traceback
    traceback.print_exc()
