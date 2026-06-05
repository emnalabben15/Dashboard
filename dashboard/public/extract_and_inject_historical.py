import pandas as pd
import json
import re

# Read the Excel file
excel_file = r"c:\Users\emnal\OneDrive\Desktop\PFE\Point perfo qualité_2025 (16).xlsm"

try:
    # Read all sheets
    df = pd.read_excel(excel_file, sheet_name=None, engine='openpyxl')
    
    # Extract 2025 weekly data
    weekly_data_2025 = []
    
    for week_num in range(1, 53):
        sheet_name = f"S{week_num:02d}"
        if sheet_name not in df:
            continue
        
        sheet_df = df[sheet_name]
        
        # Find KPI rows (rows that contain actual KPI names)
        # Based on the structure, KPIs start around row 5
        for idx, row in sheet_df.iterrows():
            if idx < 5:  # Skip header rows
                continue
            
            # Look for KPI names in the columns
            kpi_name = None
            obj_value = None
            real_value = None
            
            # Check different columns for KPI name
            for col_idx in range(min(6, len(row))):
                val = row.iloc[col_idx]
                if pd.notna(val) and isinstance(val, str) and len(str(val).strip()) > 2:
                    # Check if this looks like a KPI name (not a header)
                    val_str = str(val).strip()
                    if not val_str.startswith('Unnamed') and not val_str in ['S', 'Q', 'Pilote', 'LS']:
                        kpi_name = val_str
                        break
            
            if not kpi_name:
                continue
            
            # Extract objective and actual values
            # Obj / Jour is typically in a specific column
            # Réalisé is in another column
            if len(row) > 6:
                obj_value = row.iloc[6] if pd.notna(row.iloc[6]) else None
                real_value = row.iloc[7] if pd.notna(row.iloc[7]) else None
            
            if kpi_name and (obj_value is not None or real_value is not None):
                weekly_data_2025.append({
                    'period': f"2025-W{week_num:02d}",
                    'week': week_num,
                    'kpi': kpi_name,
                    'row': idx,
                    'objective': str(obj_value) if obj_value is not None else None,
                    'actual': str(real_value) if real_value is not None else None
                })
    
    print(f"Extracted {len(weekly_data_2025)} data points from 2025 weekly sheets")
    
    # Extract 2026 monthly data
    monthly_data_2026 = []
    months_2026 = {
        'Janvier 2026': '2026-01',
        'Fevrier 2026': '2026-02',
        'MARS 2026': '2026-03',
        'AVRIL 2026': '2026-04',
        'Mai 2026': '2026-05',
        'JUIN 2026': '2026-06'
    }
    
    for sheet_name, period_id in months_2026.items():
        if sheet_name not in df:
            continue
        
        sheet_df = df[sheet_name]
        
        # Find KPI rows (typically start around row 6-7)
        for idx, row in sheet_df.iterrows():
            if idx < 6:  # Skip header rows
                continue
            
            # Look for KPI names
            kpi_name = None
            for col_idx in range(min(4, len(row))):
                val = row.iloc[col_idx]
                if pd.notna(val) and isinstance(val, str) and len(str(val).strip()) > 2:
                    val_str = str(val).strip()
                    if not val_str.startswith('Unnamed') and not val_str in ['S', 'Q', 'Pilote', 'LS']:
                        kpi_name = val_str
                        break
            
            if not kpi_name:
                continue
            
            # Extract weekly values (columns 5-35 typically contain week data)
            week_values = {}
            for col_idx in range(5, min(35, len(row))):
                val = row.iloc[col_idx]
                if pd.notna(val) and val != 0:
                    week_values[f"w{col_idx-4}"] = str(val)
            
            if kpi_name and week_values:
                monthly_data_2026.append({
                    'period': period_id,
                    'kpi': kpi_name,
                    'row': idx,
                    'week_values': week_values
                })
    
    print(f"Extracted {len(monthly_data_2026)} data points from 2026 monthly sheets")
    
    # Save extracted data
    historical_data = {
        '2025_weekly': weekly_data_2025,
        '2026_monthly': monthly_data_2026
    }
    
    with open('historical_data_extracted.json', 'w', encoding='utf-8') as f:
        json.dump(historical_data, f, indent=2, default=str)
    
    print(f"\nHistorical data saved to historical_data_extracted.json")
    
    # Show sample data
    if weekly_data_2025:
        print(f"\nSample 2025 weekly data:")
        for item in weekly_data_2025[:3]:
            print(f"  {item['period']}: {item['kpi']} - Obj: {item['objective']}, Actual: {item['actual']}")
    
    if monthly_data_2026:
        print(f"\nSample 2026 monthly data:")
        for item in monthly_data_2026[:3]:
            print(f"  {item['period']}: {item['kpi']} - Weeks: {list(item['week_values'].keys())}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
