# Video API for developers | Mux

**URL:** http://mux.com
**Description:** Mux helps teams ship high-performance and cost-effective video in minutes, not months. Build better video into anything from websites to platforms to AI workflows.

---

## VIDEO FOR DEVELOPERS

Mux helps teams do more with video. Stream it, moderate it, search it, analyze it, transform it. Build cost-effectively in minutes, not months.

GET STARTED
GET STARTED
READ OUR DOCS
READ OUR DOCS

### TRUSTED BY TOP BRANDS

### Features

Upload
Unlock the data in your video

More than just content, video contains a boatload of data for you to build with. Select a video to see Mux in action.

TRY ANOTHER VIDEO
CARET
SHOW THE CODE
Code
Embedding a video with Mux is simple
REACT COMPONENT
WEB COMPONENT
IFRAME EMBED
import MuxPlayer from '@mux/mux-player-react';

<MuxPlayer
  playbackId="61zK4LlhV9P00tpGpsH7Fc00T58eR7m63b"
  metadata={{
    "video_title": "Training video",
    "video_user_id": "user-1138"
  }}
/>
Cursor
Turn video files into
video features

We give you the building blocks to create live and on-demand video exactly how you want.

See all Mux Video features
 
Transcript
Thumbnails
GIFs
Clipping
Storyboards
 
Transcript
LOADING
STILL LOADING
THIS IS TAKING A WHILE, HUH
THIS IS A LITTLE AWKWARD
STILL LOADING
RETICULATING SPLINES
CALCULATING THE MEANING OF LIFE
LOCATING THE REQUIRED GIGAPIXELS
ALIGNING THE DATA STREAMS
LOADING ADDITIONAL LOADING MESSAGES
WAKING UP KITTENS
OPTIMIZING THE OPTIMIZATIONS
FEEDING THE KITTENS
COLLATING THE PIXELS
REVERSING THE POLARITY OF THE NEUTRON FLOW
CUDDLING THE KITTENS
DIVIDING BY ZERO
BENDING THE SPOON
STILL LOADING
SHOW THE CODE
Code
How much will this video cost?

Uploading this 1m 40s video
Free

Storing this video for 1 month
$0.004

Streaming 72,319 times
$16

Running 10 Mux Robots jobs
$0.08294

Mux Data analytics
Included

Free monthly usage credit
-$20

Total
$0

Estimate your video costs

USE OUR CALCULATOR
USE OUR CALCULATOR
Understand video analytics at a glance

Track key engagement and video intelligence metrics: views, playing time, viewer retention, top performing content, and more.

Video views and unique viewers are up, average completion is slightly up, and playing time is down.
K
Views
22%
Unique Viewers
2.9
k
k
1.3
17%
 
3PM
 
6PM
Playing Time
h
1.7
36%
Last 6h
One week ago

+
+
+
+
Mux Robots

Integrate Mux's pre-built AI workflows or build your own. Our platform is built for humans and robots, from streaming to analysis and everything in between.

Caption translation

const assetId = "ERAR8Tf5UDH4IMZhwpiA6NElgqr02PK3A";
const captionTrackId = "OAuM02dcFlV3xvQg6L98Ggu0100JcbZ01tmoAwC1xsR1t2OqyIO6IZeO00g";

const job = await muxClient.robotsPreview.jobs.translateCaptions.create({
  parameters: {
    asset_id: assetId,
    track_id: captionTrackId,
    to_language_code: "es"
  }
});

const result = await muxClient.robotsPreview.jobs.translateCaptions.retrieve(job.id);
console.log(result.outputs.uploaded_track_id);
SHOW THE CODE
CODE
Ask questions

Is this video a cartoon?

YES
NO

100% certainty

Does this video feature cats?

YES
NO

100% certainty

Was this video mostly shot outdoors?

YES
NO

100% certainty

const assetId = "ERAR8Tf5UDH4IMZhwpiA6NElgqr02PK3A";

const job = await muxClient.robotsPreview.jobs.askQuestions.create({
  parameters: {
    asset_id: assetId,
    questions: [
      { question: "Is this video a cartoon?" },
      { question: "Does this video feature cats?" },
      { question: "Was this video mostly shot outdoors?" }
    ]
  }
});

const result = await muxClient.robotsPreview.jobs.askQuestions.retrieve(job.id);
console.log(result.outputs.answers);
SHOW THE CODE
CODE
Summarization

|

AI
TONE:
NEUTRAL
PROFESSIONAL
PLAYFUL
const assetId = "ERAR8Tf5UDH4IMZhwpiA6NElgqr02PK3A";

const job = await muxClient.robotsPreview.jobs.summarize.create({
  parameters: { asset_id: assetId, tone: "neutral" }
});

const result = await muxClient.robotsPreview.jobs.summarize.retrieve(job.id);

console.log(result.outputs.title);
console.log(result.outputs.description);
console.log(result.outputs.tags);
SHOW THE CODE
CODE
Content moderation
NSFW: 
VIOLENT: 
const assetId = "ERAR8Tf5UDH4IMZhwpiA6NElgqr02PK3A";

const job = await muxClient.robotsPreview.jobs.moderate.create({
  parameters: {
    asset_id: assetId,
    thresholds: {
      sexual: 0.7,   // Flag content with 70%+ confidence
      violence: 0.8  // Flag content with 80%+ confidence
    }
  }
});

const result = await muxClient.robotsPreview.jobs.moderate.retrieve(job.id);

console.log(result.outputs.exceeds_threshold);
console.log(result.outputs.max_scores.sexual);
console.log(result.outputs.max_scores.violence);
SHOW THE CODE
CODE
Chaptering

Analyze your video to identify natural breakpoints, create descriptive chapter titles, and add timestamps

const assetId = "ERAR8Tf5UDH4IMZhwpiA6NElgqr02PK3A";

const job = await muxClient.robotsPreview.jobs.generateChapters.create({
  parameters: { asset_id: assetId }
});

const result = await muxClient.robotsPreview.jobs.generateChapters.retrieve(job.id);
console.log(result.outputs.chapters);
SHOW THE CODE
CODE

##### Unlock the data in your video

More than just content, video contains a boatload of data for you to build with. Select a video to see Mux in action.

### Embedding a video with Mux is simple

REACT COMPONENT
WEB COMPONENT
IFRAME EMBED
import MuxPlayer from '@mux/mux-player-react';

<MuxPlayer
  playbackId="61zK4LlhV9P00tpGpsH7Fc00T58eR7m63b"
  metadata={{
    "video_title": "Training video",
    "video_user_id": "user-1138"
  }}
/>

##### Turn video files into
video features

We give you the building blocks to create live and on-demand video exactly how you want.

See all Mux Video features

#### Transcript

LOADING
STILL LOADING
THIS IS TAKING A WHILE, HUH
THIS IS A LITTLE AWKWARD
STILL LOADING
RETICULATING SPLINES
CALCULATING THE MEANING OF LIFE
LOCATING THE REQUIRED GIGAPIXELS
ALIGNING THE DATA STREAMS
LOADING ADDITIONAL LOADING MESSAGES
WAKING UP KITTENS
OPTIMIZING THE OPTIMIZATIONS
FEEDING THE KITTENS
COLLATING THE PIXELS
REVERSING THE POLARITY OF THE NEUTRON FLOW
CUDDLING THE KITTENS
DIVIDING BY ZERO
BENDING THE SPOON
STILL LOADING

#### How much will this video cost?

Uploading this 1m 40s video
Free

Storing this video for 1 month
$0.004

Streaming 72,319 times
$16

Running 10 Mux Robots jobs
$0.08294

Mux Data analytics
Included

Free monthly usage credit
-$20

#### Understand video analytics at a glance

Track key engagement and video intelligence metrics: views, playing time, viewer retention, top performing content, and more.

#### Mux Robots

Integrate Mux's pre-built AI workflows or build your own. Our platform is built for humans and robots, from streaming to analysis and everything in between.

#### Caption translation

#### Ask questions

Is this video a cartoon?

YES
NO

100% certainty

Does this video feature cats?

YES
NO

100% certainty

Was this video mostly shot outdoors?

YES
NO

100% certainty

#### Summarization

TONE:
NEUTRAL
PROFESSIONAL
PLAYFUL

#### Content moderation

#### Chaptering

Analyze your video to identify natural breakpoints, create descriptive chapter titles, and add timestamps

### The video infrastructure for your website

From background videos to simple player embeds, we’ve got you covered.

Commerce-UI built Lady Gaga’s immersive website with video front and center. After launch, they saw a 128% increase in add-to-cart rate and 55% increase in average order value.

While you perfect your AI models, we take care of encoding, delivery, and scaling your video output reliably and cost-effectively.

Synthesia built their AI video platform on Mux enabling them to affordably scale video generation while focusing on AI innovation rather than building video from scratch.

With videos ready for playback in an average of under 2 seconds you can build what you need for your community.

Glassdoor launched user-generated video and created a new form of content-moderated community engagement in their app in 5 months.

Whether it’s on-demand or live, build video that scales to support your users.

Patreon built native video for a more consistent creator and fan experience, going from limited control with third-party solutions to a fully customized, seamless platform..

Go from MVP to launch in no time with API and docs that are designed for developers to build video quickly.

Typeform integrated video questions and answers into their forms, achieving 24% adoption among Growth plan users and contributing over 2.5% of ARR within six months of launch.

With latency as low as 4 seconds and support for SRT (with HEVC) and RTMP, you can stream live, at scale, and without worry.

Maestro helps creators like Billie Eilish create and monetize interactive live experiences at scale. They enable creators to stream and connect to hundreds of thousands of fans.

Arrow Right
Pause
Arrow Right

### We speak your language

You don’t have to reinvent your stack to get great video. We’re compatible with your favorite languages and frameworks.

### Mux love from around the world

Working with the Mux team felt like we were all working together, as opposed to the typical vendor/client relationship. Mux was with us every step of the way, from ideation to delivery.

Lucas Kacher 
Staff Software Engineer +  Engineering Lead for Video

Ran our first live stream via @MuxHQ today after some horrible experiences with a well known alternative who shall remain nameless. Super simple, reliable and looked great!

Will Wilson
@theMojoWill
Twitter, or I guess it's called X now

We researched, candidly, every single option. Mux kept coming up as the number one ease of integration was amazing that it's just a couple of lines of code and "boom".

Will Baumann
CEO

We were stressing about how long it would take to fix our video streaming, but I was able to open up Github mobile and integrate Mux on my phone. I had something working in two hours. That’s wild.

Gaurav Misra
Co-Founder and CEO

We built an in-house MVP solution for video, but rather than spending our engineering team’s time navigating and maintaining video infrastructure, we turned to Mux. With Mux, video just works, which means we can focus on building the best product for Substack creators and trust that video is solved.

Jairaj Sethi 
Co-founder and CTO

the documentation and API design for the @MuxHQ api is some of the best I've used in a while - insanely clean UI and has api reference or webhook for everything I need

Ti
@tihalstead
Twitter, or I guess it's called X now

Mux has enabled us to move 5x faster. We can trust processes like uploading and transcoding are handled really well — and we didn’t have to spend the time and resources on our end building that out.

Bethany Stachenfeld 
Co-founder and CEO

Working with the Mux team felt like we were all working together, as opposed to the typical vendor/client relationship. Mux was with us every step of the way, from ideation to delivery.

Lucas Kacher 
Staff Software Engineer +  Engineering Lead for Video

Ran our first live stream via @MuxHQ today after some horrible experiences with a well known alternative who shall remain nameless. Super simple, reliable and looked great!

Will Wilson
@theMojoWill
Twitter, or I guess it's called X now

We researched, candidly, every single option. Mux kept coming up as the number one ease of integration was amazing that it's just a couple of lines of code and "boom".

Will Baumann
CEO

We were stressing about how long it would take to fix our video streaming, but I was able to open up Github mobile and integrate Mux on my phone. I had something working in two hours. That’s wild.

Gaurav Misra
Co-Founder and CEO

I could have created a custom solution like Amazon S3 to host my video, but it was extremely complex and extremely expensive. And then someone said, but there is Mux and I checked it's exactly what I needed and for much cheaper than using AWS. That's why I had no choice. It was the best solution.

Bruno Simon 
Founder

AI enables video at a scale that wasn't possible before, which means cost is a huge consideration. Mux was very proactive in making sure our costs were managed.

Jake Gillespie
Engineering Manager, Synthesia

Mux Data caught a number of issues we would never have found otherwise. And beyond issues, the data helps us identify where there are opportunities for improvement.

Mark Bogdanoff
Production Engineer

Out of all the technologies we use, Mux was the easiest for us to implement. We actually over-budgeted our resources for it.

Mohammed Iqbal 
Founder and CEO

@MuxHQ is such a great product. Managed to have a live streaming solution set up for a live demo in less than a day. Was able to stream from a second device and display that stream in a player. Converted a prospect into a customer.

Martin Bean
@martinbean
Twitter, or I guess it's called X now

Mux has enabled WBD to observe the quality of our viewers' streaming experiences. Being able to filter data across a variety of dimensions helps us pinpoint issues in content and technical systems to ensure that our viewers are enjoying the highest quality experience possible.

Mark Ramberg 
VP, Streaming Platform  Product Management

We’ve been able to use Mux to resolve incidents faster, sometimes significantly faster, than before. We always learn from our incidents, and the data we’re able to pull from Mux has dramatically accelerated our learnings.

Marcus Hamrin 
Senior Product Manager

I could have created a custom solution like Amazon S3 to host my video, but it was extremely complex and extremely expensive. And then someone said, but there is Mux and I checked it's exactly what I needed and for much cheaper than using AWS. That's why I had no choice. It was the best solution.

Bruno Simon 
Founder

AI enables video at a scale that wasn't possible before, which means cost is a huge consideration. Mux was very proactive in making sure our costs were managed.

Jake Gillespie
Engineering Manager, Synthesia

Mux Data caught a number of issues we would never have found otherwise. And beyond issues, the data helps us identify where there are opportunities for improvement.

Mark Bogdanoff
Production Engineer

Out of all the technologies we use, Mux was the easiest for us to implement. We actually over-budgeted our resources for it.

Mohammed Iqbal 
Founder and CEO

#### Product

Video API
Features
On-Demand
Live
Interactive
Encoding
Player
Pricing

#### Resources

Video glossary
Learn about video
Demuxed
Arrow Up Right
HowVideo.Works
Arrow Up Right
Mux vs. Cloudflare Stream
Mux vs. Vimeo

#### Developers

Documentation
API reference
Webhook reference
Changelog
Open source software
Beta features
Contact support

#### Integrations

Node
Ruby
PHP
Python
Elixir
Go
Astro
SvelteKit
Flutter
WordPress
Next.js
React Native
Remix.js
Laravel

#### Solutions

Video platform
User generated content
Connected fitness
Generative AI
Vercel users
AI workflows

#### Company

Blog
Team
Customers
Partners
Jobs
Startup Program
Powered by Mux Program
Sign up for our newsletter
Our Open Source Pledge
Arrow Up Right
Download press kit
Your privacy choices

Mux on Twitter
Twitter, or I guess it's called X now
Mux on LinkedIn
LinkedIn
Mux on GitHub
GitHub
Mux on YouTube
YouTube

Looking for standalone Mux Data?

GO TO MUX DATA
GO TO MUX DATA

---
## Images

![Yelp](images/01_454c44f419e4f1856ebc18743433c6eefe6d.svg)
![Patreon](images/02_7d8925312aed3d83ed67fc27e65743cada22.svg)
![Synthesia logo](images/03_d23443dc184d9775e606fd3170bdd43150bb.svg)
![Synthesia logo](images/04_d23443dc184d9775e606fd3170bdd43150bb.svg)
![Synthesia logo](images/05_d23443dc184d9775e606fd3170bdd43150bb.svg)
![Synthesia logo](images/06_d23443dc184d9775e606fd3170bdd43150bb.svg)
![UpScrolled](images/07_0182713dc696cfcce046d3fd544b026b6ba6.png)
![Commerce-UI case study](images/08_89bbd86582cc71978acbee5bf407133066e5.png)
