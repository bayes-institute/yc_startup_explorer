import json

# Read taxonomy and corpus
with open('outputs/market_cartography/hospitality_and_travel/cartography.json', encoding='utf-8') as f:
    taxonomy = json.load(f)

with open('outputs/market_cartography/corpus/hospitality_and_travel.json', encoding='utf-8') as f:
    corpus = json.load(f)

# Manual classifications based on detailed analysis
classifications = {
    "adventurous-co": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Discovery & Booking",
        "l3": None,
        "confidence": 0.75,
        "adjacent": "Restaurant & Food Service > Corporate & Office Food",
        "rationale": "Experiences platform for travel discovery. Disney meets Airbnb Experiences suggests leisure travel discovery focusing on activities/accommodations."
    },
    "atlas": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Operating system for restaurants across SE Asia—core product enables restaurants to start, run, and grow."
    },
    "bluesmart": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Infrastructure & In-Trip Services",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Connected smart luggage is a travel product/accessory consumed during journeys. Fits infrastructure/in-trip services."
    },
    "butter-systems": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Restaurant table-management and in-venue ordering tech; enables faster operations and impulse sales for operators."
    },
    "chow-central-inc": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Delivery Operators & Ghost Kitchens",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Delivery-only restaurant (500chow) operating in Nigeria; ghost kitchen model with low-cost, high-volume delivery."
    },
    "duffel": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Infrastructure & In-Trip Services",
        "l3": None,
        "confidence": 0.85,
        "adjacent": "Travel & Accommodation > Travel Discovery & Booking",
        "rationale": "Travel booking API and toolkit sold to third-party businesses; infrastructure layer enabling travel products."
    },
    "flightfox": {
        "l1": "Travel & Accommodation",
        "l2": "Corporate & Group Travel Management",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Group and corporate travel management platform with human expertise; specializes in study-abroad organizations."
    },
    "flok": {
        "l1": "Travel & Accommodation",
        "l2": "Corporate & Group Travel Management",
        "l3": None,
        "confidence": 0.85,
        "adjacent": "Restaurant & Food Service > Corporate & Office Food",
        "rationale": "End-to-end company retreat planning combining hotel blocks and itinerary design. Primarily travel-focused."
    },
    "foodcourt": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Delivery Operators & Ghost Kitchens",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Virtual restaurant / dark kitchen operator in Africa; full-stack approach controlling production and delivery."
    },
    "frogmetrics": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.75,
        "adjacent": None,
        "rationale": "Restaurant analytics and customer feedback collection via in-venue touchscreens; helps operators track metrics."
    },
    "getgoing": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Discovery & Booking",
        "l3": None,
        "confidence": 0.80,
        "adjacent": "Travel & Accommodation > Corporate & Group Travel Management",
        "rationale": "Travel search and booking platform; serves Fortune 500s and TMCs. Transparent opaque model suggests consumer and corporate clients."
    },
    "goodybag": {
        "l1": "Restaurant & Food Service",
        "l2": "Corporate & Office Food",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Platform connecting companies to restaurants for catering orders; B2B catering marketplace for workplace food."
    },
    "graffitigeo": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Discovery & Consumer Platforms",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "Mobile app for restaurant reviews and discovery; voting and restaurant profiles similar to Yelp."
    },
    "guesty": {
        "l1": "Travel & Accommodation",
        "l2": "Accommodation & Rental Platforms",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Short-term rental property management system; manages listings across Airbnb, Booking.com, etc."
    },
    "hideout": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Delivery Operators & Ghost Kitchens",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Portfolio of delivery-only restaurant brands; owns and operates kitchens, fits ghost kitchen operator model."
    },
    "higherme": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Hiring and HR software for restaurant and retail; helps operators recruit and manage staff."
    },
    "hipmunk": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Discovery & Booking",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Consumer travel metasearch comparing flights, hotels, trains with visual interface. Clear travel discovery platform."
    },
    "instantq": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "Platform enabling restaurants to distribute JIT promotions to customers; marketing/operations tool for operators."
    },
    "madeats": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Delivery Operators & Ghost Kitchens",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Delivery-only restaurant group operating ghost kitchens in Philippines; owns and operates food brands."
    },
    "mipos-dev": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "API connecting restaurant tech services in Latam; integration/middleware for restaurant software ecosystem."
    },
    "myvr": {
        "l1": "Travel & Accommodation",
        "l2": "Accommodation & Rental Platforms",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Short-term rental management platform; centralizes multi-channel listings and automates operations."
    },
    "nextravel": {
        "l1": "Travel & Accommodation",
        "l2": "Corporate & Group Travel Management",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Corporate travel booking platform helping companies access negotiated hotel and car rates with policy/cost optimization."
    },
    "nino-foods": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Delivery Operators & Ghost Kitchens",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Owns and operates multiple QSR and cloud kitchen brands in India. Direct operator building fast-food empire."
    },
    "ourmenu": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "In-venue QR-code ordering platform for restaurants; replaces waiter ordering with digital ordering and payment."
    },
    "pop-meals": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Delivery Operators & Ghost Kitchens",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Cloud kitchen and QSR operator building food brands across Asia; owns and operates kitchens and restaurants."
    },
    "presto": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Automation tech for big chain restaurants; next-gen operational technology for McDonald's, Starbucks, etc."
    },
    "pursuit-2": {
        "l1": "Travel & Accommodation",
        "l2": "Accommodation & Rental Platforms",
        "l3": None,
        "confidence": 0.75,
        "adjacent": None,
        "rationale": "Property co-ownership and management platform for recreational properties; manages operations and shared ownership."
    },
    "reebee": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Discovery & Consumer Platforms",
        "l3": None,
        "confidence": 0.70,
        "adjacent": None,
        "rationale": "Flyer app for browsing local deals; covers retailers and restaurants. Primarily retail but includes restaurant component."
    },
    "rocketrip": {
        "l1": "Travel & Accommodation",
        "l2": "Corporate & Group Travel Management",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Corporate travel cost optimization platform incentivizing employees to spend less with policy enforcement."
    },
    "roomblocker": {
        "l1": "Travel & Accommodation",
        "l2": "Corporate & Group Travel Management",
        "l3": None,
        "confidence": 0.85,
        "adjacent": "Travel & Accommodation > Accommodation & Rental Platforms",
        "rationale": "Hotel booking for groups and events; enables group room block reservations for events."
    },
    "solve": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Infrastructure & In-Trip Services",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Airport fast-track, customs, and concierge services in 470+ airports; physical in-trip services during journeys."
    },
    "spice-data": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Restaurant data intelligence platform for enterprise; provides business insights and analytics for operators."
    },
    "stayflexi": {
        "l1": "Travel & Accommodation",
        "l2": "Accommodation & Rental Platforms",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Hotel and vacation rental operating system; automates operations and increases revenue from unsold inventory."
    },
    "sudden-coffee": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Supply Chain & Consumer Food Products",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "Direct-to-consumer crystallized instant coffee product; food/beverage product with tech-enabled delivery."
    },
    "suiteness": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Discovery & Booking",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Niche booking platform for luxury hotel suites; consumer-facing discovery and booking for group travelers."
    },
    "tab": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Discovery & Booking",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Travel discovery and booking platform with recommendations from experts and friends; direct booking model."
    },
    "tee-time-tommy": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Discovery & Booking",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "Golf tee-time booking platform; niche travel activity booking aligns with travel discovery."
    },
    "tomoguides": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Discovery & Booking",
        "l3": None,
        "confidence": 0.75,
        "adjacent": None,
        "rationale": "Mobile travel guides for destinations; personalized context-aware travel guidance fits discovery and planning."
    },
    "tovala": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Supply Chain & Consumer Food Products",
        "l3": None,
        "confidence": 0.75,
        "adjacent": None,
        "rationale": "Smart-oven meal subscription service; hardware plus subscription meal delivery, tech-enabled consumer food."
    },
    "triply": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Infrastructure & In-Trip Services",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Operating system for travel businesses in Africa; unifies payments, operations, and accounting for travel businesses."
    },
    "vaya": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Discovery & Booking",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "Travel discovery platform helping users find vacation deals; consumer-facing leisure travel booking."
    },
    "vaycayhero": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Discovery & Booking",
        "l3": None,
        "confidence": 0.85,
        "adjacent": "Travel & Accommodation > Accommodation & Rental Platforms",
        "rationale": "Vacation rental marketplace with verified listings and concierge; primarily consumer-facing discovery/booking."
    },
    "vendease": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Supply Chain & Consumer Food Products",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Marketplace connecting restaurants in Africa to farms and manufacturers for procurement; supply chain infrastructure."
    },
    "voosh": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Data visualization and business intelligence platform for food service brands; analytics and decision support for operators."
    },
    "wheelys-cafe": {
        "l1": "Restaurant & Food Service",
        "l2": "Food Delivery Operators & Ghost Kitchens",
        "l3": None,
        "confidence": 0.80,
        "adjacent": None,
        "rationale": "Bicycle cafe franchise model; asset-light food operator enabling franchisees to start cafes with minimal investment."
    },
    "yumbin": {
        "l1": "Restaurant & Food Service",
        "l2": "Corporate & Office Food",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Self-checkout office food markets replacing vending machines; workplace food program and employee benefits."
    },
    "yumdots": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Discovery & Consumer Platforms",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Mobile app for finding and reviewing local restaurants; map-based discovery service similar to Yelp."
    },
    "zerocater": {
        "l1": "Restaurant & Food Service",
        "l2": "Corporate & Office Food",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Corporate catering and cafeteria platform for workplace food; manages employee meal programs and benefits."
    },
    "zerostorefront": {
        "l1": "Restaurant & Food Service",
        "l2": "Restaurant Operations Software",
        "l3": None,
        "confidence": 0.90,
        "adjacent": None,
        "rationale": "Data platform connecting restaurant applications; warehouses data to improve analytics and operations for operators."
    },
    "zesty": {
        "l1": "Restaurant & Food Service",
        "l2": "Corporate & Office Food",
        "l3": None,
        "confidence": 0.95,
        "adjacent": None,
        "rationale": "Corporate food program provider; curates meals from local restaurants for office environments."
    },
    "zingbus": {
        "l1": "Travel & Accommodation",
        "l2": "Travel Infrastructure & In-Trip Services",
        "l3": None,
        "confidence": 0.85,
        "adjacent": None,
        "rationale": "Ground transport operator aggregating bus companies in India; operates intercity travel services."
    }
}

# Read corpus
with open('outputs/market_cartography/corpus/hospitality_and_travel.json', encoding='utf-8') as f:
    corpus = json.load(f)

# Build output array
output = []
for company in corpus[:51]:
    slug = company['slug']
    if slug in classifications:
        classification = classifications[slug]
        output.append({
            "slug": slug,
            "l1": classification["l1"],
            "l2": classification["l2"],
            "l3": classification["l3"],
            "confidence": classification["confidence"],
            "adjacent": classification["adjacent"],
            "rationale": classification["rationale"]
        })

# Write output
output_path = 'outputs/market_cartography/hospitality_and_travel/assignments_batch_0.json'
with open(output_path, 'w') as f:
    json.dump(output, f, indent=2)

print(f"Classified {len(output)} companies")
print(f"Output written to {output_path}")
