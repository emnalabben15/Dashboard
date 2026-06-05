import pandas as pd
import json
import re

# Read the Excel file
excel_file = r"c:\Users\emnal\OneDrive\Desktop\PFE\Point perfo qualité_2025 (16).xlsm"

try:
    # Read the Excel file
    df = pd.read_excel(excel_file, sheet_name='JUIN 2026', engine='openpyxl')
    
    print(f"June 2026 sheet shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Find the KPI rows (rows that contain actual KPI names)
    # Based on the structure, KPIs seem to be in rows after the header
    # Let's look for rows that have non-null values in the first few columns
    
    # Extract the actual data structure
    # The columns seem to be: unnamed headers, then week columns with dates
    # Let's find the row indices that contain KPI names
    
    kpi_data = []
    
    # Skip header rows and find actual KPI data
    for idx, row in df.iterrows():
        # Look for rows that have KPI indicators
        # KPI names are typically in the first column or second column
        first_col = row.iloc[0] if len(row) > 0 else None
        second_col = row.iloc[1] if len(row) > 1 else None
        
        # Skip empty rows and header rows
        if pd.isna(first_col) and pd.isna(second_col):
            continue
            
        # Check if this looks like a KPI row (has a name and some numeric values)
        if not pd.isna(first_col) and isinstance(first_col, str):
            kpi_name = str(first_col).strip()
            if kpi_name and not kpi_name.startswith('Unnamed') and len(kpi_name) > 2:
                # Extract values for each week column
                week_values = {}
                for col_idx in range(5, min(15, len(row))):  # Week columns are typically in this range
                    col_name = df.columns[col_idx]
                    val = row.iloc[col_idx]
                    if not pd.isna(val):
                        week_values[str(col_idx)] = str(val)
                
                if week_values:
                    kpi_data.append({
                        'kpi': kpi_name,
                        'row': idx,
                        'values': week_values
                    })
    
    print(f"\nFound {len(kpi_data)} KPI rows with data")
    for kpi in kpi_data[:5]:  # Show first 5
        print(f"  {kpi['kpi']}: {kpi['values']}")
    
    # Save to JSON for inspection
    with open('kpi_data_extracted.json', 'w', encoding='utf-8') as f:
        json.dump(kpi_data, f, indent=2, default=str)
    
    print(f"\nKPI data saved to kpi_data_extracted.json")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
