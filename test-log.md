# Test Log

| Test # | Input | Expected | Actual (Pass/Fail) | Notes |
|---|---|---|---|---|
| 1 | Tick "Use sample data" | Preview, charts and tables load; 611 raw rows | Pass | All loaded |
| 2 | Upload data/trips.csv | Same figures as test 1 | Pass | Upload gives same figures |
| 3 | Sample data, data quality section | 4 rows excluded for distance = 0, 5 for high fare/km; threshold shown | Pass | 4 and 5 rows excluded |
| 4 | Cancelled trip with fare 80 | Counted in requests and cancellations; not in fare or rating figures | Pass | Cancelled fare ignored |
| 5 | Trip starting 2026-11-02 23:55 | Counted on 2 Nov at hour 23 | Pass | Counted at hour 23 |
| 6 | Empty file | st.error, app stops | Pass | Error shown |
| 7 | CSV without the fare column | Error names "fare" | Pass | Missing fare shown |
| 8 | Rows with bad date, negative fare, "Maybe", duplicate ID | Each excluded and counted once by reason | Pass | 4 invalid rows counted |
| 9 | File where every distance is 0 | Warning that all rows were excluded | Pass | Warning shown |
| 10 | File where one zone has only cancelled trips | Fare/km and low-rating share show N/A | Pass | Adyar shows N/A |
| 11 | Remove GROQ_API_KEY | Clear error, app stops | Pass | Error shown |
| 12 | Ask "Which driver earns the most?" | "Not available in the computed data." | Pass | Correct reply shown |
| 13 | Generate brief and allocation, then download | Markdown has brief, suggestions and exclusion counts | Pass | All three in file |
| 14 | Change the data after generating AI results | Old AI results are cleared | Pass | Old brief removed |
