# Evolution of Boulder Apartment Architecture (2010–2025)

**Author:** Muhammed S. Jatta  
**Course:** INFO 4617/5617: Web Data Science  
**Institution:** University of Colorado Boulder  

## Summary
How have the physical scale, permitting volume, and valuation characteristics of newly permitted multi-family apartment and residential developments in Boulder, Colorado evolved between 2010 and 2025? This project analyzes municipal construction permit records (`n = 15,391`) to empirically evaluate how local development cycles, construction costs, and permitting categories have shaped multi-family residential growth over a 15-year window—providing actionable context for Boulder housing planners, urban researchers, and local renters/developers.

## Data
* **Primary Source:** City of Boulder Open Data Portal — Construction Permits Dataset (`Construction_Permits.csv`).
* **Initial API Exploration & Pivot:** Early data collection queried the City of Boulder GIS `AddressPoints` REST endpoint (`https://gis.bouldercolorado.gov/`), which returned a capped sample lacking permit issue dates, square footage, and structural valuation. To support longitudinal analysis across 2010–2025, the pipeline pivoted to the full municipal `Construction_Permits.csv` export.
* **Record Count & Scope:** `15,391` cleaned municipal permit records spanning calendar years **2010–2025**, bucketed into three 5-year development eras (`2010–2014`, `2015–2019`, and `2020–2025`).
* **What was left out of the repository and why:**
  * Large raw spatial/JSON test responses (`raw_permits.json`) from initial REST API testing were excluded from version control to keep repository size lightweight and focused on reproducible tabular outputs.
  * The cleaned analytical dataset (`data/cleaned_permits.csv`) retains core temporal, categorical, and valuation variables (`YEAR`, `ERA`, `PermitType`, and standardized numeric valuation) while excluding redundant raw formatting strings.
* **Ethics & Validity Note:** All records are public municipal administrative filings containing zero personally identifiable resident or tenant data. Permit records capture approved applications and declared valuations rather than final physical occupancy or rent affordability.

## Methods
* **Approach:** Reproducible CSV ingestion and cleaning via Python (`pandas`, `numpy`), temporal parsing and 5-year era aggregation (`clean.py`), and multi-layered visual analysis (`matplotlib`) in `analysis.ipynb`.
* **Standardization:** Converted raw permit issue dates into `YEAR`, filtered strictly to `2010–2025`, and stripped currency symbols/commas (`$` and `,`) to coerce declared project valuations into numeric fields without dropping records missing optional attributes.

## Findings
Across all **15,391 cleaned permit records (2010–2025)**, Boulder's residential and multi-family permitting landscape reveals an **inverse shift between permitting volume and per-project valuation**:

1. **The 2015–2019 Building Surge vs. Post-2020 Contraction (`data/viz1_annual_permits_scale.png`):**
   * Permitting activity accelerated sharply after 2014, exceeding **8,200 permits** during the `2015–2019` era and peaking above **1,750 records annually** in 2017–2018.
   * Between `2020` and `2025`, annual permit volume declined substantially, falling to roughly 220–320 records per year in 2023–2025.
2. **Rising Project Valuation Despite Lower Volume (`data/viz1_annual_permits_scale.png`):**
   * Even as overall permit counts dropped after 2020, **median project valuation climbed sharply**, rising from a $5,000–$10,000 baseline prior to 2020 to a peak near **$22,000 in 2023**—pointing to rising construction costs and higher per-filing valuations.
3. **Why Permit Categorization Matters (`data/viz2_era_and_categories.png`):**
   * Disaggregating records by `PermitType` demonstrates that dedicated **`Building Permit - Multifamily`** filings (~600+ permits) sit alongside thousands of residential trade and single-family permits (Electrical, Mechanical, Plumbing, Single Family Detached Dwelling, and Roofing Replacement). Separating standalone multi-family building permits from general trade work is essential when evaluating true multi-unit capacity growth in Boulder.

## Surprises & Limitations
* **API & Sample Constraints:** Querying a guessed ArcGIS REST layer returned a `404` error and the initial GIS `AddressPoints` endpoint capped at 10 rows without timestamps, requiring a direct pivot to the official Open Data CSV export.
* **Aggregate Category Mix:** Broad residential keyword filtering preserves trade permits alongside standalone multi-family building permits, explaining why total filtered records (`15,391`) exceed dedicated `Building Permit - Multifamily` counts (~600+).
* **What the Data Cannot Tell Us:** Municipal construction permit exports do not directly capture final building height/stories, completed bedroom/unit counts, architectural style, or post-construction rent affordability.

## How to Reproduce
1. Clone this repository:
   ```bash
   git clone [https://github.com/gxxmbiino/boulder-apartment-architecture.git](https://github.com/gxxmbiino/boulder-apartment-architecture.git)
