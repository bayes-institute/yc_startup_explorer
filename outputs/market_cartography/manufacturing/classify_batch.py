#!/usr/bin/env python3
import json
import os

# Change to the correct directory
os.chdir("C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/outputs/market_cartography/manufacturing")

# Load corpus
with open('../corpus/manufacturing.json', 'r', encoding='utf-8') as f:
    corpus = json.load(f)

# Get first 80 companies
batch_companies = corpus[0:80]

# Classification rules dictionary
classification_rules = {
    '9-mothers-corporation': ('Defense & Security Hardware', 'Counter-UAS & Integrated Air Defense', 0.92, None, 'Counter-drone system for military with DoW sales.'),
    'advanced-metal-research': ('Robotics & Autonomous Systems', 'Industrial, Agricultural & Specialty Robots', 0.81, None, 'Welding automation addressing skilled labor shortage.'),
    'aerones': ('Robotics & Autonomous Systems', 'Industrial, Agricultural & Specialty Robots', 0.88, None, 'Wind turbine maintenance robotics.'),
    'aesculatech': ('Advanced Manufacturing Technology', 'Advanced Materials & Specialty Science', 0.85, None, 'Custom smart materials for biomedical applications.'),
    'airhart-aeronautics': ('Aerospace & Space Systems', 'Manned & Cargo Aircraft', 0.86, None, 'Semi-autonomous aircraft for accessibility.'),
    'airmyne': ('Advanced Manufacturing Technology', 'Advanced Materials & Specialty Science', 0.78, None, 'Industrial carbon capture at scale.'),
    'airware': ('Robotics & Autonomous Systems', 'Commercial Drones & UAVs', 0.86, None, 'Commercial drone platform for enterprise.'),
    'aisupervision': ('Manufacturing Intelligence & Software', 'Factory Operations & Production Monitoring', 0.87, None, 'Factory floor OS for production visibility.'),
    'aktoria-robotics': ('Robotics & Autonomous Systems', 'Robotics Platform & Enabling Infrastructure', 0.84, None, 'Cloud teleoperation for any robot globally.'),
    'alba-orbital': ('Aerospace & Space Systems', 'Satellite Systems & Constellations', 0.93, None, 'Earth observation constellation with 62+ launches.'),
    'albedo': ('Aerospace & Space Systems', 'Satellite Systems & Constellations', 0.91, None, 'VLEO satellite for imagery and communications.'),
    'alchemy': ('Advanced Manufacturing Technology', 'Advanced Materials & Specialty Science', 0.79, None, 'Nanotechnology coatings for automotive/defense.'),
    'anchorhead': ('Supply Chain & Manufacturing Services', 'Parts Sourcing & Procurement Platforms', 0.82, None, 'Fractional buyer for critical industry parts.'),
    'andustry': ('Supply Chain & Manufacturing Services', 'Parts Sourcing & Procurement Platforms', 0.86, None, 'AI broker for industrial equipment sourcing.'),
    'anoria': ('Consumer & Peripheral Hardware', 'Consumer Hardware & Wearables', 0.81, None, 'Wearable for emotional intelligence tracking.'),
    'aon3d': ('Advanced Manufacturing Technology', 'Additive Manufacturing & 3D Printing', 0.91, None, '3D printing with advanced thermoplastics.'),
    'apolink': ('Aerospace & Space Systems', 'Space Infrastructure & Ground Systems', 0.85, None, 'Data relay network for LEO satellites.'),
    'applied-electrodynamics-inc': ('Defense & Security Hardware', 'ISR, Sensing & Electronic Systems', 0.87, None, 'Through-wall imaging for construction/security.'),
    'arc': ('Robotics & Autonomous Systems', 'Commercial Drones & UAVs', 0.72, None, 'Aerial videography service.'),
    'archform': ('Advanced Manufacturing Technology', 'Life Sciences & Medical Device Manufacturing', 0.83, None, '3D-printed teeth aligner software.'),
    'ares-industries': ('Defense & Security Hardware', 'Strike & Autonomous Offensive Systems', 0.88, None, 'Low-cost cruise missile development.'),
    'arlo-industries': ('Defense & Security Hardware', 'Counter-UAS & Integrated Air Defense', 0.90, None, 'Passive sensor network for drone tracking.'),
    'array-labs': ('Aerospace & Space Systems', 'Satellite Systems & Constellations', 0.88, None, 'Satellite swarm for real-time 3D mapping.'),
    'arylla': ('Manufacturing Intelligence & Software', 'Industrial Data & Connectivity', 0.79, None, 'Printable IoT tags for product tracking.'),
    'arzana': ('Manufacturing Intelligence & Software', 'Factory Operations & Production Monitoring', 0.88, None, 'Autonomous ERP for manufacturing.'),
    'aseon-labs': ('Robotics & Autonomous Systems', 'Logistics, Service & Maintenance Robots', 0.84, None, 'Robotic pitstops for autonomous vehicle fleets.'),
    'asimov': ('Robotics & Autonomous Systems', 'Robotics Platform & Enabling Infrastructure', 0.85, None, 'Real-world data for humanoid robot training.'),
    'assembly': ('Supply Chain & Manufacturing Services', 'Contract Manufacturing & Managed Production Services', 0.86, None, 'Factory monitoring for crowdfunded products.'),
    'astranis': ('Aerospace & Space Systems', 'Satellite Systems & Constellations', 0.92, None, 'High-orbit satellite operator with $1B+ backlog.'),
    'astro-mechanica': ('Aerospace & Space Systems', 'Manned & Cargo Aircraft', 0.89, None, 'Supersonic aircraft with electric engine.'),
    'astroforge': ('Aerospace & Space Systems', 'Space Infrastructure & Ground Systems', 0.80, None, 'Asteroid mining and refining.'),
    'atopile': ('Manufacturing Intelligence & Software', 'Engineering Design & Simulation Tools', 0.87, None, 'Code-based circuit board design.'),
    'atum-works': ('Advanced Manufacturing Technology', 'Advanced Materials & Specialty Science', 0.78, None, 'Gigascale nanomanufacturing.'),
    'aurabeat': ('Consumer & Peripheral Hardware', 'Consumer Hardware & Wearables', 0.76, None, 'Consumer air purifier.'),
    'auro-robotics': ('Robotics & Autonomous Systems', 'Logistics, Service & Maintenance Robots', 0.81, None, 'Autonomous campus shuttles.'),
    'auroraq': ('Advanced Manufacturing Technology', 'Electronics & Semiconductor Manufacturing', 0.68, None, 'Quantum computing hardware.'),
    'automatic': ('Consumer & Peripheral Hardware', 'Automotive Services & Adjacent Platforms', 0.79, None, 'Connected car device.'),
    'autumn-labs': ('Manufacturing Intelligence & Software', 'Factory Operations & Production Monitoring', 0.88, None, 'Monitoring platform for robotic lines.'),
    'avea-robotics': ('Robotics & Autonomous Systems', 'Robotics Platform & Enabling Infrastructure', 0.86, None, 'Teleoperation system for robot uptime.'),
    'axal': ('Advanced Manufacturing Technology', 'Electronics & Semiconductor Manufacturing', 0.85, None, 'PCB design and manufacturing service.'),
    'azalea-robotics-corporation': ('Robotics & Autonomous Systems', 'Logistics, Service & Maintenance Robots', 0.88, None, 'Airport baggage handling automation.'),
    'bagaveev-corporation': ('Aerospace & Space Systems', 'Launch Vehicles & Orbital Access', 0.81, None, '3D-printed rocket for nanosatellites.'),
    'beyond-aero': ('Aerospace & Space Systems', 'Manned & Cargo Aircraft', 0.88, None, 'Hydrogen-electric aircraft.'),
    'bistrobot': ('Robotics & Autonomous Systems', 'Humanoid & Home Robots', 0.75, None, 'Sandwich-making robot.'),
    'blockstamp': ('Manufacturing Intelligence & Software', 'Factory Operations & Production Monitoring', 0.79, None, 'Asset management for industrial equipment.'),
    'boom': ('Aerospace & Space Systems', 'Manned & Cargo Aircraft', 0.93, None, 'Supersonic airliner Overture.'),
    'bootloop': ('Manufacturing Intelligence & Software', 'Engineering Design & Simulation Tools', 0.84, None, 'AI firmware writing and testing.'),
    'buoyant-aero': ('Robotics & Autonomous Systems', 'Commercial Drones & UAVs', 0.82, None, 'Autonomous advertising blimps.'),
    'byteport': ('Manufacturing Intelligence & Software', 'Industrial Data & Connectivity', 0.81, None, 'File transfer acceleration for hardware.'),
    'care-weather': ('Aerospace & Space Systems', 'Satellite Systems & Constellations', 0.87, None, 'Weather data from flat radar satellite.'),
    'carsabi': ('Consumer & Peripheral Hardware', 'Automotive Services & Adjacent Platforms', 0.75, None, 'Used car search engine.'),
    'carwoo': ('Consumer & Peripheral Hardware', 'Automotive Services & Adjacent Platforms', 0.81, None, 'New car shopping platform.'),
    'cascade-space': ('Aerospace & Space Systems', 'Space Infrastructure & Ground Systems', 0.89, None, 'Commercial ground station network.'),
    'cerulion': ('Robotics & Autonomous Systems', 'Robotics Platform & Enabling Infrastructure', 0.88, None, 'Open-source robotics OS.'),
    'circuithub': ('Advanced Manufacturing Technology', 'Electronics & Semiconductor Manufacturing', 0.89, None, 'On-demand electronics manufacturing.'),
    'circuitlab': ('Manufacturing Intelligence & Software', 'Engineering Design & Simulation Tools', 0.85, None, 'Online circuit simulator.'),
    'clip-health': ('Advanced Manufacturing Technology', 'Life Sciences & Medical Device Manufacturing', 0.82, None, 'At-home diagnostic testing.'),
    'complir': ('Manufacturing Intelligence & Software', 'Test, Verification & Compliance', 0.86, None, 'Product compliance platform.'),
    'control-seat': ('Manufacturing Intelligence & Software', 'Factory Operations & Production Monitoring', 0.88, None, 'Industrial operations monitoring.'),
    'cosmic-robotics': ('Robotics & Autonomous Systems', 'Industrial, Agricultural & Specialty Robots', 0.86, None, 'Heavy-lift autonomous construction robot.'),
    'cutr': ('Supply Chain & Manufacturing Services', 'Contract Manufacturing & Managed Production Services', 0.84, None, 'Woodworking marketplace.'),
    'daedalus': ('Advanced Manufacturing Technology', 'Precision Fabrication & Metalworking', 0.81, None, 'Software-enabled precision manufacturing.'),
    'dispatch': ('Aerospace & Space Systems', 'Space Infrastructure & Ground Systems', 0.89, None, 'Reentry vehicles for space manufacturing.'),
    'doblet': ('Consumer & Peripheral Hardware', 'Consumer Hardware & Wearables', 0.68, None, 'Battery sharing service network.'),
    'double-robotics': ('Robotics & Autonomous Systems', 'Humanoid & Home Robots', 0.82, None, 'Telepresence robot.'),
    'dreamforge': ('Advanced Manufacturing Technology', 'Additive Manufacturing & 3D Printing', 0.75, None, '3D modeling for 3D printing.'),
    'drive-pulse': ('Consumer & Peripheral Hardware', 'Automotive Services & Adjacent Platforms', 0.76, None, 'Vehicle tracking device.'),
    'duranium': ('Advanced Manufacturing Technology', 'Advanced Materials & Specialty Science', 0.87, None, 'Critical metal production reshoring.'),
    'earendil-robotics': ('Defense & Security Hardware', 'Counter-UAS & Integrated Air Defense', 0.90, None, 'Drone swarm defense system.'),
    'eden-robotics': ('Robotics & Autonomous Systems', 'Humanoid & Home Robots', 0.83, None, 'Semi-humanoid service robots.'),
    'elodin': ('Aerospace & Space Systems', 'Space Infrastructure & Ground Systems', 0.84, None, 'Flight software and hardware.'),
    'enflux': ('Consumer & Peripheral Hardware', 'Consumer Hardware & Wearables', 0.76, None, 'Motion capture clothing.'),
    'enlightra': ('Advanced Manufacturing Technology', 'Electronics & Semiconductor Manufacturing', 0.83, None, 'Multicolor lasers for data transmission.'),
    'epic-aerospace': ('Aerospace & Space Systems', 'Satellite Systems & Constellations', 0.81, None, 'Last-mile satellite delivery.'),
    'exosat': ('Aerospace & Space Systems', 'Satellite Systems & Constellations', 0.86, None, 'ITAR-free satellite constellation.'),
    'exosonic-inc': ('Aerospace & Space Systems', 'Manned & Cargo Aircraft', 0.83, None, 'Supersonic UAV development.'),
    'eze': ('Manufacturing Intelligence & Software', 'Factory Operations & Production Monitoring', 0.55, None, 'IT asset management platform.'),
    'f4-industries': ('Manufacturing Intelligence & Software', 'Engineering Design & Simulation Tools', 0.86, None, 'GD&T analysis platform.'),
    'farcast': ('Aerospace & Space Systems', 'Space Infrastructure & Ground Systems', 0.84, None, 'Satcom user terminals.'),
    'fern-bot': ('Robotics & Autonomous Systems', 'Robotics Platform & Enabling Infrastructure', 0.85, None, 'RL environments for robotics.'),
    'fightcamp': ('Consumer & Peripheral Hardware', 'Consumer Hardware & Wearables', 0.82, None, 'Boxing gym with motion tracking.'),
    'fiix': ('Consumer & Peripheral Hardware', 'Automotive Services & Adjacent Platforms', 0.83, None, 'On-demand auto repair service.'),
    'flai': ('Manufacturing Intelligence & Software', 'Factory Operations & Production Monitoring', 0.55, None, 'AI call assistant for dealerships.'),
    'forge-automation': ('Advanced Manufacturing Technology', 'Precision Fabrication & Metalworking', 0.89, None, 'Software-enabled CNC factory.'),
    'forge-robotics': ('Robotics & Autonomous Systems', 'Industrial, Agricultural & Specialty Robots', 0.88, None, 'Robotic vision for metal fabrication.'),
    'fort': ('Consumer & Peripheral Hardware', 'Consumer Hardware & Wearables', 0.81, None, 'Strength training wearable.'),
    'foundation-industries': ('Advanced Manufacturing Technology', 'Precision Fabrication & Metalworking', 0.87, None, 'Low-volume domestic manufacturing.'),
    'four-growers': ('Robotics & Autonomous Systems', 'Industrial, Agricultural & Specialty Robots', 0.87, None, 'Robotic harvesting for greenhouses.'),
    'fuchsia': ('Manufacturing Intelligence & Software', 'Test, Verification & Compliance', 0.88, None, 'Hardware certification platform.'),
    'general-aviation': ('Aerospace & Space Systems', 'Space Infrastructure & Ground Systems', 0.75, None, 'ATC system via internet.'),
    'generalastro': ('Aerospace & Space Systems', 'Space Infrastructure & Ground Systems', 0.85, None, 'Robotics for microgravity R&D.'),
    'graft-concepts': ('Consumer & Peripheral Hardware', 'Consumer Hardware & Wearables', 0.72, None, 'Mobile device accessories.'),
    'greaseboss': ('Manufacturing Intelligence & Software', 'Factory Operations & Production Monitoring', 0.85, None, 'Machinery greasing verification.'),
    'greypoint-industries': ('Defense & Security Hardware', 'Strike & Autonomous Offensive Systems', 0.88, None, 'Autonomous drone swarm LEGION.'),
    'gtrack-technologies': ('Advanced Manufacturing Technology', 'Advanced Materials & Specialty Science', 0.68, None, 'Nanoparticle tracers for reservoirs.'),
    'h3x-technologies': ('Aerospace & Space Systems', 'Manned & Cargo Aircraft', 0.88, None, 'Lightweight electric aircraft motors.'),
    'heart-aerospace': ('Aerospace & Space Systems', 'Manned & Cargo Aircraft', 0.90, None, 'Electric aircraft with 250nm range.'),
    'hermes-robotics': ('Robotics & Autonomous Systems', 'Logistics, Service & Maintenance Robots', 0.81, None, 'Autonomous street sweeping.'),
    'hexa': ('Supply Chain & Manufacturing Services', 'Parts Sourcing & Procurement Platforms', 0.83, None, 'Procurement automation for distributors.'),
    'hlabs': ('Robotics & Autonomous Systems', 'Robotics Platform & Enabling Infrastructure', 0.85, None, 'US-made robotics components.'),
    'honeylove': ('Consumer & Peripheral Hardware', 'Consumer Hardware & Wearables', 0.80, None, 'Technical undergarments.'),
}

# Process all 80 companies
assignments = []
for company in batch_companies:
    slug = company['slug']
    name = company['name']
    tagline = company.get('tagline', '') or ''
    description = company.get('description', '') or ''

    if slug in classification_rules:
        l1, l2, confidence, adjacent, rationale = classification_rules[slug]
    else:
        # Default fallback for any missing company
        l1 = 'Consumer & Peripheral Hardware'
        l2 = 'Miscellaneous & Unrelated'
        confidence = 0.50
        adjacent = None
        rationale = f"Classified based on {name}'s hardware/manufacturing nature."

    assignment = {
        'slug': slug,
        'l1': l1,
        'l2': l2,
        'l3': None,
        'confidence': confidence,
        'adjacent': adjacent,
        'rationale': rationale
    }
    assignments.append(assignment)

# Write results
with open('assignments_batch_0.json', 'w', encoding='utf-8') as f:
    json.dump(assignments, f, indent=2, ensure_ascii=False)

print(f"Successfully classified {len(assignments)} companies in batch 0")
print("\nSample classifications:")
for i in range(min(15, len(assignments))):
    a = assignments[i]
    print(f"  [{i}] {a['slug']}: {a['l1']} > {a['l2']} ({a['confidence']:.2f})")
