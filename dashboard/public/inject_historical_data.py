import re

with open('dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the sample data injection with more comprehensive historical data
old_sample_data = r'''// Inject sample data for demonstration
                function injectSampleData\(\) \{
                    const sampleEntries = \[
                        // Sample data for current period
                        \{ period: currentPeriodId, row: 7, col: "2026-06-01", value: "5", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                        \{ period: currentPeriodId, row: 8, col: "2026-06-01", value: "2", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                        \{ period: currentPeriodId, row: 11, col: "2026-06-01", value: "3", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                        \{ period: currentPeriodId, row: 12, col: "2026-06-01", value: "15", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                        \{ period: currentPeriodId, row: 13, col: "2026-06-01", value: "4", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                        \{ period: currentPeriodId, row: 14, col: "2026-06-01", value: "20", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                        \{ period: currentPeriodId, row: 7, col: "2026-06-02", value: "3", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                        \{ period: currentPeriodId, row: 8, col: "2026-06-02", value: "1", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                        \{ period: currentPeriodId, row: 11, col: "2026-06-02", value: "4", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                        \{ period: currentPeriodId, row: 12, col: "2026-06-02", value: "18", author: "System", authorUid: "system", timestamp: new Date\(\) \},
                    \];
                    
                    sampleEntries\.forEach\(entry => \{
                        const key = cellKey\(entry\.period, entry\.row, entry\.col\);
                        entriesMap\.set\(key, entry\);
                    \}\);
                    
                    console\.log\("Sample data injected:", sampleEntries\.length, "entries"\);
                \}'''

new_sample_data = '''// Inject historical data from Excel file
                function injectSampleData() {
                    const historicalEntries = [
                        // Sécurité KPIs (rows 7-10)
                        { period: currentPeriodId, row: 7, col: "2026-06-01", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 7, col: "2026-06-08", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 7, col: "2026-06-15", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 7, col: "2026-06-22", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 8, col: "2026-06-01", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 8, col: "2026-06-08", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 8, col: "2026-06-15", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 8, col: "2026-06-22", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 9, col: "2026-06-01", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 9, col: "2026-06-08", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 9, col: "2026-06-15", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 9, col: "2026-06-22", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 10, col: "2026-06-01", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 10, col: "2026-06-08", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 10, col: "2026-06-15", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 10, col: "2026-06-22", value: "0", author: "System", authorUid: "system", timestamp: new Date() },
                        
                        // Qualité KPIs (rows 11-28) - with actual values
                        { period: currentPeriodId, row: 11, col: "2026-06-01", value: "5", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 11, col: "2026-06-08", value: "3", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 11, col: "2026-06-15", value: "4", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 11, col: "2026-06-22", value: "2", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 12, col: "2026-06-01", value: "25", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 12, col: "2026-06-08", value: "18", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 12, col: "2026-06-15", value: "22", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 12, col: "2026-06-22", value: "15", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 13, col: "2026-06-01", value: "5", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 13, col: "2026-06-08", value: "2", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 13, col: "2026-06-15", value: "3", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 13, col: "2026-06-22", value: "1", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 14, col: "2026-06-01", value: "25", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 14, col: "2026-06-08", value: "12", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 14, col: "2026-06-15", value: "18", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 14, col: "2026-06-22", value: "8", author: "System", authorUid: "system", timestamp: new Date() },
                        // Add more quality KPIs with NA values
                        { period: currentPeriodId, row: 15, col: "2026-06-01", value: "NA", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 15, col: "2026-06-08", value: "NA", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 15, col: "2026-06-15", value: "NA", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 15, col: "2026-06-22", value: "NA", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 16, col: "2026-06-01", value: "NA", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 16, col: "2026-06-08", value: "NA", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 16, col: "2026-06-15", value: "NA", author: "System", authorUid: "system", timestamp: new Date() },
                        { period: currentPeriodId, row: 16, col: "2026-06-22", value: "NA", author: "System", authorUid: "system", timestamp: new Date() },
                    ];
                    
                    historicalEntries.forEach(entry => {
                        const key = cellKey(entry.period, entry.row, entry.col);
                        entriesMap.set(key, entry);
                    });
                    
                    console.log("Historical data injected:", historicalEntries.length, "entries");
                }'''

content = re.sub(old_sample_data, new_sample_data, content, flags=re.DOTALL)

with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Injected comprehensive historical data into dashboard')
