import pandas as pd
from pathlib import Path

# Task 01 - Clean Transaction Records
BASE = Path(__file__).resolve().parent
INPUT = BASE / "input"
OUTPUT = BASE / "output"
OUTPUT.mkdir(exist_ok=True)

df = pd.read_csv(INPUT / "retail-sales-raw.csv")
print("Original shape:", df.shape)
print("Missing values:\n", df.isna().sum())
print("Exact duplicates:", df.duplicated().sum())
print("Repeated order IDs:", df["order_id"].duplicated(keep=False).sum())

# Remove exact full-row duplicates only.
duplicates = df[df.duplicated(keep="first")].copy()
data = df.drop_duplicates(keep="first").copy()

# Strict date parsing and missing-price quarantine.
dates = pd.to_datetime(
    data["date"].astype("string").str.strip(),
    format="%Y-%m-%d",
    errors="coerce"
)
bad_date = dates.isna()
missing_price = data["unit_price"].isna()
bad = bad_date | missing_price

quarantine = data.loc[bad].copy()
quarantine["quarantine_reason"] = ""
quarantine.loc[bad_date.loc[quarantine.index], "quarantine_reason"] = "Invalid date"
quarantine.loc[missing_price.loc[quarantine.index], "quarantine_reason"] = (
    quarantine.loc[missing_price.loc[quarantine.index], "quarantine_reason"]
    .apply(lambda x: x + "; " if x else "") + "Missing unit_price"
)

clean = data.loc[~bad].copy()
clean["date"] = dates.loc[~bad].dt.strftime("%Y-%m-%d")
clean["category"] = clean["category"].astype("string").str.strip().str.title()

# Validate documented constraints.
if (clean["quantity"] <= 0).any():
    raise ValueError("Quantity must be greater than zero.")
if not clean["returned"].isin([0, 1]).all():
    raise ValueError("Returned must be 0 or 1.")

clean["sales_amount"] = clean["quantity"] * clean["unit_price"]
clean.loc[clean["returned"] == 1, "sales_amount"] = 0

clean.to_csv(OUTPUT / "clean-sales.csv", index=False)
quarantine.to_csv(OUTPUT / "quarantine.csv", index=False)
duplicates.to_csv(OUTPUT / "duplicates-removed.csv", index=False)

print("Accepted:", len(clean))
print("Quarantined:", len(quarantine))
print("Duplicates removed:", len(duplicates))
print("Task 01 processing completed.")
