# Mireye | Infrastructure for Physical World AI Agents

**URL:** https://www.mireye.com/
**Description:** One API and MCP to connect agents to the physical world with accurate data enrichment, signals and tools.

---

## Physical world context for AI agents

One API for data, enrichment, tools and signals.

### Every value cited

USGS
FEMA
NOAA
USDA
EPA
EIA
FCC
CENSUS
NREL
USFWS
USFS
FHWA
FAA
BTS
USACE
BLM
HUD
FHFA
BLS
NSIDC
OVERTURE
REGRID
JRC
SENTINEL-2
USGS
FEMA
NOAA
USDA
EPA
EIA
FCC
CENSUS
NREL
USFWS
USFS
FHWA
FAA
BTS
USACE
BLM
HUD
FHFA
BLS
NSIDC
OVERTURE
REGRID
JRC
SENTINEL-2

### Power your agents to make decisions about the physical world

Without Mireye

What's the elevation at 40.7128, -74.006?

Claude

I don't have real-time access to elevation databases. Based on general knowledge, the area near 40.7128, -74.006 (Manhattan, NYC) has elevations ranging from roughly sea level to about 10 to 50 meters depending on the specific location.
Would you like me to suggest some online tools for looking up precise elevation?

No source. No timestamp. Estimated range.

With Mireye
live · captured 2026-07-28

What's the elevation at 40.7128, -74.006?

Claude, powered by Mireye

The elevation at 40.7128, -74.006 is 13.03 meters above sea level (NAVD88 datum).

elevation
= 13.03 meters
source
= USGS_3DEP_COG
fetched
= 2026-07-28
confidence
= medium

Federal source, clickable URL, fetched timestamp, confidence.

### One API to connect your agents to physical world data, enrichment, tools and signals

AI agents — Claude, ChatGPT, Kimi, Gemini, Cursor, Grok, Copilot, DeepSeek, or custom agents — ask Mireye through one API with MCP tools. Mireye returns cited data, enrichment, proprietary fields, signals and tools, indexed from the physical world. A field the catalog doesn't have yet can be requested — matched against the catalog first, and a genuine gap becomes one queued build that flows back into Mireye for every caller after.

AI agents

asks
Mireye

One API · MCP tools

What you get

Cited data
Enrichment
Proprietary fields
Signals
Tools
indexed

Physical world

Field requests, queued builds
source data

AI agentsasksMireyeOne API · MCP toolsWhat you getCited dataEnrichmentProprietary fieldsSignalsToolsindexedPhysical worldsource dataField requests, queued builds→ back into Mireye

### Sectors we power

Every “should I care about this place, and why?” question routes to the same API — these are the desks already asking it.

Data center siting

Ashburn, VA

Screen a data center at 39.0438, -77.4874: slope, FEMA flood zone, nearest 345 kV line, substation voltage and status, and the county's interconnection queue.

Mireye

Power
Flood
Terrain
Queue
Show the agent question for Data center siting
Renewable energy siting

Central Iowa

Solar farm screening at 41.9, -93.5: slope, cardinal aspect, annual irradiance, interconnect distance, and the soil drainage class.

Mireye

Slope
Irradiance
Interconnect
Land cover
Show the agent question for Renewable energy siting
Insurance underwriting

Galveston, TX

Coastal exposure at 29.2899, -94.7875: flood zone, base flood elevation, design wind speed, distance to coast, wetland intersect.

Mireye

Flood
Wind
Coast
Wetlands
Show the agent question for Insurance underwriting
Mortgage & title

Lower Manhattan, NYC

Property hazard disclosure at 40.7128, -74.006: elevation, coastal proximity, watershed jurisdiction, wetland intersection.

Mireye

Terrain
Coast
Watershed
Wetlands
Show the agent question for Mortgage & title
Residential land

Williamson County, TX

Diligence a 140-acre tract at 30.6327, -97.6772: parcel boundary and acreage, floodplain overlap, distance to transmission, wetland acres on the parcel.

Mireye

Parcels
Floodplain
Transmission
Wetlands
Show the agent question for Residential land
Commercial lending

Phoenix, AZ

Collateral assessment at 33.4484, -112.074: slope, flood zone, road access, utility service territory, soil shrink-swell class.

Mireye

Flood
Access
Utilities
Soils
Show the agent question for Commercial lending

#### Data center siting

#### Renewable energy siting

#### Insurance underwriting

#### Mortgage & title

#### Residential land

#### Commercial lending

### Ask anything about a place.

Ask a question about a place and get a cited answer. One call can resolve an address, fetch fields, and measure distances, and you get back the plan it ran so you can replay it.

### Turn anything into a place.

Send a US street address and get back the coordinate it names, with how that coordinate was derived — sitting on the parcel, or interpolated along a street centerline — and a confidence score. Centroid-grade and low-confidence matches are refused rather than guessed.

### One string, the whole stack.

Geocoding gives you a point. Lookup gives you the place: county, tract, congressional district, metro, timezone, elevation and flood status resolved in the same call — and a typed refusal when the match is not good enough to stand behind.

### Cited facts at any location.

Name the fields or a preset and get typed values for any US location, each with its source, fetch time, and confidence. Send hundreds of locations in one call, and one bad address does not fail the rest.

presetslong jobs — /v1/runsboundaries · 4building_lookup · 4data_center_siting · 90flood_risk · 13grid_interconnect · 29land_cover · 5natural_hazard · 14points_of_interest · 23site_selection · 54solar_siting · 26storage_siting · 19terrain · 6utilities · 18wildfire_underwrite · 6wind_siting · 26

### Measure what the data can't say.

Four drive-time operations at any US or Canadian location: point-to-point distance, nearest-by-road over curated infrastructure sets — airports, substations, power plants, rail, ports, urban areas — screening by drive-time cutoff, and labor sheds. Every answer states what it charged and what it can't know.

### Request a field that doesn't exist yet.

Describe the data in plain language, with the locations where you need it. Already in the catalog and you get the field plus a cited sample now; close but not exact and you get the near miss to accept or reject; nothing answers it and one build is queued with a request_id to poll. An ask Mireye can't index — real-time, commercially licensed, personal contact data — comes back as a typed no with somewhere else to go.

### Frequently asked questions

What does Mireye actually do?
Mireye is the physical-world layer for AI agents: sourced data, enrichment, and the tools on top of them. Ask a question in natural language, resolve an address to its canonical parcel, or fetch cited fields at any US coordinate — one API and one MCP server, with a citation attached to every field.
What does it cost?
What region does Mireye cover?
Where does the data come from?
How fresh is the data?
What if the field I need doesn't exist?
Does Mireye train on my queries?

#### What does Mireye actually do?

Mireye is the physical-world layer for AI agents: sourced data, enrichment, and the tools on top of them. Ask a question in natural language, resolve an address to its canonical parcel, or fetch cited fields at any US coordinate — one API and one MCP server, with a citation attached to every field.

#### What does it cost?

Credit-based pricing. The free tier is 5,000 credits a month with no card; paid plans start at $19/mo, and extra credits are always $1.00 per 1,000 on every plan. Credits are the unit across all endpoints, and the credit price per call type is published on the pricing page.

#### What region does Mireye cover?

United States for the data catalog, with one exception: drive-time analysis (/v1/proximity) covers the US and Canada. Most of the catalog is US federal (USGS, FEMA, NOAA, USDA, BLM, EPA, EIA and more), with a few open and licensed additions such as Overture and Sentinel-2. Every value carries its own source, so you can always see which one you are relying on.

#### Where does the data come from?

85 authoritative sources, federal datasets primarily, plus county records and open datasets. Every field in every response returns a source name, a source URL, a fetched_at timestamp, and a confidence level so the agent can pass provenance straight through to the end user or auditor.

#### How fresh is the data?

It varies by layer. Elevation (USGS 3DEP) is effectively static. FEMA flood maps refresh on FEMA's cadence. USDA cropland updates yearly. Every response includes the fetched_at timestamp so the agent always knows what it is looking at.

#### What if the field I need doesn't exist?

Order it. Every plan includes field requests — file one and we research, build and validate the field, then notify you when it goes live: permanently, for every future caller. Requests are matched against the catalog first, and honestly rejected when they can't be built.

#### Does Mireye train on my queries?

No. Your queries and the answers we return are not used to train any model.

### Give your agents the context to act in the physical world.

---
## Images

![image](images/01_04.webp)
![image](images/02_08.webp)
![image](images/03_yc.svg)
![image](images/04_03.webp)
![image](images/05_01.webp)
![image](images/06_05.webp)
![image](images/07_06.webp)
