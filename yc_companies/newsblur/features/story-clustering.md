# Story Clustering - NewsBlur

**URL:** https://www.newsblur.com/features/story-clustering
**Description:** When multiple feeds cover the same story, NewsBlur groups them together so you only see it once. Semantic duplicate detection catches similar headlines automatically.

---

## Story Clustering

When multiple feeds cover the same story, NewsBlur groups them together so you only see it once.

### How it works

When a feed updates, NewsBlur checks for duplicate stories across all your subscriptions
Title matching catches exact and fuzzy duplicates using significant-word overlap
Semantic matching uses Elasticsearch to find stories about the same topic with different headlines
Duplicates fold underneath the highest-scoring version in your river view
Click any source to read that version instead, or mark all duplicates as read at once

#### How does clustering detect duplicate stories?

Two layers work together. Title matching normalizes headlines and groups exact and fuzzy matches. Semantic matching sends titles to Elasticsearch's more_like_this query to catch stories about the same event written with completely different headlines.

#### Can I automatically mark duplicates as read?

Yes. Enable "Mark all as read" in the feed options popover under Story Clustering, or in Manage > Preferences > Stories. When you read the representative story, all other stories in the cluster are marked as read.

#### Can I turn clustering off?

Yes. Toggle "Keep stories separate" in the feed options popover or in Preferences. Every story will appear individually as before.

#### What plan do I need?

All users see clustered stories on popular feeds. Premium Archive subscribers ($99/year) get full control: toggle clustering on or off, choose display styles, and automatically mark duplicates as read.

### Explore more features

Intelligence Training
Train by author, tag, title, and full text
Ask AI & Daily Briefing
AI-powered story analysis and daily summaries
Web Feeds
Follow any website, even without RSS
Email Newsletters
Read newsletters in your news reader
Full-Text Search
Search across all your subscriptions
Story Archive
Every story kept and searchable forever
Saved Stories & Tags
Save stories and organize with custom tags
Native Apps
First-class iOS & Android apps, not wrappers
MCP Server
Connect AI agents to your feeds and stories
CLI Tool
Manage feeds and stories from your terminal
Story Clustering
Group duplicate stories across your feeds
IFTTT & Zapier
Automate workflows with hundreds of services
