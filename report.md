**Evolution of Boulder Apartment Architecture and Residential Permitting (2010–2025)**  
**Author: Muhammed S. Jatta**

Course: INFO 4617/5617: Web Data Science

Institution: University of Colorado Boulder

Repository: [github.com/gxxmbiinoo/boulder-apartment-architecture](http://github.com/gxxmbiinoo/boulder-apartment-architecture)


**Summary**  
Between 2010 and 2025, building permits for apartments and homes in Boulder, Colorado experienced a significant decline in permits after 2020 and a sharp increase in project cost. Using 15,391 cleaned building permit records from the City of Boulder Open Data Portal (Construction\_Permits.csv), this report examines building activity, project cost, and permit types over three 5-year periods: 2010–2014, 2015–2019, and 2020–2025.

Three key trends emerge from the data:

Cycle of Building Permits: Building permits rose rapidly after 2014 and peaked between 2015 and 2019 with more than 8,200 permits issued overall and over 1,750 permits in 2017 and 2018\. In 2023-2025, permit numbers declined sharply to 220-320 permits per year.

Expensive Construction Despite Declining Permit Numbers: Despite a decline in permit filings after 2020, the median cost of the project more than doubled. Pre-2020, the median cost of project remained stable at $5,000 to $ 10,000; in 2023, however, it reached almost \$22,000. The data indicates a significant increase in construction expenses.

Permit Type Matters: When looking at the breakdown of 15,391 permit records by PermitType, standalone Building Permit \- Multifamily filings (\~600+) coexist with thousands of trade and single-family permits such as electrical, mechanical, plumbing, single-family dwelling, and roof replacement permits. Isolating apartment building permits from trade filings is necessary when estimating apartment housing construction growth.



**1\. Introduction & Background**  
**1.1 Housing and Building in Boulder, Colorado**

Boulder sits in an unusual position when it comes to urban development. On one side, the city is surrounded by mountain peaks and on all other sides, there are the city's Open Space and Mountain Parks. The limited availability of land coupled with strong demand for residential property created by the University of Colorado Boulder, federal research labs, and local technology firms makes the city's zoning regulations, maximum heights and minimum parking requirements, and affordable housing programs a central determinant of construction.

Each time a developer applies for building permits to construct an apartment building or a homeowner upgrades his/her home, developers must apply for permits with the city. These records accumulate over time and allow researchers to trace a factual pattern of building spikes, downturns, and cost of projects throughout the 16-year period.



**1.2 Research Question & Who Cares**

How did the number of permits, types of projects, and project costs change for newly permitted apartment and residential development in Boulder between 2010 and 2025?

There are several groups interested in the results of this project:

City Housing Planners & Leaders: Knowing if the number of multi-family building permits keeps pace with the general building activity is necessary to determine the efficiency of current zoning and affordable housing policies.

Data Scientists & Urban Researchers: Investigating city permit data reveals why you cannot analyze building data simply by counting total number of permits without taking account of type of permits.

Local Renters, Residents & Builders: Understanding that the number of permits fell while the cost doubled after 2020 helps to explain the difficulty of new apartments construction.



**2\. Data Collection & Cleaning Process**  
**2.1 Why I Switched the Data Source**  
Initially (collect.py), I tried to collect permit records from the City of Boulder GIS AddressPoints web service (\[https\://gis.bouldercolorado.gov/\](https\://gis.bouldercolorado.gov/)). Unfortunately, this source faced two major limitations:

Incomplete data: The endpoint provided incomplete sample with only 10 rows while the attempted BuildingPermits/MapServer/0 URL returned a 404 Not Found error.

Lack of dates and project sizes: Address point records included only street addresses, coordinates, and unit numbers (FULLADDR, STREETNAME, UNITID); thus, the records could not provide a timeline and size of projects constructed in Boulder between 2010 and 2025\.

To solve the issue, I had to use the official City of Boulder Open Data Construction Permits file (Construction\_Permits.csv). The raw file includes 338,104 total permit records across 38 columns with all construction activities performed in the city.



**2.2 Core Variables (columns) Used in the Analysis**  
Among 38 raw columns available in Construction\_Permits.csv, including permit IDs (PermitID, PermitNum), dates (AppliedDate, IssuedDate, CompletedDate), addresses (OriginalAddress, OriginalZip), permit types (PermitType, PermitWorkType), housing unit counts (NewHousingUnits, AffordableHousingUnits), and cost estimates (EstProjectCost), cleaning script selected and prepared six core variables for further investigation:

IssuedDate (Raw, Date/Text): Provides the exact date when the permit was approved and issued.

YEAR (Created in clean.py, Number): Calendar year extracted from IssuedDate and filtered to 2010-2025.

ERA (Created in clean.py, Category): Grouping permits into one of the three eras: 2010-2014, 2015-2019, and 2020-2025.

PermitType (Raw, Category): Indicates whether permit is a multi-family building permit, single-family permit, or trade permit.

Description (Raw, Text): Brief description of the project used to filter residential and apartment constructions.

EstProjectCost (Raw/Cleaned, Dollar Amount): Cost of project extracted from the record and stripped of dollar signs (\$) and commas.



**2.3 Cleaning Steps (clean.py)**  
In order to create a 15,391-row cleaned dataset (data/cleaned\_permits.csv) from the raw 338,104-row dataset (data/Construction\_Permits.csv), the following four major steps were taken by clean.py script:

Filtering of residential and apartment constructions: The raw city file contains permits related to commercial establishments, streets, and signage. Thus, the script filtered PermitType and Description fields to keep only permits related to residential and apartment buildings.

Filtering by Year (2010-2025): The script parsed the IssuedDate field to extract standard calendar year and filtered out all records issued before 2010, after 2025, or without valid dates. After that, I received a total of n=15,391 cleaned permit records.

Grouping Into Five-Year Eras: In order to simplify the interpretation of major trends in the dataset, each permit was grouped into one of the three eras: 2010-2014 (recovery from the 2008 recession), 2015-2019 (building boom before the pandemic), and 2020-2025 (pandemic and post-pandemic period).

Cleaning Dollar Amounts Without Loss of Rows: EstProjectCost included dollar signs (\$), commas, and some empty values. The script removed symbols and converted valid values to numbers without losing any rows with empty estimation of the cost; hence, I had a full set of 15,391 permits.



**2.4 Repository Setup, Ethics & Data Limitations**  
In order to keep the repository clear and efficient, I decided to exclude oversized raw file (data/Construction\_Permits.csv, 338,104 rows) and temporary Jupyter notebook checkpoint folders (.ipynb\_checkpoints/) using .gitignore file. All Python scripts (clean.py, analysis.ipynb), the cleaned dataset (data/cleaned\_permits.csv), and both final charts (data/viz1\_annual\_permits\_scale.png and data/viz2\_era\_and\_categories.png) are kept in the repository to allow anyone reproduce the process.

Ethically, all records are public filings with no personal information about tenants or residents. It is also important to note that issuing a building permit indicates the approved plans and the estimate of the project cost at the moment of issuance, not the completion, appearance of the building, or the rent price.



**3\. Data Interpretation (findings & visualization)**  
Analyzing all 15,391 cleaned permit records from 2010 to 2025, one can trace the evolution of building permits and cost of projects in Boulder.

**3.1 Annual Permit Counts vs. Median Project Cost (viz1\_annual\_permits\_scale.png)**  
The first chart compares the number of permits issued in the year (bars) with median cost of project (line) from 2010 to 2025, revealing three distinct periods:

2010-2014 (Steady Recovery): Annual number of permits was modest during the first half of the decade as construction was recovering from the recession. Median project cost was also stable at $5,000-$10,000, suggesting mostly smaller repairs and maintenance of existing homes.

2015-2019 (Building Boom): From 2015 to 2019, permit number started to rise dramatically and kept rising for the next five years, reaching 1,750 permits per year in 2017 and 2018\. During this period of active construction, the median cost of project stayed in the same $5,000-$10,000 range, suggesting that the increase in the permit number was driven primarily by a high number of regular residential and multi-family permit applications.

2020-2025 (Decline in Permits & Increase in Cost): From 2020, annual permit numbers declined sharply. By 2023-2025, the number of permits issued annually was less than 350 permits (220-320 per year); that is a decline of more than 80% since the 2017-2018 peak. Simultaneously, the median cost of projects doubled to reach nearly \$22,000 in 2023\.

The combination of decline in permit numbers and simultaneous increase in cost is an indicator of real-life issues: post-2020 inflation, increase in the prices of materials, labor, and interest rates, as well as shift from frequent upgrades and maintenance to larger-scale projects.



**3.2 Five-Year Eras and Permit Categories (viz2\_era\_and\_categories.png)**  
The second chart provides a breakdown of records by 5-year era (2010-2014, 2015-2019, 2020-2025) and lists most common permit types:

Dominance of 2015-2019 Era: Grouping permits in the 5-year periods clearly shows that the 2015-2019 period included more than 8,200 permits or more than 50% of all 15,391 records in the 16-year period.

Multi-Family Building Permits vs. Trade Permits: Breaking down records into permit types highlights a very important fact. There are \~600+ records of standalone Building Permit \- Multifamily filings while the largest categories in the dataset include trade and single-family permits \- Electrical, Mechanical, Plumbing, Single Family Detached Dwelling, and Roofing Replacement.

In practice, constructing an apartment building means applying for a standalone Building Permit \- Multifamily as well as electrical, mechanical, and plumbing permits, while individual houses produce thousands of standalone permits in the course of 15 years. When someone considers all 15,391 records as brand-new apartment buildings, they overestimate the amount of multi-family housing construction significantly. Therefore, separating permit categories is critical to understand how much new apartments were really constructed.



**4\. General Finding: Summary of the Analysis**  
Combining all the visualizations and figures above, one may conclude about building and apartment constructions in Boulder from 2010 to 2025\.

Boulder experienced the transition from a high-volume building boom in 2015-2019 to lower activity and a more expensive permitting process after 2020, while the number of residential permits remains greatly influenced by trade permits and renovations.

Thus, there are two main conclusions for city planners and researchers:

Total Number of Permits Does Not Provide Complete Picture: A high number of total permits does not mean hundreds of new apartment buildings are being constructed because of the presence of thousands of electrical, plumbing, and roofing permits in the total pool of permits.

Permit Categories Need to Be Separated: In order to estimate the growth of apartment supply in Boulder, it is critical to track separately Building Permit \- Multifamily permits and associated unit count (NewHousingUnits, AffordableHousingUnits).



**5\. Surprises, Data Limitations & Next Steps**  
How Sharply Permits Dropped After 2020: While a temporary slowdown of permits in 2020 was expected due to the pandemic, the number of permits has remained low all the way through 2023-2025 while median project cost increased to nearly \$22,000 in 2023\.

How Many Trade Permits Were in Residential Permits: Filtering the municipal permits by residential construction included thousands of electrical, mechanical, plumbing, and roof permits in addition to apartment-building permits, showing the frequency of maintenance and electrification in existing Boulder homes.



**5.2 Data Limitations**  
No Building Height & Design Information: While Construction\_Permits.csv includes information on cost, descriptions, and permit type of projects, it does not provide any information on height and architectural design of the buildings.

Estimated Cost vs. Final Price: EstProjectCost is an estimate of the cost of project made at the time of issuing a permit, not the final bill and not the price of rent.

Uneven Unit Count & Square Footage Fields: Although the raw file with 38 columns includes AddedSqFt, RemodeledSqFt, NewHousingUnits, and AffordableHousingUnits fields, they are mostly empty in trade permits, making EstProjectCost and PermitType the best tools for comparison.



**5.3 Next Steps**  
There are several options to improve the project:

Focus on 600+ Multi-Family Permits: Filter out Building Permit \- Multifamily and match their parcel IDs (BOCOPIN / COBPIN) with Boulder County property records to estimate building heights, square footage, and apartment units added.

Mapping of Apartment Location: Use the OriginalAddress locations to plot them on the map and reveal corridors in Boulder (e.g., 28th Street, 30th Street, Canyon Boulevard, Boulder Junction) where the largest number of multifamily buildings was built during each of the five-year eras.

Study Electrical & Solar Upgrade: Use EstSolarCost, PhotovoltaicKilowatt, and ElecVehicleChargeStation columns to study green energy policies of the city and their influence on electrical and solar permitting from 2015 to 2025\.

