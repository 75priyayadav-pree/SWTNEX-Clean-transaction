# Retail Transaction Data Analysis

## 1. Project Overview

This project focuses on inspecting, cleaning, validating, and preparing retail transaction data using Python and Pandas.

The main objective is to improve data quality by identifying duplicate records, handling invalid dates, identifying missing prices, standardizing product categories, and calculating sales amounts.

The project also includes data quality reporting and validation tests to verify the results of the cleaning process.

## 2. Project Objectives

- Inspect the original retail transaction dataset.
- Identify duplicate and inconsistent records.
- Handle invalid transaction dates.
- Identify and quarantine records with missing unit prices.
- Standardize product category formatting.
- Calculate sales amounts for accepted transactions.
- Validate the cleaned dataset.
- Generate data quality and validation reports.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| VS Code | Development environment |
| CSV | Data storage and export |
| PowerShell | Running Python scripts |

## 4. Project Dataset

The original dataset contained:

- Original records: 525
- Initially inspected columns: 8

The cleaned dataset contains 10 columns, including source row tracking and the calculated sales amount.

### Dataset Columns

1. source_row_number
2. order_id
3. date
4. region
5. category
6. quantity
7. unit_price
8. unit_cost
9. returned
10. sales_amount

## 5. Project Workflow

### Step 1: Project Setup

- Created the project directory.
- Set up a Python virtual environment.
- Installed the required Python libraries.

### Step 2: Initial Data Inspection

Implemented using `scripts/data_inspection.py`.

- Loaded the original dataset using Pandas.
- Inspected the number of records and columns.
- Examined column names and data types.
- Checked missing values and duplicate records.

### Step 3: Data Cleaning and Transformation

Implemented using `scripts/data_cleaning.py`.

Cleaning operations included:

- Identifying and removing exact duplicate records.
- Validating transaction dates.
- Identifying missing unit prices.
- Standardizing product category formatting.
- Separating invalid records into a quarantine dataset.
- Calculating sales amounts.
- Generating a data quality log.

### Step 4: Data Validation

Implemented using `scripts/data_validation.py`.

Five validation tests were performed:

1. Duplicate record validation.
2. Missing unit price validation.
3. Invalid date validation.
4. Record reconciliation.
5. Sales calculation validation.

All five implemented validation tests passed successfully.

## 6. Data Cleaning Results

| Description | Records |
|---|---:|
| Original records | 525 |
| Duplicate records removed | 25 |
| Records after deduplication | 500 |
| Quarantined records | 17 |
| Accepted records | 483 |

## 7. Validation Results

| Validation Test | Result |
|---|---|
| Duplicate record check | PASS |
| Missing unit price check | PASS |
| Invalid date check | PASS |
| Record reconciliation | PASS |
| Sales calculation check | PASS |

- Total tests: 5
- Passed: 5
- Failed: 0

## 8. Project Folder Structure

Data_Analyst_Internship_Task_01/
|
|-- input/
|   |-- retail-sales-raw.csv
|   |-- data-dictionary.xlsx
|   |-- validation-template.csv
|
|-- scripts/
|   |-- data_inspection.py
|   |-- data_cleaning.py
|   |-- data_validation.py
|
|-- output/
|   |-- retail-sales-cleaned.csv
|   |-- retail-sales-quarantined.csv
|   |-- quality-log.csv
|   |-- validation-report.csv
|
|-- documentation/
|-- evidence/
|-- .venv/
|-- README.md
|-- requirements.txt

## 9. How to Run the Project

### Step 1: Navigate to the project directory

```powershell
cd D:\Nisha\Data_Analyst_Internship_Task_01
```

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3: Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install the required libraries

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Run the data inspection script

```powershell
python .\scripts\data_inspection.py
```

### Step 6: Run the data cleaning script

```powershell
python .\scripts\data_cleaning.py
```

### Step 7: Run the data validation script

```powershell
python .\scripts\data_validation.py
```

## 10. Generated Output Files

| File | Description |
|---|---|
| retail-sales-cleaned.csv | Contains 483 accepted records |
| retail-sales-quarantined.csv | Contains 17 quarantined records |
| quality-log.csv | Records data cleaning checks and results |
| validation-report.csv | Contains the five validation test results |

## 11. Conclusion

This project demonstrates the practical application of Python and Pandas for retail transaction data inspection, cleaning, and validation.

The original dataset contained 525 records. After removing 25 duplicate records and quarantining 17 records with data quality issues, 483 accepted records remained.

All five implemented validation tests passed successfully.

The project establishes a foundation for further retail data analysis and business insights.
