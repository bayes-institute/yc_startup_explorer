# Monarcha - Investment Memo

**Batch:** S25 | **Location:** San Francisco, CA | **Team:** 2 | **YC Partner:** Gustaf Alstromer
**Tagline:** Turn maps into data
**Website:** monarcha.ai

---

## 1. Industry Reality and Underlying Pain

Geospatial intelligence is foundational to three of the most capital-intensive industries on earth: mining and natural resources, infrastructure and utilities, and government land management. All three share a common data crisis: their most critical spatial information is locked in paper maps, hand-drawn surveys, scanned plat books, field notebooks, and PDF archives accumulated over decades or centuries. A mining company evaluating a potential acquisition may have hundreds of historical drill hole logs and geological survey maps essential for resource estimation -- but those documents exist as TIFF scans or paper folders, not as queryable spatial data. A county assessor's office may hold fifty years of recorded plats never linked to their GIS system. A utility company may have as-built drawings for underground infrastructure that exist only as PDF scans that cannot be overlaid on a modern digital map.

The georeferencing process -- transforming a scanned map into an accurate, coordinate-referenced GIS layer -- is highly specialized work. It requires identifying the original coordinate system (which may be a custom local mine grid, a now-obsolete datum, or a regional projection with no digital reference), matching control points between the scanned image and real-world coordinates, and applying mathematical transformation to warp the image into alignment. A trained GIS specialist can georeference one complex historical map in a day. A mining company sitting on a thousand maps from a legacy project is looking at years of manual work -- or the decision to skip georeferencing entirely and leave the spatial data inaccessible.

## 2. Why This Problem Deserves a Company Now

Three developments make 2025 the right time to attack this problem programmatically. First, multimodal AI vision models have crossed the threshold where they can read map legends, identify coordinate grid ticks, parse handwritten labels, and match control points at an accuracy level competitive with trained human specialists. This was not achievable with prior computer vision technology. Second, the critical minerals and mining investment cycle has accelerated as the energy transition drives demand for lithium, copper, cobalt, and rare earths. Exploration companies are revisiting legacy project files that were previously too expensive to digitize -- the ROI for unlocking that data has risen sharply. Third, government digitization mandates are pushing agencies to modernize paper archives into digital GIS systems, creating a large public-sector procurement pipeline.

Monarcha's announcement of a georeferencing engine trained on 100,000 annotated map pairs (April 2026) demonstrates investment in domain-specific model training rather than relying on general-purpose vision models -- a significant technical moat.

## 3. What Customers Did Before

Mining and infrastructure companies had three options. They hired GIS specialists or outsourced to geospatial consultancies charging $50-200 per map to georeference manually, with turnaround times of days to weeks. For large legacy archives, this was prohibitively expensive and slow. They purchased enterprise GIS software (Esri ArcGIS, QGIS) that includes georeferencing tools but requires a trained operator for every map -- no automation, no scale. Or they did nothing, leaving historical maps as scanned files with zero spatial queryability. Most companies chose option three by default, acknowledging that the manual digitization ROI only penciled out for their highest-priority maps.
## 4. Product Mechanics

Monarcha accepts scanned maps, PDFs, and images in any format (TIFF, PNG, JPEG, PDF) and processes them through three linked capabilities. Georeferencing: the AI identifies the coordinate system (including local mine grids, UTM, and custom projections), detects grid ticks and control points, and applies the transformation automatically. Output is a GeoTIFF ready for overlay in any GIS environment. The claimed processing time is under 90 seconds per document. Digitization: beyond georeferencing the base raster, Monarcha extracts vector features -- geological unit polygons, fault lines, drill hole markers, road centerlines, parcel boundaries -- converting map features into shapefile layers that can be edited and queried. Document extraction: for non-map documents (drill logs, assay certificates, lithology records, geochemistry results), Monarcha parses structured data -- collar coordinates, downhole intervals, grade values -- and outputs structured JSON ready for 3D modeling tools. A natural language query layer allows users to search across their entire processed document archive.

Outputs integrate directly with ArcGIS, Leapfrog, QGIS, and standard GIS formats. On-premise deployment is available for customers with data sovereignty requirements -- critical for mining companies that treat exploration data as proprietary competitive intelligence and for government agencies with security mandates.

## 5. Key Wedge and Differentiation

The primary technical differentiator is domain-specific model training. Monarcha's georeferencing engine, trained on 100,000 annotated map pairs, has learned the specific visual vocabulary of geological, cadastral, and topographic maps -- map legends, scale bars, coordinate grid formats, handwritten labels in field maps, local datum conventions -- in a way that a general-purpose vision model cannot replicate. This creates a compounding advantage: every map processed through the platform becomes a training signal that improves accuracy.

The multi-modal pipeline (georeferencing plus digitization plus document extraction plus NL query) is also differentiating. A competitor focused only on georeferencing automation addresses a portion of the workflow; Monarcha addresses the entire process from scan to queryable database, which is the workflow that enterprise teams actually need to complete. The government solution page signals deliberate vertical expansion from mining into public-sector land records, a logical adjacency with distinct procurement characteristics.

## 6. Customer Profile

Three distinct customer types are evident. Mining and exploration companies: geologists, exploration managers, and data managers who need to access historical drill data and geological maps for resource estimation, acquisition due diligence, or project permitting. These buyers have urgent needs tied to project timelines and are accustomed to paying for specialized GIS services. Infrastructure and engineering firms: utilities, oil and gas companies, and civil engineering firms managing as-built drawings and right-of-way records. Government agencies: county assessors, city planning departments, and state GIS offices digitizing land records, permit archives, and aerial imagery. Each segment has different procurement processes; the on-premise deployment option and audit trail capabilities are specifically designed to serve government and enterprise mining customers.

## 7. Business Model and Pricing

No public pricing is available. The likely model is consumption-based: pricing per document or per map processed, with a platform fee for API access and integration. Enterprise customers in mining and government likely pay annual contracts with volume commitments. The unit economics should be strong: the marginal cost of running an AI georeferencing job is trivial compared to the $50-200/map that manual specialists charge. Monarcha's pricing likely captures significant margin while remaining far below the incumbent alternative. A professional services component for initial archive digitization projects (batch-processing thousands of historical maps) is a natural revenue line that also generates training data.

## 8. Competitive Landscape

The direct automated georeferencing market is nascent. Traditional competitors are GIS service bureaus and freelance GIS specialists -- human labor rather than software. Esri, the dominant GIS software company, has not released an automated AI georeferencing product; their tools remain manual-operator dependent. Startups building in adjacent AI-for-geospatial spaces include Regrid (parcel data), Nearmap (aerial imagery analytics), and Orbital Insight (satellite imagery AI) -- but none focus on digitizing legacy scanned documents into GIS layers.

The risk is that Esri builds this capability into ArcGIS Pro, which would make automated georeferencing available to the enormous base of existing ArcGIS enterprise customers. However, Esri has historically been slow to adopt AI capabilities natively. A faster-moving pure-play competitor with a similar training approach would be the more serious near-term threat.
## 9. Expansion Path

Several expansion vectors are visible from the current footprint. (1) Deepen mining vertical with 3D model integration -- direct output to Leapfrog or Seequent 3D geological modeling software, turning Monarcha into the data preparation layer for the entire resource estimation workflow. (2) Expand into oil and gas, which has decades of legacy seismic surveys, well logs, and reservoir maps with similar digitization needs. (3) Build a SaaS marketplace for georeferenced historical maps -- a data product that organizations can license once digitized, creating recurring revenue from a single processing event. (4) Expand government vertical into European and Australian land registries, which have even larger legacy archives than US counties. (5) Sell to land title insurance companies and real estate data firms, which need parcel-level spatial data from historical plats for property transactions and risk assessment.

## 10. What Is Missing from Public Data

The two-person team size is the most significant risk flag. Building and selling enterprise software to mining companies and government agencies with a team of two is operationally constrained -- sales cycles are long, integration requirements are complex, and customer support for enterprise clients demands bandwidth. The founding team's background (James Spokes in design/product, Everett Lee in AI/ML engineering) is well-matched to building the product but light on GIS domain expertise and enterprise sales experience. It is unclear whether the company has paying customers or is still pre-revenue. The model accuracy claims (state-of-the-art accuracy, sub-60 second processing) lack third-party validation. Government procurement typically requires 12-18 month sales cycles, which is challenging for a two-person early-stage company.

## 11. Founder Interview Questions

1. Do you have paying customers today, and if so, what is the earliest customer's use case and the ARR or per-project revenue they represent?
2. The mining industry has historically been slow to adopt software -- how are you finding buyers, and what triggered your first inbound interest from a mining company?
3. Your AI georeferencing engine was trained on 100,000 annotated map pairs. Where did that training data come from, who annotated it, and what does accuracy look like on maps from pre-1950 cartographic conventions versus modern surveys?
4. The on-premise deployment option is listed on your site. Have any customers deployed on-premise, and what does that implementation look like operationally for a two-person team?
5. Esri is the Microsoft of GIS software and has enormous distribution into both mining and government. What happens to your business if they ship a credible AI georeferencing feature in ArcGIS Pro in 2026?
6. You list ArcGIS, Leapfrog, and QGIS as integrations -- which is the primary workflow for mining customers, and does your output require any manual correction before it is production-ready for Leapfrog 3D modeling?
7. Government agencies are a different buyer from mining companies. Are you actively selling to government, and if so, how are you navigating the procurement timeline at a two-person stage?
8. What is your accuracy rate on local mine grid maps -- the hardest case where no standard projection exists -- and how does a customer validate that your georeferencing is correct enough to stake exploration decisions on?
9. Do you have proprietary geospatial training data that a well-funded competitor could not replicate by licensing Esri datasets or scraping public GIS archives?
10. With only two team members, what is your plan for handling a large enterprise deal that requires custom integration, on-site implementation, and ongoing support -- and at what revenue milestone do you hire your first enterprise sales person?