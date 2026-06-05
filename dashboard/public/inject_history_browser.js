// Browser-based script to inject sample history data into Firestore
// Run this in the browser console after logging into the dashboard

async function injectSampleHistoryData() {
    if (!window.fbDb) {
        console.error("Firebase not initialized. Please log in first.");
        return;
    }

    const { doc, setDoc, batch } = await import("https://www.gstatic.com/firebasejs/10.13.2/firebase-firestore.js");
    
    // Sample data generator
    function generateSampleData() {
        const entries = [];
        
        // Historical periods (2025 weeks S01-S52) - limited to first 10 weeks for testing
        for (let week = 1; week <= 10; week++) {
            const periodId = "2025-weekly";
            const colId = `S${String(week).padStart(2, '0')}`;
            
            // Add data for a few KPI rows
            for (const row of [7, 8, 11, 12, 13, 14]) {
                const value = Math.floor(Math.random() * 30);
                const timestamp = new Date(2025, 0, 1 + (week - 1) * 7);
                
                entries.push({
                    period: periodId,
                    row: row,
                    col: colId,
                    value: String(value),
                    author: "System",
                    authorUid: "system",
                    timestamp: timestamp,
                    note: ""
                });
            }
        }
        
        // Historical months for 2026 (Jan-May) - limited to January for testing
        const periodId = "2026-01";
        for (let day = 1; day <= 31; day++) {
            const colId = `2026-01-${String(day).padStart(2, '0')}`;
            
            for (const row of [7, 8, 11, 12, 13, 14]) {
                const value = Math.floor(Math.random() * 30);
                const timestamp = new Date(2026, 0, day);
                
                entries.push({
                    period: periodId,
                    row: row,
                    col: colId,
                    value: String(value),
                    author: "System",
                    authorUid: "system",
                    timestamp: timestamp,
                    note: ""
                });
            }
        }
        
        return entries;
    }

    const sampleData = generateSampleData();
    console.log(`Generated ${sampleData.length} sample entries. Starting injection...`);

    // Batch write (Firestore allows max 500 operations per batch)
    const batchSize = 500;
    let successCount = 0;
    let errorCount = 0;

    for (let i = 0; i < sampleData.length; i += batchSize) {
        const batch = sampleData.slice(i, i + batchSize);
        const writeBatch = batch();
        
        for (const entry of batch) {
            const docId = `${entry.period}__${entry.row}__${entry.col}`;
            writeBatch.set(doc(window.fbDb, "kpiEntries", docId), entry);
        }
        
        try {
            await writeBatch.commit();
            successCount += batch.length;
            console.log(`Batch ${Math.floor(i / batchSize) + 1} completed: ${successCount}/${sampleData.length} entries injected`);
        } catch (error) {
            console.error(`Batch ${Math.floor(i / batchSize) + 1} failed:`, error);
            errorCount += batch.length;
        }
    }

    console.log(`Injection complete. Success: ${successCount}, Errors: ${errorCount}`);
    return { successCount, errorCount };
}

// Make function available globally
window.injectSampleHistoryData = injectSampleHistoryData;
console.log("injectSampleHistoryData() function is now available. Call it to inject sample history data.");
