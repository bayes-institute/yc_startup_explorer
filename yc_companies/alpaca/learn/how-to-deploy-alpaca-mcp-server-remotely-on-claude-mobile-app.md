# Deploy Alpaca’s MCP Server Remotely on Claude Mobile

**URL:** https://alpaca.markets/learn/how-to-deploy-alpaca-mcp-server-remotely-on-claude-mobile-app
**Description:** Learn how to deploy Alpaca’s MCP Server remotely with Docker and Render. Connect to Claude Mobile to trade and analyze markets using AI.

---

## How to Deploy Alpaca’s MCP Server Remotely On Claude Mobile App

Satoshi Ido
Nov 20, 2025
9 min read
Trading API
Apps & Programming
MCP Server
Python
Stocks
AI

### Prerequisites

To use Alpaca’s MCP Server remotely, make sure you have the following tools ready:

An Alpaca Account
Alpaca API keys (with paper or live trading access optional)
To find your Alpaca API keys, please check our “How to Get Alpaca’s Trading API Key and Start Connect” or “How to Start Paper Trading with Alpaca”
Python with version 3.10 or higher
Docker account
GitHub account
uv (Install using the official guide)
AI tool (MCP Client) with a paid subscription is preferred - We use Claude with “pro plan” as an example
Terminal (macOS/Linux) | Command Prompt or PowerShell (Windows)
Any cloud service such as AWS, Azure, GCP - We use Render as an example

### How Remote Alpaca’s MCP Server Helps Traders with AI

With a self-hosted remote version of Alpaca’s MCP Server, you can bring Alpaca’s Trading API directly into your favorite AI interface and streamline essential parts of your trading workflow through natural language or code. Some examples of what you can do include:

Asking AI to pull your Alpaca trading account details, portfolio positions, unrealized P and L, market data, and company news
Analyzing market trends, earnings highlights, and price movements with AI assisted reasoning
Building and refining trading algorithms in a single, connected workflow
Automating repetitive tasks using an AI powered Command Line Interface (e.g. Claude Code, Gemini CLI)
Placing trades through natural language or programmatically using Alpaca’s Trading API

This video is for informational and educational purposes only.

### Overview of Setting Up

Here’s a quick overview of how to set up a remote Alpaca’s MCP Server, connect it to the Claude mobile app, and bring AI into your trading workflow.

Install Alpaca’s MCP Server locally, then build and push a Docker image
Deploy the Alpaca’s MCP Server remotely using a cloud service
Connect it to Claude AI to execute trades through natural language

We will cover each step in more detail below.

### Step 1: How to Install Alpaca’s MCP Server and Build and Push a Docker Image

Let’s walk through setting up Alpaca’s MCP Server. First, we’ll install it locally and then build a Docker image.

Docker is a tool that lets you package an application and everything it needs to run into one portable environment.

What is a Docker image?

A Docker image is that packaged environment. It is a ready-to-use snapshot of the app and its setup, which you can use to quickly create running instances called containers.

#### Step 1-1. Install the Alpaca’s MCP Server

Start by installing Alpaca’s MCP Server on your local machine. Open Terminal (macOS/Linux) or Command Prompt/PowerShell (Windows), then enter the following commands:

git clone https://github.com/alpacahq/alpaca-mcp-server.git
cd alpaca-mcp-server

#### Step 1-2. Login to Docker and Containerize to Push

Before proceeding, install Docker (or Docker desktop for a GUI). After installation, run the following command to verify Docker is installed on your computer:

docker version
docker info

Then, log in to Docker Hub through CLI. You’ll be prompted for your Docker Hub username and password. This is required for pushing Docker images to Docker hub later.

What is a Docker hub?

Docker Hub repositories allow you to have container images connected with other services like a cloud service. Docker images are pushed to Docker Hub through the docker push command.

### Step 2: How to Deploy Remote Alpaca’s MCP Server Using Render: Cloud Application Platform

Now that we’ve pushed the Docker image (containerized Alpaca’s MCP server) to Docker Hub, we can host it as a web service using a cloud application platform such as Render. You can use any cloud platform you prefer, but for this tutorial, we’ll use Render because of its simplicity.

At Render’s dashboard, create a new project

And then, Click “Create new service.”

Select “Web Service” to start the service.

### Step 3: How to Connect Claude AI and Trade with English on Mobile

Now that you’ve remotely “self-hosted” Alpaca’s MCP Server, we can connect it as a remote MCP server.

#### Step 3-1. Connect Remote Alpaca’s MCP Server with Claude Webpage

You need to add it as a custom connector on the Claude webpage to use the MCP server in the Claude mobile app. Enter your preferred MCP Server name (for example, Alpaca’s MCP Server) and use https://your-predefined-app-name-version_tag.onrender.com/mcp as the Remote MCP Server URL (making sure it ends with mcp).

Now, you should be able to see Alpaca’s MCP server connected with Claude's website.

#### Step 3-2. Use Alpaca’s MCP Server on Claude Mobile App

Now that we connect it with the Claude system, we can open up Claude mobile and check.

Open the Claude mobile app. On the chat screen, tap the plus (+) icon next to the message box to open additional options.

In the menu that appears, scroll and tap Manage Connectors to view all available and custom connectors.

In the Connectors list, look for Alpaca’s MCP Server under Custom Connectors. Tap it to enable and start using it within your Claude’s mobile app.

After confirming Alpaca’s MCP server connected with the Claude app, you can enjoy the power of AI on trading with the Alpaca’s Trading API.

### Security Considerations for Remote MCP Deployment

Running an MCP server remotely introduces a few important security considerations. Many early stage examples such as FastMCP are designed for local testing and may not include authentication or encrypted communication by default.

When a server is publicly accessible, it is possible for external requests to reach it. If the server handles sensitive information such as Alpaca Trading API keys, this can create a risk of unauthorized access or unintended tool execution.

To reduce these risks, a secure deployment should include HTTPS or TLS for encrypted communication and a reliable token based authentication method. Taking these steps helps protect your credentials and ensures that only trusted clients can interact with your MCP server.

### Conclusion

With “self-hosted” remote Alpaca's MCP server and AI interface, we can put your idea into working trading action quickly, powered by Alpaca’s Trading API. Want to try it yourself? Explore the GitHub repository to get started.

If you're new to Alpaca, sign up on our website and embark on your own trading journey!

As we put these concepts into practice, feel free to share your feedback and experiences on our forum, Slack community, or subreddit! For those looking to algorithmic trading with Alpaca’s Trading API, here are some additional resources:

Alpaca-py SDKs Documentation
Sign up for an Alpaca's Trading API account
How to Connect to Alpaca's Trading API
How to Start Paper Trading with Alpaca's Trading API
How to Build an MCP-Based Trading Workflow with Claude and Google Sheets
Vibe Coding: How to Build Options Trading Algorithms with Alpaca’s MCP Server & Cursor AI
API Reference Documentation: About Trading API
Alpaca’s MCP Server YouTube Playlist

Alpaca’s MCP Server FAQ
What is Alpaca’s MCP Server?

Alpaca’s MCP Server lets traders connect AI chat apps, AI CLIs, or IDEs to Alpaca’s Trading API so they can research markets, analyze data with AI, and place trades using natural language instead of code.

How does Alpaca’s MCP Server work?

The server translates an AI prompt into structured API requests and sends them to Alpaca’s Trading API. It then formats the responses so the AI tool can clearly display market data, portfolio details, and order results.

What do I need to use Alpaca’s MCP Server?

To get started, you need:

Python 3.10 or higher
The uv package manager
Alpaca's Trading API keys
An MCP compatible client such as an AI chat app, AI CLI, or IDE

You can find setup instructions in the Alpaca's MCP Server GitHub repository: https://github.com/alpacahq/alpaca-mcp-server.

### Alpaca’s MCP Server FAQ

What is Alpaca’s MCP Server?

Alpaca’s MCP Server lets traders connect AI chat apps, AI CLIs, or IDEs to Alpaca’s Trading API so they can research markets, analyze data with AI, and place trades using natural language instead of code.

How does Alpaca’s MCP Server work?

The server translates an AI prompt into structured API requests and sends them to Alpaca’s Trading API. It then formats the responses so the AI tool can clearly display market data, portfolio details, and order results.

What do I need to use Alpaca’s MCP Server?

To get started, you need:

Python 3.10 or higher
The uv package manager
Alpaca's Trading API keys
An MCP compatible client such as an AI chat app, AI CLI, or IDE

You can find setup instructions in the Alpaca's MCP Server GitHub repository: https://github.com/alpacahq/alpaca-mcp-server.

#### What is Alpaca’s MCP Server?

Alpaca’s MCP Server lets traders connect AI chat apps, AI CLIs, or IDEs to Alpaca’s Trading API so they can research markets, analyze data with AI, and place trades using natural language instead of code.

#### How does Alpaca’s MCP Server work?

The server translates an AI prompt into structured API requests and sends them to Alpaca’s Trading API. It then formats the responses so the AI tool can clearly display market data, portfolio details, and order results.

#### What do I need to use Alpaca’s MCP Server?

To get started, you need:

Python 3.10 or higher
The uv package manager
Alpaca's Trading API keys
An MCP compatible client such as an AI chat app, AI CLI, or IDE

You can find setup instructions in the Alpaca's MCP Server GitHub repository: https://github.com/alpacahq/alpaca-mcp-server.

### Jump to Section

Prerequisites
How Remote Alpaca’s MCP Server Helps Traders with AI
Overview of Setting Up
Step 1: How to Install Alpaca’s MCP Server and Build and Push a Docker Image
Step 2: How to Deploy Remote Alpaca’s MCP Server Using Render: Cloud Application Platform
Step 3: How to Connect Claude AI and Trade with English on Mobile
Security Considerations for Remote MCP Deployment
Conclusion

### Develop, test and execute your algo trading

### Related Tags:

Apps & Programming
MCP Server
Python
Stocks
AI
