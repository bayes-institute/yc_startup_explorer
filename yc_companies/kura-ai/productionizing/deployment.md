# Deployment - Kura AI

**URL:** https://docs.trykura.com/productionizing/deployment
**Description:** Learn how to deploy your agent to production

---

### On this page

Deploying Your Agent
Productionizing Your Agent
Using Your Deployed Agent

## Deployment

## ​
Deploying Your Agent

Deploying your agent to production is a straightforward process that can be completed with a single click.

### ​
Productionizing Your Agent

Navigate to your agent in the builder
Click the “Deploy” button in the top right corner
Your agent will be moved to production and you’ll be provided both synchronous and asynchronous API endpoints to call your agent

### ​
Using Your Deployed Agent

Once deployed, you can invoke your agent using a simple CURL command:

curl -X POST https://backend.trykura.com/run_agent \
-H "Content-Type: application/json" \
-d '{
  "agent_id": "fe1593dcf7c64ef1acac576a4909b71a",
  "parameters": {param_0: "value_0", param_1: "value_1", ...},
  "api_key": "YOUR_API_KEY"
}'

See the API documentation on all the APIs available to you.
