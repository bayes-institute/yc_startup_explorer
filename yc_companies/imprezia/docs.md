# SDK Documentation | Imprezia

**URL:** https://demo.imprezia.ai/docs
**Description:** Comprehensive documentation for the Imprezia SDK - monetize your AI chatbot responses with inline ads and UI cards.

---

## SDK Documentation

##### On this page

Choose Your PlatformAI Agent Integration PromptGetting StartedPrerequisitesInstallationQuick StartConfigurationServer-Side ProxyMonetization MethodsReact ComponentsTheme SupportTypeScript TypesExternal Resources

##### ON THIS PAGE

Choose Your Platform
AI Agent Integration Prompt
Getting Started
Prerequisites
Installation
Quick Start
Configuration
Server-Side Proxy
Monetization Methods
React Components
Theme Support
TypeScript Types
External Resources

### Choose Your Platform

### AI Agent Integration Prompt

### Getting Started

#### Prerequisites

Before installing the SDK, you need two credentials:

CREDENTIAL	PURPOSE	HOW TO OBTAIN
GITHUB_PKG_TOKEN	Install the SDK from GitHub Packages	Retrieve from the Advertiser Dashboard
IMPREZIA_API_KEY	Authenticate SDK calls to the Imprezia backend	Retrieve from the Advertiser Dashboard

#### Installation

The SDK is published as a private package on GitHub Packages under the @adimpress scope.

1. Configure npm registry

Create or update .npmrc in your project root:

.npmrc
BASH
Copy
@adimpress:registry=https://npm.pkg.github.com
//npm.pkg.github.com/:_authToken=${GITHUB_PKG_TOKEN}

2. Set the environment variable

BASH
Copy
export GITHUB_PKG_TOKEN=ghp_your_token_here

3. Install the package

BASH
Copy
npm install @adimpress/imprezia-sdk
Private Package

This package is hosted on a private GitHub Packages feed. You will need access to install it. Contact Imprezia if you need access or are having issues.

Peer Dependencies

The SDK requires React >= 16.8.0 as a peer dependency and a bundler that handles CSS imports (webpack, Vite, Next.js, etc.).

#### Quick Start

Here's a minimal example to get monetization working. The SDK automatically targets the correct environment (sandbox or production) based on the API key prefix.

Initialize and monetize
TYPESCRIPT
Copy
import Imprezia from '@adimpress/imprezia-sdk';

// Initialize the SDK (do this once at app startup)
Imprezia.init({
  apiKey: process.env.IMPREZIA_API_KEY,
});

// Monetize an AI response
const result = await Imprezia.monetize({
  request: userMessage,
  response: aiResponse,
});

// Render with React components
 <MonetizedContentWithCards response={result} />

### Configuration

#### Server-Side Proxy (Recommended for Production)

Run a small pass-through endpoint on your own backend that injects the API key and forwards to Imprezia, then point the SDK at it with the endpoint option. The SDK keeps running in the browser, so ad rendering, impression tracking, and click tracking all continue to work unchanged — the proxy is transparent.

1. Add a proxy endpoint to your server

Any Node server works (Express, Fastify, Next.js route handlers, etc.). The key is read from a server-only environment variable and never sent to the client. Forward X-SDK-Version from the incoming request and pass the browser's User-Agent as X-Forwarded-User-Agent so the backend still sees the real SDK version and end-user device through the proxy:

server.ts — keeps the API key server-side
TYPESCRIPT
Copy
import express from 'express';

const app = express();

// Catch-all forwarder mounted at /imprezia/*
app.use('/imprezia', express.json(), async (req, res) => {
  const upstream = 'https://api.imprezia.ai' + req.url; // e.g. /v1/monetize/append
  const upstreamRes = await fetch(upstream, {
    method: req.method,
    headers: {
      'Content-Type': 'application/json',
      'X-API-Key': process.env.IMPREZIA_API_KEY,             // injected here — never sent to the browser
      'X-SDK-Platform': 'node',                              // marks this as a server-side call
      'X-SDK-Version': req.get('X-SDK-Version') ?? '',       // forward the browser SDK's version
      'X-Forwarded-User-Agent': req.get('User-Agent') ?? '', // preserve the real end-user's browser
    },
    body: req.method === 'GET' ? undefined : JSON.stringify(req.body),
  });

  res
    .status(upstreamRes.status)
    .set('Content-Type', upstreamRes.headers.get('content-type') ?? 'application/json')
    .send(await upstreamRes.text());
});

2. Point the SDK at your proxy

Set endpoint (and impressionEndpoint) to your proxy. Because the proxy injects the real key, the apiKey passed to the SDK is just a non-secret placeholder:

Initialize against the proxy
TYPESCRIPT
Copy
import Imprezia from '@adimpress/imprezia-sdk';

Imprezia.init({
  // The real key lives in your proxy's environment, not here.
  apiKey: 'proxy',
  endpoint: 'https://app.yoursite.com/imprezia',
  impressionEndpoint: 'https://app.yoursite.com/imprezia/v1/events/sdk-impression',
});
Tracking is preserved

Because the SDK still renders in the browser, impression and click tracking work exactly as they do without a proxy. Just be sure to set impressionEndpoint alongside endpoint so impression beacons route through your proxy too.

### Monetization Methods

##### UI Card Formats

#### Exclusive Tokyo Flight Deals

### React Components

### Theme Support

#### CSS Variables

The SDK's theme stylesheets are loaded automatically when you import the SDK (your bundler must handle CSS imports). All visual properties can be overridden via CSS custom properties prefixed with --imprezia-.

Ad Card Variables

VARIABLE	LIGHT DEFAULT	DARK DEFAULT
--imprezia-ad-card-background-color	#f8f9fa	#1e293b
--imprezia-ad-card-border-color	#e1e8ed	#334155
--imprezia-ad-card-title-text-color	#1a1a1a	#f1f5f9
--imprezia-ad-card-description-text-color	#4a5568	#cbd5e1
--imprezia-ad-card-brand-text-color	#718096	#94a3b8
--imprezia-cta-button-background-color	#3182ce	#3b82f6
--imprezia-ad-card-cta-button-text-color	#ffffff	#ffffff
--imprezia-cta-link-color	#3182ce	#60a5fa

Response Container Variables

VARIABLE	LIGHT DEFAULT	DARK DEFAULT
--imprezia-response-container-background-color	#ffffff	rgba(255,255,255,0.05)
--imprezia-response-container-border-color	#e5e7eb	transparent
--imprezia-response-container-text-color	#111827	#ffffff
--imprezia-response-container-border-radius	1rem	1rem
--imprezia-response-container-padding	0.75rem 1rem	0.75rem 1rem

To apply dark mode, either pass theme="dark" to components (which adds the imprezia-dark class to the wrapper), or set data-theme="dark" / add the imprezia-dark class on a parent element.

Custom Theme Override Example
TYPESCRIPT
Copy
:root {
  --imprezia-ad-card-background-color: #fefefe;
  --imprezia-cta-button-background-color: #e63946;
}

[data-theme="dark"],
.imprezia-dark {
  --imprezia-ad-card-background-color: #2d2d2d;
  --imprezia-cta-button-background-color: #ff6b6b;
}

### TypeScript Types

### External Resources
