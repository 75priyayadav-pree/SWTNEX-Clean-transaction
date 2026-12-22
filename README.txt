SWYNEX TECHNOLOGIES — DATA ANALYST INTERNSHIP
TASK 01: CLEAN TRANSACTION RECORDS

Objective
Clean the supplied fictional retail transaction dataset and document the process.

Input files
- input/retail-sales-raw.csv (original file; unchanged)
- input/data-dictionary.xlsx
- input/validation-template.csv (supplied template, completed in output)

Cleaning steps
1. Inspected the 525-row, 8-column input.
2. Removed exact duplicate rows, keeping the first copy.
3. Inspected duplicate order IDs separately; repeated IDs alone were not treated as exact duplicates.
4. Parsed dates strictly as YYYY-MM-DD. Invalid-date records were quarantined.
5. Quarantined records with missing unit_price.
6. Trimmed category whitespace and standardized capitalization for accepted records.
7. Calculated sales_amount = quantity * unit_price for accepted, non-returned records.
8. Set sales_amount to 0 for returned records.
9. Saved clean data, quarantined data, removed duplicates, quality log and validation results.

Results
Original records: 525
Exact duplicate rows removed: 25
Records after deduplication: 500
Invalid dates after deduplication: 10
Missing unit_price after deduplication: 8
Quarantined records (union; overlap counted once): 17
Accepted clean records: 483

Reconciliation
25 + 17 + 483 = 525

Assumptions and limitations
- Exact duplicate means all fields in a row match. Distinct transactions were not removed just because amounts match.
- Repeated order_id values were inspected, not automatically deleted, because the guide says to remove exact duplicates only.
- Date format is YYYY-MM-DD, consistent with the data dictionary example.
- quantity must be greater than zero and returned must be 0 or 1 for validation.
- No missing unit_price values were imputed; affected records were quarantined.
- Evidence text files document the three validation cases. Add actual Spyder/Excel screenshots if the portal specifically requires screenshots.

Tools
Python, pandas, Spyder, Excel.
