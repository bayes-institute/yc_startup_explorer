# Slack - Kaizen

**URL:** https://docs.kaizenautomation.com/integrations/slack
**Description:** Connect Kaizen to Slack to trigger agent tasks directly from your workspace.

---

### On this page

Overview
Prerequisites
Setup
Usage
Mentioning @Kaizen
Sending files
Thread conversations

## Slack

### ​
Overview

The Slack integration lets your team interact with Kaizen agents without leaving Slack. Mention @Kaizen in any channel or thread to start an agent session. The agent responds in-thread with results and a link to the full session in the Kaizen web app.

Trigger agent tasks by mentioning @Kaizen in any message
Send files and images as context for the agent
Continue conversations in-thread to provide follow-up instructions

### ​
Prerequisites

A Kaizen account with an organization
Slack workspace admin permissions (to approve the app install)

### ​
Setup

1

Open Apps

Navigate to Apps in the Kaizen dashboard.
2

Add a new app

Click Add App and select Slack from the list.
3

Enter a display label

Give the app a name (e.g. “Production Slack”) so your team can identify it.
4

Authorize in Slack

Click Connect via Slack. An OAuth popup opens — review the requested permissions and authorize Kaizen in your Slack workspace.
5

Confirm the app

Once authorized, the app status shows as Active in the dashboard.

### ​
Usage

#### ​
Mentioning @Kaizen

Invite the Kaizen bot to the channel you want to use it in.
Tag @Kaizen in a message with your request.
Kaizen creates a thread and responds with a link to the live session.

#### ​
Sending files

Attach files or images to your message when mentioning @Kaizen. Files are downloaded and made available to the agent during execution.

Individual files must be under 20 MB.

#### ​
Thread conversations

Reply in a Kaizen thread and tag @Kaizen to send follow-up messages. You must mention @Kaizen in every reply — the agent only processes messages it is explicitly tagged in. The agent continues within the same session context, so you can refine your request or provide additional information without starting over.
