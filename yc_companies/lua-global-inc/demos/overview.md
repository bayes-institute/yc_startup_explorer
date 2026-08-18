# Demo Gallery - Lua CLI

**URL:** https://docs.heylua.ai/demos/overview
**Description:** 15 production-ready solutions showcasing Lua's flexibility across business and IoT

---

### On this page

Overview
Advanced Features in Demos
Customer-Facing Agents
1. E-commerce Shopping Assistant
2. Customer Support Agent
3. Financial Services Onboarding
4. Hotel Booking Agent
4. Restaurant Ordering System
5. Real Estate Assistant
Internal-Facing Agents
8. HR Operations Assistant
9. Finance Operations Agent
10. SaaS Onboarding Assistant
11. Healthcare Patient Portal
12. Logistics & Shipping Tracker
IoT & Edge Computing Agents
13. Smart Light / GPIO Control
14. Greenhouse Climate Monitor
15. Security Camera Snapshot
16. Door Access Control
API Integration Breakdown
External APIs Used
Lua Platform APIs Used
Edge APIs Used
Integration Patterns Demonstrated
Learning Paths by Feature
Code Complexity Levels
Quick Start with Demos
All Demos at a Glance
Learn Concepts Through Demos
Next Steps

## Demo Gallery

### ​
Overview

Explore 15 complete, production-ready AI agent implementations across different industries and IoT use cases. Each demo shows full TypeScript code using the LuaAgent pattern with external APIs, Lua Platform APIs, and edge computing.

Every demo now uses LuaAgent for unified configuration, showing how to combine skills, webhooks, jobs, and processors in real-world applications.

Customer-Facing
6 demos for end-user interactions
Internal Operations
5 demos for business operations
IoT & Edge Computing
4 demos for Raspberry Pi and hardware control
Advanced Features
All demos use LuaAgent pattern with webhooks, jobs, and processors where applicable
External APIs
Stripe, Zendesk, Plaid, UPS, MLS, BambooHR, and more
Platform APIs
Products, Baskets, Orders, Data (vector search), Jobs, Templates
Edge APIs
Custom Flask APIs on Raspberry Pi for GPIO, sensors, and camera
Production-Ready
Complete code with error handling, validation, and best practices

### Customer-Facing

6 demos for end-user interactions

### Internal Operations

5 demos for business operations

### IoT & Edge Computing

4 demos for Raspberry Pi and hardware control

### Advanced Features

All demos use LuaAgent pattern with webhooks, jobs, and processors where applicable

### External APIs

Stripe, Zendesk, Plaid, UPS, MLS, BambooHR, and more

### Platform APIs

Products, Baskets, Orders, Data (vector search), Jobs, Templates

### Edge APIs

Custom Flask APIs on Raspberry Pi for GPIO, sensors, and camera

### Production-Ready

Complete code with error handling, validation, and best practices

### ​
Advanced Features in Demos

See real-world usage of advanced features across different demos:

LuaAgent
Webhooks
Jobs
PreProcessors
PostProcessors
Used in: ALL demos
Every demo shows proper agent configuration:
export const agent = new LuaAgent({
  name: "demo-agent",
  persona: "...",
  skills: [...],
  webhooks: [...],
  jobs: [...]
});

### ​
Customer-Facing Agents

#### ​
1. E-commerce Shopping Assistant

E-commerce Assistant
Complete shopping experience using Lua Platform APIs
Features: Product search, cart management, checkout, order tracking
APIs: Products, Baskets, Orders (Lua Platform)
Use case: Online stores, marketplaces

### E-commerce Assistant

Complete shopping experience using Lua Platform APIs
Features: Product search, cart management, checkout, order tracking
APIs: Products, Baskets, Orders (Lua Platform)
Use case: Online stores, marketplaces

#### ​
2. Customer Support Agent

Customer Support
Support automation with Zendesk + knowledge base
Features: Knowledge base search, ticket creation, status tracking
APIs: Zendesk API (external) + Lua Data (vector search)
Use case: Help desks, customer service teams

### Customer Support

Support automation with Zendesk + knowledge base
Features: Knowledge base search, ticket creation, status tracking
APIs: Zendesk API (external) + Lua Data (vector search)
Use case: Help desks, customer service teams

#### ​
3. Financial Services Onboarding

Financial Onboarding
KYC onboarding with document verification
Features: Document upload, identity verification, qualifying questions, account creation
APIs: Stripe Identity API (external) + Lua Data (applications)
Use case: Banks, fintech, investment platforms

### Financial Onboarding

KYC onboarding with document verification
Features: Document upload, identity verification, qualifying questions, account creation
APIs: Stripe Identity API (external) + Lua Data (applications)
Use case: Banks, fintech, investment platforms

#### ​
4. Hotel Booking Agent

Hotel Booking
Reservation management with availability checking
Features: Room search, bookings, cancellations, room service
APIs: Lua Data API (rooms, reservations)
Use case: Hotels, resorts, vacation rentals

### Hotel Booking

Reservation management with availability checking
Features: Room search, bookings, cancellations, room service
APIs: Lua Data API (rooms, reservations)
Use case: Hotels, resorts, vacation rentals

#### ​
4. Restaurant Ordering System

Restaurant Ordering
Food ordering and table reservations
Features: Menu browsing, order placement, reservations
APIs: Lua Products API (menu) + Data API (orders)
Use case: Restaurants, cafes, food services

### Restaurant Ordering

Food ordering and table reservations
Features: Menu browsing, order placement, reservations
APIs: Lua Products API (menu) + Data API (orders)
Use case: Restaurants, cafes, food services

#### ​
5. Real Estate Assistant

Real Estate
Property search with MLS integration
Features: Property search, viewings, favorites, comparisons
APIs: MLS API (external) + Lua Data (cache, favorites)
Use case: Real estate agencies, property management

### Real Estate

Property search with MLS integration
Features: Property search, viewings, favorites, comparisons
APIs: MLS API (external) + Lua Data (cache, favorites)
Use case: Real estate agencies, property management

### ​
Internal-Facing Agents

#### ​
8. HR Operations Assistant

HR Assistant
Employee management with BambooHR integration
Features: Employee lookup, time off requests, policy search
APIs: BambooHR API (external) + Lua Data (policies)
Use case: HR departments, employee self-service

### HR Assistant

Employee management with BambooHR integration
Features: Employee lookup, time off requests, policy search
APIs: BambooHR API (external) + Lua Data (policies)
Use case: HR departments, employee self-service

#### ​
9. Finance Operations Agent

Finance Operations
Banking operations with Plaid integration
Features: Account balances, transactions, transfers
APIs: Plaid API (external banking)
Use case: Finance teams, accounting, treasury

### Finance Operations

Banking operations with Plaid integration
Features: Account balances, transactions, transfers
APIs: Plaid API (external banking)
Use case: Finance teams, accounting, treasury

#### ​
10. SaaS Onboarding Assistant

SaaS Onboarding
User onboarding with product API integration
Features: Account creation, documentation search, usage tracking
APIs: Your SaaS API (external) + Lua Data (docs)
Use case: SaaS products, internal tools

### SaaS Onboarding

User onboarding with product API integration
Features: Account creation, documentation search, usage tracking
APIs: Your SaaS API (external) + Lua Data (docs)
Use case: SaaS products, internal tools

#### ​
11. Healthcare Patient Portal

Healthcare Portal
Patient services with EMR integration
Features: Appointments, medical records, prescriptions
APIs: EMR/FHIR API (external) + Lua Data (health info)
Use case: Healthcare providers, patient portals

### Healthcare Portal

Patient services with EMR integration
Features: Appointments, medical records, prescriptions
APIs: EMR/FHIR API (external) + Lua Data (health info)
Use case: Healthcare providers, patient portals

#### ​
12. Logistics & Shipping Tracker

Logistics Tracker
Multi-carrier package tracking
Features: Track packages (UPS, FedEx, USPS), rate comparison
APIs: UPS, FedEx, USPS APIs (all external)
Use case: Logistics, shipping, warehouse operations

### Logistics Tracker

Multi-carrier package tracking
Features: Track packages (UPS, FedEx, USPS), rate comparison
APIs: UPS, FedEx, USPS APIs (all external)
Use case: Logistics, shipping, warehouse operations

### ​
IoT & Edge Computing Agents

Control physical hardware and sensors on Raspberry Pi through natural language. All demos use a lightweight Flask Edge API running on the Pi.

#### ​
13. Smart Light / GPIO Control

Smart Light Control
Control GPIO relays and LEDs via chat
Features: Turn devices on/off, scheduled automation, safe GPIO control
Hardware: Raspberry Pi + relay module + gpiozero
Use case: Home automation, smart lighting, device control

### Smart Light Control

Control GPIO relays and LEDs via chat
Features: Turn devices on/off, scheduled automation, safe GPIO control
Hardware: Raspberry Pi + relay module + gpiozero
Use case: Home automation, smart lighting, device control

#### ​
14. Greenhouse Climate Monitor

Greenhouse Climate
Monitor temperature, humidity, and pressure with BME280
Features: Real-time readings, automated alerts, historical tracking
Hardware: Raspberry Pi + BME280 sensor (I²C)
Use case: Greenhouses, server rooms, environmental monitoring

### Greenhouse Climate

Monitor temperature, humidity, and pressure with BME280
Features: Real-time readings, automated alerts, historical tracking
Hardware: Raspberry Pi + BME280 sensor (I²C)
Use case: Greenhouses, server rooms, environmental monitoring

#### ​
15. Security Camera Snapshot

Security Camera
Capture photos on-demand with Pi Camera
Features: On-demand capture, scheduled snapshots, motion-triggered photos
Hardware: Raspberry Pi + Camera Module 3/HQ + rpicam-still
Use case: Security monitoring, time-lapse, remote observation

### Security Camera

Capture photos on-demand with Pi Camera
Features: On-demand capture, scheduled snapshots, motion-triggered photos
Hardware: Raspberry Pi + Camera Module 3/HQ + rpicam-still
Use case: Security monitoring, time-lapse, remote observation

#### ​
16. Door Access Control

Door Assistant
WhatsApp-controlled door locks for hotels and apartments
Features: Guest access verification, time-window control, audit logging, WhatsApp integration
Hardware: Raspberry Pi + relay + 12V electric strike/maglock
Use case: Hotels, apartments, coworking spaces, vacation rentals

### Door Assistant

WhatsApp-controlled door locks for hotels and apartments
Features: Guest access verification, time-window control, audit logging, WhatsApp integration
Hardware: Raspberry Pi + relay + 12V electric strike/maglock
Use case: Hotels, apartments, coworking spaces, vacation rentals

### ​
API Integration Breakdown

#### ​
External APIs Used

Demo	External APIs	Purpose
Customer Support	Zendesk	Ticket management
Real Estate	MLS	Property listings
HR Assistant	BambooHR	Employee data
Finance	Plaid	Banking operations
SaaS Onboarding	Your API	Product integration
Healthcare	EMR/FHIR	Medical records
Logistics	UPS/FedEx/USPS	Shipping tracking
Smart Light	Edge API (Flask)	GPIO relay control
Greenhouse	Edge API (Flask)	BME280 sensor readings
Camera	Edge API (Flask)	Photo capture (rpicam-still)
Door Assistant	Edge API (Flask)	GPIO relay + access control

#### ​
Lua Platform APIs Used

Demo	Platform APIs	Purpose
E-commerce	Products, Baskets, Orders	Shopping workflow
Customer Support	Data	Knowledge base search
Hotel Booking	Data	Reservations, rooms
Restaurant	Products, Data	Menu, orders
Real Estate	Data	Property cache, favorites
HR Assistant	Data	Policy search
SaaS Onboarding	Data	Documentation search
Healthcare	Data	Health information
Greenhouse	Data	Climate history tracking
Camera	Data	Photo metadata logging
Door Assistant	Data	Guest access control + audit logs

#### ​
Edge APIs Used

|| Demo | Edge Technology | Hardware | |------|-----------------|----------| | Smart Light | Flask + gpiozero | Raspberry Pi + relay module | | Greenhouse | Flask + BME280 library | Raspberry Pi + BME280 (I²C) | | Camera | Flask + rpicam-still | Raspberry Pi + Camera Module 3/HQ | | Door Assistant | Flask + gpiozero | Raspberry Pi + relay + electric strike |

### ​
Integration Patterns Demonstrated

Pure External
Pure Platform
Hybrid
Edge Computing
Finance, Logistics
100% external API integration
Plaid for banking
UPS/FedEx for shipping
Shows: Complete custom integration

### ​
Learning Paths by Feature

Choose demos based on what advanced features you want to learn:

🤖 Learn LuaAgent (ALL Demos)

🪝 Learn Webhooks

⏰ Learn Jobs & Automation

🔍 Learn PreProcessors

✨ Learn PostProcessors

🔌 Learn Edge Computing & IoT

### ​
Code Complexity Levels

⭐ Beginner (3 demos)

⭐⭐ Intermediate (8 demos)

⭐⭐⭐ Advanced (4 demos)

LuaAgent
Every demo shows:
Proper agent configuration
Persona best practices
Welcome message patterns
Skill organization
API Integration
You’ll see how to:
Call external APIs (Stripe, Zendesk, etc.)
Use Platform APIs (Products, Data, etc.)
Mix both approaches
Handle authentication
Advanced Features
Selected demos show:
Webhooks for external events
Jobs for scheduled tasks
PreProcessors for validation
PostProcessors for compliance
Production Patterns
Best practices:
Error handling
Input validation
Security patterns
Testing strategies

### LuaAgent

Every demo shows:
Proper agent configuration
Persona best practices
Welcome message patterns
Skill organization

### API Integration

You’ll see how to:
Call external APIs (Stripe, Zendesk, etc.)
Use Platform APIs (Products, Data, etc.)
Mix both approaches
Handle authentication

### Advanced Features

Selected demos show:
Webhooks for external events
Jobs for scheduled tasks
PreProcessors for validation
PostProcessors for compliance

### Production Patterns

Best practices:
Error handling
Input validation
Security patterns
Testing strategies

### ​
Quick Start with Demos

1

Choose a Demo

Pick one that matches your industry or use case
2

Copy the Code

All code is production-ready and copy-paste friendly
3

Set Environment Variables

Add required API keys to .env file
4

Test Locally

lua chat  # Primary testing
lua test  # Optional: Specific tools

5

Customize

Modify for your specific needs
6

Deploy

lua push && lua deploy

### ​
All Demos at a Glance

Demo	Type	External APIs	Platform APIs	Complexity
E-commerce	Customer	None	Products, Baskets, Orders	⭐
Support	Customer	Zendesk	Data	⭐⭐
Financial Onboarding	Customer	Stripe Identity	Data	⭐⭐⭐
Hotel	Customer	None	Data	⭐
Restaurant	Customer	None	Products, Data	⭐
Real Estate	Customer	MLS	Data	⭐⭐
HR	Internal	BambooHR	Data	⭐⭐
Finance Ops	Internal	Plaid	None	⭐⭐⭐
SaaS	Internal	Your API	Data	⭐⭐
Healthcare	Internal	EMR/FHIR	Data	⭐⭐⭐
Logistics	Internal	UPS/FedEx/USPS	None	⭐⭐⭐
Smart Light	IoT	Edge API (Flask)	None	⭐⭐
Greenhouse	IoT	Edge API (Flask)	Data	⭐⭐
Camera	IoT	Edge API (Flask)	Data	⭐⭐
Door Assistant	IoT	Edge API (Flask) + WhatsApp	Data	⭐⭐

### ​
Learn Concepts Through Demos

See Key Concepts in action within real-world demos:

Agent Concept
See in: ALL demos
Every demo shows LuaAgent configuration
Skills & Tools
See in: ALL demos
How to organize tools into skills
Webhooks
See in: E-commerce, Support, Financial
Real external event handling
Jobs
See in: HR, Finance, Support
Scheduled automation examples
PreProcessors
See in: Healthcare, Financial
Message validation and filtering
PostProcessors
See in: Healthcare, Financial, Support
Response formatting and disclaimers

### Agent Concept

See in: ALL demos
Every demo shows LuaAgent configuration

### Skills & Tools

See in: ALL demos
How to organize tools into skills

### Webhooks

See in: E-commerce, Support, Financial
Real external event handling

### Jobs

See in: HR, Finance, Support
Scheduled automation examples

### PreProcessors

See in: Healthcare, Financial
Message validation and filtering

### PostProcessors

See in: Healthcare, Financial, Support
Response formatting and disclaimers

### ​
Next Steps

Start with E-commerce
Easiest demo - Platform APIs only with LuaAgent
Try Customer Support
Comprehensive demo with webhooks + jobs
Explore Key Concepts
Learn lua-cli concepts before diving into demos
Quick Start Guide
Set up your development environment
API Reference
Complete API documentation
Build Your Own
Follow the first skill tutorial

### Start with E-commerce

Easiest demo - Platform APIs only with LuaAgent

### Try Customer Support

Comprehensive demo with webhooks + jobs

### Explore Key Concepts

Learn lua-cli concepts before diving into demos

### Quick Start Guide

Set up your development environment

### API Reference

Complete API documentation

### Build Your Own

Follow the first skill tutorial
