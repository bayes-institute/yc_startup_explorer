# Slack Integration - Cyberdesk Docs

**URL:** https://docs.cyberdesk.io/webhooks/slack-integration
**Description:** Get notified in Slack when your runs complete

---

### On this page

Overview
Setup
You’re done!

## Slack Integration

### ​
Overview

Cyberdesk has a native integration with Slack. When enabled, you’ll receive Slack messages whenever a run completes, showing:

Run status (success, error, or cancelled)
Date and time information
A direct link to the run in the Cyberdesk dashboard
Key run details

This is a great way to stay informed about your automation runs without constantly checking the dashboard.

### ​
Setup

Prerequisite: You must first enable webhooks for your organization. See the Webhooks Quickstart to get started.

1

Open the Webhooks tab

Go to the Webhooks tab in the Cyberdesk dashboard.
2

Add a new endpoint

Click ”+ Add Endpoint” to create a new webhook endpoint.
3

Select Slack as the destination

In the “New Endpoint” page, click the “Webhook” dropdown (with a down chevron) and select “Slack”.
4

Connect to Slack

Click “Connect to Slack”. This will redirect you to Slack where you can select which Slack workspace and channel you’d like to receive messages. Once you’re done, click “Allow”, and you’ll be brought back to Cyberdesk.
5

Customize the transformation (optional)

You can edit the transformation code to customize how messages appear in Slack. The transformation has access to all fields in the run (webhook.payload.run), so you can:
Filter to only send messages for certain statuses (e.g., skip cancelled runs)
Customize the message format
Include specific fields from input_values or output_data
The transformation supports Slack Block Kit syntax, giving you full control over message formatting with headers, sections, buttons, and more.

Customize with AI

Example transformation code

Example: Only notify on errors

6

Create the integration

Click “Create” to complete the configuration.

### ​
You’re done!

You will now receive Slack messages whenever a run completes. The messages include a direct link to view the full run details in the Cyberdesk dashboard.

You can create multiple Slack integrations pointing to different channels — for example, one channel for production runs and another for development.
