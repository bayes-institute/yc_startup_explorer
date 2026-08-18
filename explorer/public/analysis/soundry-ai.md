# Soundry AI -- Investment Memo

**Batch:** W24 | **Status:** Active | **Team:** 2 | **Location:** Seattle, WA | **Founded:** 2023
**Tagline:** Remix any song into any style
**Products:** Groove (DJ and social remix tool), Sample Planet (text-to-sample generator)
**Investors:** YC, a16z, Pioneer Fund, Goodwater Capital, MyAsia VC

---

## 1. Industry Reality and Underlying Pain

The global music industry generates approximately $30 billion in recorded music revenue annually, but the far larger opportunity is in the long tail: the 200+ million content creators, bedroom producers, DJs, and music enthusiasts who engage with music not as passive listeners but as active remixers and makers. This population has historically faced a massive capability gap -- the tools to remix, produce, and create professional-sounding music required expensive software (Ableton, Pro Tools, Native Instruments), years of technical training, and access to licensed sample packs or recording equipment. The result was a two-tier system: professional music production was the exclusive domain of people with time, money, and technical skill, while the creator class was limited to consumer-level tools with severe capability ceilings.

TikTok, Reels, and YouTube Shorts have created a new creative paradigm where audio customization is central to content differentiation, but the tools have not kept pace with the demand. A TikTok creator who wants to use a modified version of a trending song for their video currently has no clean option -- they either use the song as-is (subject to platform licensing restrictions), pay a human producer for a remix (expensive and slow), or use amateur-quality tools that produce recognizably low-quality output. The gap between what creators want to do and what they can actually do with accessible tools is wide and commercially significant.

---

## 2. Why This Problem Deserves a Company Now

The technical feasibility threshold for high-quality generative audio has been crossed in the 2023-2025 period. Models like Meta's AudioCraft, the technology underlying Suno and Udio, and the audio generation work coming from Stability AI and others have demonstrated that AI can generate music, voice, and sound effects that are perceptually indistinguishable from human-created content for many use cases. Mark Buckler's PhD work at Cornell on hardware-accelerated deep neural networks positions him to push this state of the art forward.

The consumer platform demand driver is equally strong: TikTok's viral mechanics reward audio novelty, and the creators best positioned to benefit from audio customization tools are exactly the influencers and DJs who reach millions of followers and have strong incentive to differentiate. If Groove enables a DJ to create a remix that goes viral, the referral loop from that one creator to their audience is a powerful user acquisition channel.

The W24 timing is a genuine first-mover moment: Suno and Udio launched as direct-to-listener song generation tools (create a song from scratch), leaving the remix-centric and sample-centric niches less crowded. Soundry attacks a different use case -- transforming existing songs and creating production-ready samples -- rather than generating novel compositions from nothing.

---

## 3. What Customers Did Before

DJs used professional software -- Serato DJ, Rekordbox, Native Instruments Traktor -- to mix tracks in their original form, with tempo matching and EQ. Style remixing (taking a pop track and making it sound like a different genre) required either finding an existing remix, commissioning a producer, or having significant music production skill in a DAW like Ableton or Logic Pro. The barrier was time, skill, and cost.

TikTok and social creators found ways to get remixed audio from third-party sources (bootleg remixes circulated on SoundCloud and YouTube), risked copyright strikes using unauthorized remixes, or simply settled for original song versions that did not fit their creative vision. There was no clean, fast, affordable way to get a song remixed into a different style in under five minutes.

Bedroom producers spent hours browsing Splice (the dominant sample marketplace) or recording their own samples, often settling for approximations to the sound they had in their head rather than the exact timbre and character they wanted. Text-to-sample generation -- Sample Planet's core offering -- did not exist as a viable product before generative audio models matured.

---

## 4. Product Mechanics

**Groove:** A web or mobile application where users upload a song (or input a song identifier) and select a target style, and the AI generates a remixed version of that song in the specified style. The "Taylor Swift in the style of Slayer" example is deliberately provocative -- it signals that style transfer works across radically different genres, not just adjacent ones. Key technical challenge: maintaining the melodic identity of the source song while genuinely adopting the sonic character of the target style (instrumentation, production aesthetics, tempo feel). The product targets DJs for set building and social media creators for content differentiation.

**Sample Planet:** A text-to-sample generator for music producers. Users describe a sound they want and the tool generates a mixdown-ready audio sample they can immediately drop into their DAW. This is a fundamentally different workflow than browsing sample packs -- it is creative specification rather than search and discovery. The "mixdown-ready" claim suggests the audio is properly normalized and formatted for professional use rather than requiring post-processing.

Both products are positioned under the umbrella of "generative tools that enhance the fan engagement experience" -- emphasizing fan participation in music culture rather than displacement of professional music production.

---

## 5. Key Wedge and Differentiation

The differentiation is in the specific use case focus: Soundry is not trying to replace professional studios or compete in the AI-generated song creation space. It is attacking the remix and sample generation workflows that serve an existing large user base of DJs, producers, and social creators who have real pain and existing spending patterns.

The a16z investment is a meaningful signal -- a16z has been an active and opinionated investor in the creator economy and has thematic conviction in AI-powered music tools. Being backed by a16z opens doors to creator economy contacts and platform partnerships.

Mark Buckler's technical background (Cornell PhD, hardware-accelerated neural networks, contributions across robotics, biomedical imaging, computer vision) suggests an ability to push model quality forward rather than simply packaging existing models. Justin Parus's cloud infrastructure background complements the ML capability with production systems expertise.

The two-product strategy (Groove for consumers and DJs, Sample Planet for producers) creates two entry points into different segments of the music creator market -- both of which can serve as user acquisition channels for the other.

---

## 6. Customer Profile

**Groove users:** DJs (hobbyist to semi-professional) who want fresh, customized audio for sets and social media posting; TikTok and Instagram Reels creators who want audio that matches their creative vision; music fans who want to hear their favorite songs in different styles as an entertainment product.

**Sample Planet users:** Bedroom producers and music makers who work in DAWs (Ableton, FL Studio, Logic Pro) and need samples that do not exist in commercial sample packs; professional producers who want to generate starting points quickly; beatmakers and hip-hop and electronic music producers for whom sample character is central to the sound.

**Common thread:** Prosumer rather than professional. These customers are not paying for professional studio time but are willing to pay for tools that dramatically improve the quality of what they can produce independently.

---

## 7. Business Model and Pricing

The natural model is freemium: free tier for basic quality outputs (enough to attract users and demonstrate the product), paid subscription for high-quality outputs, commercial licensing rights, higher volume limits, and advanced style control. This is consistent with how Suno, Splice, LANDR, and most other music AI tools are structured.

For Sample Planet specifically, a credit-based or subscription model similar to Splice's $10-$30 per month model is appropriate for producer tooling. For Groove, the TikTok creator segment suggests a lower price point is optimal for mass adoption, with potential for brand and platform licensing at the B2B layer.

The investors (a16z, Goodwater Capital, Pioneer Fund, MyAsia VC alongside YC) suggest the company has raised beyond the standard YC batch amount. A full seed round has likely been closed, though the amount is not disclosed.

The copyright question is the central business model risk: generating style-transferred versions of copyrighted songs for commercial use is legally contested territory. The business model must either navigate licensing arrangements with rights holders or confine the commercial use cases to original compositions and content where users hold the rights.

---

## 8. Competitive Landscape

**Suno and Udio:** The dominant AI song generation platforms. They generate novel songs from text prompts -- a different use case from Soundry's remix and style-transfer approach, but they compete for the same creator mindshare and time.

**Splice:** The dominant sample marketplace with 4+ million samples and a large creator community. Does not generate samples -- curates existing ones. Sample Planet's text-to-sample approach is genuinely differentiated from Splice's model.

**LANDR:** AI-powered mastering, distribution, and sample tools. More focused on post-production than generation.

**Adobe AI (Project Music GenAI Control):** Adobe's foray into generative audio for creative workflows. Adobe's distribution advantage through Creative Cloud is significant, though their music tools remain less mature.

**TikTok's own music features (Symphony AI):** TikTok has been building its own AI music tools and has the advantage of being the platform where Groove's output would be shared. Platform-native tools always have distribution advantages.

The copyright lawsuits facing Suno and Udio from major labels (Universal Music Group, Warner, Sony Music) are a major signal about the legal risk landscape for the entire sector. Soundry's approach to this legal question will be determinative for its long-term viability.

---

## 9. Expansion Path

**Phase 1:** Grow Groove's user base through social viral loops -- when users share remixes, they carry Soundry branding. Build Sample Planet's producer community through direct outreach and creator partnerships.

**Phase 2:** Licensing deals with independent labels and rights holders who want fan remix engagement -- this monetizes the product while resolving the copyright question for a portion of the catalog. Major labels remain a longer-term negotiation.

**Phase 3:** B2B platform licensing -- selling Groove's technology to social platforms (TikTok, Instagram, Triller) as a white-labeled remix tool embedded directly in the creator workflow. This would be a transformative distribution deal.

**Phase 4:** Expand into music supervision for film, TV, and advertising -- the "in the style of X" capability is valuable for brands that want music with a specific emotional character without licensing fees for established tracks.

---

## 10. What Is Missing from Public Data

- Copyright and licensing strategy: The most important strategic question for the company is how it handles the use of copyrighted source material. The product demo uses Taylor Swift as an example -- one of the most aggressively litigated artists in terms of rights protection. Is there a licensing strategy, a technical approach that uses only non-copyrighted source material, or a legal theory that style transfer does not constitute infringement?
- User metrics: No disclosed MAU, DAU, or paid subscriber counts. The product's viral potential depends on whether early users are actually sharing Groove outputs socially.
- Revenue: No disclosed ARR or pricing details. Two founders with no employees suggests very low burn, but without revenue the runway question is relevant.
- Model quality: Independent evaluation of Groove's style transfer quality versus Suno, Udio, and other AI music tools would clarify the technical competitive position.
- Rights negotiation status: Have the founders begun conversations with any major or independent labels about licensing arrangements for the Groove catalog?

---

## 11. Founder Interview Questions

1. The "Taylor Swift in the style of Slayer" example is your flagship demo -- walk me through exactly what happens technically when a user inputs that, and what the legal theory is for why generating that output for a user's social media content does not constitute copyright infringement.

2. Universal Music Group, Sony Music, and Warner collectively sued Suno and Udio for copyright infringement in 2024. How does Soundry's approach to style transfer differ from what Suno and Udio were doing, and have you received any legal communication from major labels?

3. You have backing from a16z alongside YC, Pioneer Fund, Goodwater, and MyAsia VC -- an impressive investor list for a 2-person team. What is the total capital raised to date, and what milestone were you targeting with this raise?

4. What are your current active users and monthly engagement metrics for Groove and Sample Planet separately? Is there a meaningful difference in retention between the DJ and creator segment versus the music producer segment?

5. The consumer music creation tools market has seen several well-funded companies struggle to achieve durable retention -- music tools often see high initial excitement followed by rapid drop-off. What does your retention curve look like, and what is the primary driver of continued usage?

6. Sample Planet competes with Splice's sample marketplace, which has network effects from its existing 4M+ sample catalog and community of 5M+ creators. What is the producer's experience switching from Splice to Sample Planet, and what have you heard as the primary objection?

7. TikTok has been building Symphony AI as an in-platform generative music tool. If TikTok embedded a native style-transfer remix tool in their creator app, what happens to Groove?

8. Mark, your PhD was in hardware-accelerated deep neural networks. How much of your current model advantage comes from architectural innovations you have developed versus fine-tuning and adapting existing open-source audio generation models?

9. The creator economy music tools market is largely consumer and prosumer -- lower ACV, higher volume. Have you considered a B2B licensing model where you sell Groove's technology to social platforms, gaming companies, or brand agencies rather than direct to creators?

10. With a 2-person team, you have extreme constraints on what you can build and sell simultaneously. What is the one thing -- Groove's quality, Sample Planet's features, distribution partnerships, or something else -- that would most change your trajectory if you could focus 100% of the team on it for the next six months?
