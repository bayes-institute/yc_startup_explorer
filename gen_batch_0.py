import json

# Load corpus
with open('outputs/market_cartography/corpus/consumer_services.json', encoding='utf-8') as f:
    corpus = json.load(f)

batch = corpus[0:80]

# Comprehensive classification mapping
classif = {
    '1000memories': ('Visual Content & Media Sharing', 'Photo Sharing, Archival & Printing', 0.90, None, 'Memorial photo organization and family tree creation aligns with photo archival services.'),
    '9gag': ('Social Networks & Community Platforms', 'Open & Public Communities', 0.95, 'Entertainment, Gaming & Creator Economy > Creator Monetization & Social Commerce', 'Global cross-platform entertainment community with public content feeds and voting.'),
    'afterfive': ('Dating, Relationships & Social Discovery', 'Friendship & In-Person Social Connection', 0.85, None, 'Offline events facilitating platonic friendships among younger demographics.'),
    'agape': ('Dating, Relationships & Social Discovery', 'Relationship Coaching & Couple Tools', 0.88, None, 'Daily conversation prompts for maintaining relationships between partners or friends.'),
    'allo': ('Social Networks & Community Platforms', 'Private & Small-Group Networks', 0.85, 'Dating, Relationships & Social Discovery > Friendship & In-Person Social Connection', 'Family-focused neighborhood networks for local support and connection.'),
    'anywhere-fm': ('Visual Content & Media Sharing', 'Music & Audio Platforms', 0.82, None, 'Cloud music player with social discovery features enabling friend-based music sharing.'),
    'argo': ('Entertainment, Gaming & Creator Economy', 'Creator Monetization & Social Commerce', 0.80, None, 'Platform enabling creators and brands to monetize video content and engage communities.'),
    'ark': ('Social Networks & Community Platforms', 'Social Discovery & Aggregation', 0.85, None, 'People search engine indexing social network profiles for discovery and connection.'),
    'arketa': ('Health, Fitness & Wellness', 'Fitness & Wellness Professional Platforms', 0.90, None, 'B2B2C platform for fitness businesses to manage classes, video, and monetize services.'),
    'assorted-bits': ('Professional Networks, Commerce & Lifestyle', 'Personal Productivity & Organization Tools', 0.65, 'Social Networks & Community Platforms > Private & Small-Group Networks', 'Mobile calendar for social events; borderline between social and productivity.'),
    'audobox': ('Messaging & Real-Time Communication', 'Consumer Messaging Apps', 0.50, None, 'In-app feedback tool; weak fit for consumer services, likely B2B misclassified.'),
    'basement': ('Social Networks & Community Platforms', 'Private & Small-Group Networks', 0.88, None, 'Private social network explicitly designed for close friends only.'),
    'beeper': ('Messaging & Real-Time Communication', 'Consumer Messaging Apps', 0.90, None, 'Unified messaging platform aggregating 15+ chat networks for consumer use.'),
    'bellabeat': ('Health, Fitness & Wellness', 'Fitness Tracking & Performance Coaching', 0.92, None, 'Tech-powered wellness wearables and subscription tracking fitness for women.'),
    'betterhalf': ('Dating, Relationships & Social Discovery', 'Niche & Identity-Based Dating', 0.90, None, 'Marriage matchmaking app targeting urban Indians; identity-specific dating.'),
    'bird': ('Messaging & Real-Time Communication', 'Business Messaging & Engagement Platforms', 0.92, None, 'B2B omnichannel communications for business-customer messaging across channels.'),
    'blok': ('Health, Fitness & Wellness', 'Fitness & Wellness Professional Platforms', 0.88, None, 'Platform enabling fitness professionals to teach live classes and monetize content.'),
    'boostly': ('Professional Networks, Commerce & Lifestyle', 'Local Commerce, Hospitality Tech & Lifestyle Services', 0.82, None, 'Growth platform for restaurants combining SEO, ads, SMS, and reputation management.'),
    'bump': ('Visual Content & Media Sharing', 'Photo Sharing, Archival & Printing', 0.85, None, 'Mobile photo sharing via phone-bumping; evolved into Google Photos.'),
    'cabal': ('Professional Networks, Commerce & Lifestyle', 'Professional Networking, Career Development & Events', 0.80, None, 'Private workspace for founders to collaborate with investors and advisors.'),
    'cafe': ('Professional Networks, Commerce & Lifestyle', 'Professional Networking, Career Development & Events', 0.75, 'Social Networks & Community Platforms > Private & Small-Group Networks', 'Workplace engagement hub for discovering people and organizing events.'),
    'cajal-technologies': ('Professional Networks, Commerce & Lifestyle', 'Personal Productivity & Organization Tools', 0.50, None, 'AI verification system for science; weak fit for consumer services.'),
    'chatfuel': ('Messaging & Real-Time Communication', 'Business Messaging & Engagement Platforms', 0.90, None, 'Platform for building chatbots on Facebook Messenger for marketing and support.'),
    'chillabit': ('Social Networks & Community Platforms', 'Open & Public Communities', 0.82, None, 'Feed-based platform for students sharing thoughts, stories, and funny content.'),
    'choppy': ('Professional Networks, Commerce & Lifestyle', 'Food, Beverage & Consumer Lifestyle Products', 0.88, 'Health, Fitness & Wellness > Nutrition, Diet & Habit Management', 'Keto-friendly plant-protein food with health positioning.'),
    'chutney-inc': ('Social Networks & Community Platforms', 'Open & Public Communities', 0.65, None, 'Anonymous avatar-based social network aligns with anonymous community platforms.'),
    'clover': ('Professional Networks, Commerce & Lifestyle', 'Personal Productivity & Organization Tools', 0.85, None, 'Creative notebook for brainstorming and task management targeting creatives.'),
    'comradery': ('Social Networks & Community Platforms', 'Private & Small-Group Networks', 0.82, None, 'Customizable community platform for companies and communities.'),
    'convore': ('Messaging & Real-Time Communication', 'Consumer Messaging Apps', 0.78, 'Social Networks & Community Platforms > Open & Public Communities', 'Group communication with real-time chat and public/private groups.'),
    'couple': ('Dating, Relationships & Social Discovery', 'Relationship Coaching & Couple Tools', 0.90, None, 'App creating private timeline for couples to share messages and maintain connection.'),
    'dailybooth': ('Visual Content & Media Sharing', 'Photo Sharing, Archival & Printing', 0.88, 'Social Networks & Community Platforms > Open & Public Communities', 'Photo and status sharing platform enabling users to follow friends in real time.'),
    'datarank': ('Professional Networks, Commerce & Lifestyle', 'Social Analytics & Brand Intelligence', 0.90, None, 'B2B social analytics platform for brands to gather insights and monitor conversation.'),
    'dating-ring': ('Dating, Relationships & Social Discovery', 'Mainstream & Group Dating', 0.92, None, 'Matchmaker-curated group dates; direct dating facilitation service.'),
    'deluux': ('Social Networks & Community Platforms', 'Open & Public Communities', 0.60, None, 'Distributed social network; pre-launch with limited information.'),
    'disqus': ('Social Networks & Community Platforms', 'Open & Public Communities', 0.92, None, 'Comment network enabling discussions across millions of websites.'),
    'dittofeed': ('Messaging & Real-Time Communication', 'Business Messaging & Engagement Platforms', 0.90, None, 'Open-source customer engagement automating messages across email, SMS, WhatsApp.'),
    'divvyshot': ('Visual Content & Media Sharing', 'Photo Sharing, Archival & Printing', 0.88, None, 'Full-resolution photo sharing platform for sharing with friends.'),
    'ebrandvalue': ('Professional Networks, Commerce & Lifestyle', 'Social Analytics & Brand Intelligence', 0.85, None, 'BI platform using social data to forecast sales and competitive intelligence.'),
    'elpha': ('Social Networks & Community Platforms', 'Identity & Interest Communities', 0.88, 'Professional Networks, Commerce & Lifestyle > Professional Networking, Career Development & Events', 'Professional network for women combining career development and friendship.'),
    'emailio': ('Health, Fitness & Wellness', 'Focus, Flow & Productivity Wellness', 0.55, 'Messaging & Real-Time Communication > Consumer Messaging Apps', 'Email built for wellness; positioning unclear but wellness-focused.'),
    'etacts': ('Professional Networks, Commerce & Lifestyle', 'Personal Productivity & Organization Tools', 0.80, None, 'Relationship management tool helping maintain connections with context reminders.'),
    'everyme': ('Social Networks & Community Platforms', 'Private & Small-Group Networks', 0.92, None, 'Private social network with intimate Circles for secure sharing among trusted groups.'),
    'fabric': ('Professional Networks, Commerce & Lifestyle', 'Personal Productivity & Organization Tools', 0.75, 'Social Networks & Community Platforms > Private & Small-Group Networks', 'Location-based journal cataloging experiences; hybrid personal and social.'),
    'fam': ('Messaging & Real-Time Communication', 'Consumer Messaging Apps', 0.82, 'Social Networks & Community Platforms > Private & Small-Group Networks', 'Group video calling social network for connecting with friends.'),
    'familyleaf': ('Social Networks & Community Platforms', 'Private & Small-Group Networks', 0.90, None, 'Private family network for sharing photos, updates, and staying connected.'),
    'fanchatter': ('Entertainment, Gaming & Creator Economy', 'Creator Monetization & Social Commerce', 0.80, None, 'Platform aggregating and amplifying fan-generated content for brands.'),
    'fibo': ('Messaging & Real-Time Communication', 'Business Messaging & Engagement Platforms', 0.70, None, 'SaaS calendar and messaging for SMBs; weak consumer fit.'),
    'fitfu': ('Health, Fitness & Wellness', 'Fitness Tracking & Performance Coaching', 0.88, None, 'Gamified fitness app tracking motion and enabling social competition.'),
    'fithub': ('Health, Fitness & Wellness', 'Fitness Tracking & Performance Coaching', 0.70, None, 'Fitness tracking service; minimal information.'),
    'fitia': ('Health, Fitness & Wellness', 'Nutrition, Diet & Habit Management', 0.90, None, 'AI meal planning and calorie counter with personalized recommendations.'),
    'flow-club': ('Health, Fitness & Wellness', 'Focus, Flow & Productivity Wellness', 0.92, None, 'Virtual co-working community with high-intensity productivity sprints.'),
    'fogbender': ('Messaging & Real-Time Communication', 'Business Messaging & Engagement Platforms', 0.82, None, 'B2B customer support tool combining messaging with Slack.'),
    'fridge': ('Social Networks & Community Platforms', 'Private & Small-Group Networks', 0.85, None, 'Lightweight platform for creating disposable social networks for groups.'),
    'function-of-beauty': ('Beauty & Personal Grooming', 'DTC Beauty, Haircare & Personal Care Products', 0.95, None, 'Customized DTC beauty brand offering personalized hair care and products.'),
    'glimpse': ('Messaging & Real-Time Communication', 'Consumer Messaging Apps', 0.75, 'Social Networks & Community Platforms > Open & Public Communities', 'Social video chat platform enabling group conversations with games.'),
    'glitzi': ('Beauty & Personal Grooming', 'On-Demand Grooming & Beauty Services', 0.90, None, 'At-home spa and beauty services marketplace for Latin America.'),
    'global-belly': ('Entertainment, Gaming & Creator Economy', 'Creator Monetization & Social Commerce', 0.88, None, 'Social commerce platform enabling creators to add shoppable products to content.'),
    'glowing-io': ('Messaging & Real-Time Communication', 'Business Messaging & Engagement Platforms', 0.88, None, 'Unified enterprise messaging for brands to communicate with customers.'),
    'groupahead': ('Social Networks & Community Platforms', 'Private & Small-Group Networks', 0.82, None, 'Mobile app enabling groups to create dedicated communications.'),
    'grouper': ('Dating, Relationships & Social Discovery', 'Mainstream & Group Dating', 0.92, None, 'Social club organizing group drinks between friend groups for dating.'),
    'guilded': ('Entertainment, Gaming & Creator Economy', 'Live Streaming & Gaming Communities', 0.92, 'Messaging & Real-Time Communication > Consumer Messaging Apps', 'Gaming community chat with calendars and forums for gamers.'),
    'habit-labs': ('Health, Fitness & Wellness', 'Nutrition, Diet & Habit Management', 0.85, None, 'Behavioral change platform enabling social accountability for health goals.'),
    'her': ('Dating, Relationships & Social Discovery', 'Niche & Identity-Based Dating', 0.95, 'Social Networks & Community Platforms > Identity & Interest Communities', 'LGBTQ+ dating app with integrated community and events.'),
    'hera': ('Professional Networks, Commerce & Lifestyle', 'Personal Productivity & Organization Tools', 0.80, None, 'Calendar app optimized for virtual meeting lifecycle management.'),
    'here': ('Social Networks & Community Platforms', 'Private & Small-Group Networks', 0.80, 'Messaging & Real-Time Communication > Consumer Messaging Apps', 'Interactive digital spaces for friend groups to watch and play together.'),
    'heysan': ('Messaging & Real-Time Communication', 'Consumer Messaging Apps', 0.88, None, 'Free mobile messaging and community platform for real-time communication.'),
    'hoverchat': ('Messaging & Real-Time Communication', 'Consumer Messaging Apps', 0.82, None, 'Non-intrusive messaging app for multitasking without workflow interruption.'),
    'hum': ('Messaging & Real-Time Communication', 'Consumer Messaging Apps', 0.75, None, 'Chat program integrating email with thread organization and presence.'),
    'icracked': ('Professional Networks, Commerce & Lifestyle', 'Local Commerce, Hospitality Tech & Lifestyle Services', 0.78, None, 'On-demand smartphone repair marketplace connecting consumers to technicians.'),
    'imgfave': ('Visual Content & Media Sharing', 'Photo Sharing, Archival & Printing', 0.82, 'Social Networks & Community Platforms > Open & Public Communities', 'Community for discovering and sharing images organized into thematic collections.'),
    'insoshi': ('Social Networks & Community Platforms', 'Open & Public Communities', 0.50, None, 'Minimal information available; inferred as social network platform from historical context.'),
    'jumpchat': ('Messaging & Real-Time Communication', 'Consumer Messaging Apps', 0.72, 'Messaging & Real-Time Communication > Business Messaging & Engagement Platforms', 'Platform bridging SMS, email, and IM for mass messaging without download requirement.'),
    'kamcord': ('Visual Content & Media Sharing', 'Video Discovery, Clipping & Streaming', 0.82, 'Entertainment, Gaming & Creator Economy > Live Streaming & Gaming Communities', 'Mobile gameplay recording SDK and live streaming community for gamers.'),
    'kiko': ('Professional Networks, Commerce & Lifestyle', 'Personal Productivity & Organization Tools', 0.78, None, 'Web-based calendar for organizing, sharing, and accessing events across devices.'),
    'kippt': ('Professional Networks, Commerce & Lifestyle', 'Personal Productivity & Organization Tools', 0.75, 'Social Networks & Community Platforms > Social Discovery & Aggregation', 'Collaborative bookmarking system for content curation and sharing.'),
    'l': ('Beauty & Personal Grooming', 'DTC Beauty, Haircare & Personal Care Products', 0.88, None, 'Award-winning DTC personal care products with B Corp certification and social impact.'),
    'lanyrd': ('Professional Networks, Commerce & Lifestyle', 'Professional Networking, Career Development & Events', 0.82, None, 'Social conference directory for discovering conferences, speakers, and professional networking.'),
    'leaders-in-tech': ('Professional Networks, Commerce & Lifestyle', 'Professional Networking, Career Development & Events', 0.82, None, 'Leadership accelerator for startup founders providing coaching and peer network.'),
    'lifeat': ('Health, Fitness & Wellness', 'Focus, Flow & Productivity Wellness', 0.82, None, 'Video content and task management tool helping knowledge workers achieve flow state.'),
    'lineleap': ('Professional Networks, Commerce & Lifestyle', 'Local Commerce, Hospitality Tech & Lifestyle Services', 0.80, None, 'Mobile app for purchasing skip passes, drinks, and tickets at nightlife venues.'),
}

results = []
for company in batch:
    slug = company['slug']
    if slug in classif:
        l1, l2, conf, adj, rat = classif[slug]
        result = {'slug': slug, 'l1': l1, 'l2': l2, 'l3': None, 'confidence': conf, 'adjacent': adj, 'rationale': rat}
    else:
        result = {'slug': slug, 'l1': 'Professional Networks, Commerce & Lifestyle', 'l2': None, 'l3': None, 'confidence': 0.50, 'adjacent': None, 'rationale': 'Unclassified; requires manual review.'}
    results.append(result)

with open('outputs/market_cartography/consumer_services/assignments_batch_0.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2)
print(f'Success: Classified {len(results)} companies')
