# Housing Affordability canonical demo

**URL:** https://alpharesearch.nyc/canonical-datasets/housing-affordability.html

---

### Dataset Briefing

This public housing affordability demo combines HUD Fair Market Rent benchmarks with Census/ACS income and rent-burden context. It is shaped for ranking current demo-county pressure from FY2024 rent benchmarks and ACS/CHAS burden context.

#### Source Lineage

SOURCE	PROVIDER	GRAIN	ROLE
Fair Market Rents	HUD	County-year / metro-year	Rent benchmark by bedroom size
ACS 5-year estimates	Census	County-year	Income, renter households, and rent-burden context
Geography crosswalk	Census	County / CBSA	Stable FIPS joins and display labels

### Known-Good Questions

QUESTION	KNOWN-GOOD OUTPUT
Where is rental affordability pressure highest in the demo counties?	Travis County, TX ranks first on cost-burden and severe-burden rates; Miami-Dade County, FL has the highest FY2024 two-bedroom FMR and a severe-share ratio above 57 percent.
Which county pairs high benchmark rent with high severe-burden share?	Miami-Dade County, FL combines the highest FY2024 two-bedroom FMR in the demo with a severe-share ratio above 57 percent.
Which counties should a housing policy analyst inspect first?	Travis County, Miami-Dade County, Hillsborough County, and Maricopa County are ranked in the structured result with burden and FMR fields preserved.
What limitation should accompany county comparisons?	Do not describe the live production result as a full 2018-2024 change estimate; the verified run combines FY2024 FMR with ACS/CHAS 2016-2020 renter burden context.

### Golden Workflow

Codex receives the housing affordability request.
The agent lists datasets and selects housing-affordability.
The agent drafts a remote run plan and asks for approval.
The remote run executes while the dashboard shows live status.
Final artifacts appear and the agent summarizes from them.
