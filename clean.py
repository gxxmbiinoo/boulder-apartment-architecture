import os
import pandas as pd

CSV_PATH = "data/Construction_Permits.csv"

def clean_permits():
    df = pd.read_csv(CSV_PATH, low_memory=False)
    print("Raw CSV shape:", df.shape)
    print("Raw columns:", df.columns.tolist())

    cols_lower = {c.lower(): c for c in df.columns}
    date_col = next(
        (cols_lower[k] for k in [
            "issueddate", "applieddate", "issue_date", "issued_date",
            "date_issued", "permit_date", "issued", "dateissued"
        ] if k in cols_lower),
        None,
    )
    desc_col = next(
        (cols_lower[k] for k in [
            "description", "workclass", "permittype", "use_type",
            "permit_type", "work_class", "project_desc", "category", "sub_type"
        ] if k in cols_lower),
        None,
    )
    sqft_col = next(
        (cols_lower[k] for k in [
            "totalsqft", "sqft", "squarefeet", "floor_area",
            "area_sqft", "total_sqft", "gross_sqft", "bldg_sqft"
        ] if k in cols_lower),
        None,
    )
    val_col = next(
        (cols_lower[k] for k in [
            "valuation", "estprojectcost", "project_value",
            "cost", "est_cost", "job_value", "const_cost"
        ] if k in cols_lower),
        None,
    )

    if date_col:
        if pd.api.types.is_numeric_dtype(df[date_col]):
            df["ISSUE_DATE"] = pd.to_datetime(df[date_col], unit="ms", errors="coerce")
        else:
            df["ISSUE_DATE"] = pd.to_datetime(df[date_col], errors="coerce")
        df["YEAR"] = df["ISSUE_DATE"].dt.year
        df = df[df["YEAR"].between(2010, 2025)].copy()

    if desc_col:
        keywords = r"apartment|multi-family|multifamily|condo|townhome|dwelling|residential"
        filtered = df[df[desc_col].astype(str).str.contains(keywords, case=False, na=False)].copy()
        if len(filtered) >= 15:
            df = filtered

    for col in [sqft_col, val_col]:
        if col and col in df.columns:
            # Strip $ or commas if formatted as currency/text strings
            df[col] = (
                df[col]
                .astype(str)
                .str.replace(r"[$,]", "", regex=True)
            )
            df[col] = pd.to_numeric(df[col], errors="coerce")

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/cleaned_permits.csv", index=False)
    print(f"Saved {len(df)} cleaned records to data/cleaned_permits.csv")
    print(f"Detected -> Date: {date_col} | Desc: {desc_col} | SqFt: {sqft_col} | Valuation: {val_col}")

if __name__ == "__main__":
    clean_permits()