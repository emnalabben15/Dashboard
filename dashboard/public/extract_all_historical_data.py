import pandas as pd
import json
from datetime import datetime

# Read the Excel file
excel_file = r"c:\Users\emnal\OneDrive\Desktop\PFE\Point perfo qualité_2025 (16).xlsm"

try:
    # Read all sheets
    df = pd.read_excel(excel_file, sheet_name=None, engine='openpyxl')
    
    print(f"Total sheets: {len(df)}")
    print("\nSheet names:")
    for sheet_name in df.keys():
        print(f"  - {sheet_name}")
    
    # Focus on 2025 weekly sheets (S01-S52)
    weekly_sheets_2025 = [f"S{i:02d}" for i in range(1, 53)]
    weekly_sheets_2025 = [s for s in weekly_sheets_2025 if s in df]
    
    print(f"\nFound {len(weekly_sheets_2025)} weekly sheets for 2025")
    
    # Also look at the 2025 dashboard sheet
    if 'Tableau de bord 2025' in df:
        print(f"\nTableau de bord 2025 shape: {df['Tableau de bord 2025'].shape}")
        print(f"Columns: {df['Tableau de bord 2025'].columns.tolist()[:15]}")
    
    # Look at monthly 2026 sheets
    monthly_2026 = ['Janvier 2026', 'Fevrier 2026', 'MARS 2026', 'AVRIL 2026', 'Mai 2026', 'JUIN 2026']
    monthly_2026 = [m for m in monthly_2026 if m in df]
    
    print(f"\nFound {len(monthly_2026)} monthly sheets for 2026")
    
    # Examine one weekly sheet structure
    if weekly_sheets_2025:
        sample_sheet = weekly_sheets_2025[0]
        print(f"\nSample weekly sheet '{sample_sheet}' shape: {df[sample_sheet].shape}")
        print(f"First 10 rows:")
        print(df[sample_sheet].head(10))
        print(f"\nColumns: {df[sample_sheet].columns.tolist()}")
    
    # Examine one monthly sheet structure
    if monthly_2026:
        sample_month = monthly_2026[0]
        print(f"\nSample monthly sheet '{sample_month}' shape: {df[sample_month].shape}")
        print(f"First 10 rows:")
        print(df[sample_month].head(10))
        print(f"\nColumns: {df[sample_month].columns.tolist()}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
