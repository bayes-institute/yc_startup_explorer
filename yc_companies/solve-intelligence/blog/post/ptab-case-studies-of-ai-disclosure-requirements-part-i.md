# AI Patent Disclosure Requirements: Lessons from PTAB Decisions on § 112(a) Rejections

**URL:** https://www.solveintelligence.com/blog/post/ptab-case-studies-of-ai-disclosure-requirements-part-i
**Description:** Learn what level of disclosure is required for AI and machine learning patent applications. This analysis of PTAB decisions examines written description and enablement requirements under § 112(a), with practical guidance on avoiding common rejection pitfalls for neural network and ML inventions.

---

## PTAB Case Studies of AI Disclosure Requirements: Part I

### AI-related Inventions

Artificial intelligence (AI) is a broad field, spanning many subfields such as rule-based systems, computer vision, machine learning, robotics, and generative AI. AI-related inventions can be roughly classified into three categories, although a given invention may include elements that fall into more than one category:

Applied AI: e.g., using machine learning (ML) predictions for healthcare;
Core AI: e.g., new architectures, training methods, or data sets;
AI-enabled inventions: e.g., using AI for drug discovery.

In this article, we focus on the first two categories of AI-related inventions, applied AI and core AI. The third category, also referred to as AI-assisted inventions, covers inventions developed in part or completely by AI, and questions of inventorship and patentability are being actively considered by the USPTO, e.g., in the February 2024 Inventorship Guidance for AI-Assisted Inventions, which was revised in November 2025.

### Methodology and Data (PTAB Decisions Database)

Case studies were selected from the PTAB decisions database by first specifying “Issue type = 112” and searching for keywords in art units related to AI inventions, such as 2100 (computer architecture, software and information security). We primarily entered the keyword “neural network.” While this search does not cover all possible AI-related inventions, neural networks form the basis of many machine learning techniques and applications, which itself is one of the dominant subfields of artificial intelligence.

Over this series of articles, we study several recent cases with a variety of § 112(a) rejections to understand the level of disclosure that is necessary to satisfy written description and enablement requirements for AI-related inventions. It is important to note that while PTAB decisions are useful for understanding how patentability requirements are applied to specific technology areas, the U.S. Court of Appeals for the Federal Circuit (“CAFC” or “Fed. Cir.”) does not treat such decisions as precedential.

### Ex Parte El-Masri: § 112(a) Rejection Affirmed

U.S. patent application no. 14/327,257 entitled “Systems and Methods for Providing Information to an Audience in a Defined Space” was filed on July 9, 2014, with Visio Media Inc. as the assignee (the current assignee is Vertical City Inc.). After seven office actions with § 112(a) rejections, the case was appealed to the PTAB, which affirmed the examiner’s decision in Ex Parte El-Masri. Ultimately, the application was abandoned.

The ’257 patent application covered methods and systems for providing digital information and advertising in an elevator based on elevator passenger data. Data about individuals in an elevator is collected from camera, microphone, and motion detectors in the elevator. Based on the data, information such as facial expressions, brands worn by individuals, topics of discussion between individuals, and network addresses are extracted and used to determine which advertisements or information to display on a screen in the elevator.

Claim 1 at the time of the PTAB appeal read: 
1. A computer-implemented method for providing information in a defined space, the method comprising:

(f) identifying, for each individual identified in the defined space using the at least one processor, one or more brands associated with the identified individual based on visual representations of the one or more brands within the received data, wherein the visual representations include images of clothing worn by the identified individual and of accessories carried by the identified individual, and identifying the one or more brands associated with the identified individual also includes determining respective brands of products discussed by the identified individual using data obtained by the microphone;

### Ex Parte Kirti: § 112(a) Rejection Reversed, § 101 Rejection Affirmed

We next explore a case in which the PTAB reversed a § 112(a) rejection, finding that the patent application provided sufficient disclosure for a claimed function, but along the same line of reasoning, maintained a § 101 rejection under patentable subject matter eligibility.

This case illustrates that with ML-based inventions, there is a delicate balance between satisfying disclosure requirements by referring to well-known algorithms and ensuring that the ML invention is more than simply applying ML to implement a well-established method or abstract idea.

U.S. patent application no. 14/616,543 entitled “Determining a Number of Cluster Groups Associated with Content Identifying Users Eligible to Receive the Content” was filed on February 6, 2015, with Facebook, Inc. as the assignee. After four office actions with rejections under §§ 101, 103, and 112(a), the case was appealed to the PTAB, which reversed the §§ 103 and 112(a) rejections and affirmed the § 101 rejection in Ex Parte Kirti. Ultimately, the application was abandoned.

The ’543 patent application covers methods and systems for a social networking system to determine groups of eligible users to be presented an advertisement with multiple targeting criteria. Given targeting criteria for an advertisement, the social network finds users with characteristics that satisfy the targeting criteria, then find clusters of similar users around the initial target group.

Different cluster groups for different targeting criteria can be combined when a group overlap threshold is exceeded, and the combined cluster groups form the overall group that sees the advertisement.

Claim 1 at the time of the PTAB appeal read: 
1. A computer-implemented method comprising:

### Ex Parte Allen: § 112(a) Rejection Affirmed

We next examine an example of insufficient written description in a case regarding U.S. patent application no. 15/339,973 entitled “Cognitive Medication Reconciliation,” which was filed on November 1, 2016, and assigned to IBM Corporation. After two office actions with rejections under §§ 101, 103, and 112(a), the case was appealed to the PTAB, which affirmed the §§ 101 and 112(a) rejections and most of the § 103 rejections in Ex Parte Allen.

Ultimately, the application was abandoned. While we focus our attention on the affirmed § 112(a) rejections, it should be noted that they only apply to some dependent claims, while the §§ 101 and 103 rejections applied to the independent claims and thus were the more significant hurdles for the approval of the application.

The ’973 patent application covered methods and systems to reconcile patient medication data from multiple different sources, such as different health care providers, to generate a medication listing data structure and to determine whether a medication prescription should be removed or updated, e.g., in the case of a duplicate prescription or a contraindication. To do so, a data processing system generates various scores from data and uses a weighted aggregation of the scores to determine whether a medication should be removed from the listing.

Claim 1 at the time of the PTAB appeal read:
1. A method, in a data processing system comprising at least one processor and at least one memory, …, comprising:

determining, for each medication in a same class of medication in the medication listing data structure, whether the medication is a valid duplicate or an invalid duplicate medication relative to one or more other medications in the same class of medication based on an application of evaluation rules implemented in logic of the duplicate medication analysis engine to characteristics of the medication and characteristics of the one or more medications in the same class … (Emphasis added.)

### Conclusion

We have reviewed three PTAB decisions with § 112(a) rejections in order to understand the form and extent of disclosure requirements for AI-related inventions. The case of Vasudevan Software, Inc. v. MicroStrategy, Inc. (Fed. Cir. 2015) was repeatedly cited, emphasizing the core principle that even when the enablement requirement is satisfied (i.e., a PHOSITA can write a program to achieve a claimed function), more is needed to satisfy the written description requirement.

Specifically, it is advisable that applicants provide technical implementation details for machine learning algorithms, such as training data, processing steps, or architectures, to show how a claimed function is actually achieved. If there are any aspects of the algorithms that differ from conventional approaches, these aspects should be sufficiently detailed, as we saw in the Ex Parte El-Masri and the Ex Parte Allen cases.

There is also a balance to be struck between §§ 101 and 112 requirements, as seen in the Ex Parte Kirti case. If part of an invention uses off-the-shelf machine learning methods, listing such methods may be sufficient to satisfy § 112 requirements. At the same time, care must be taken to avoid § 101 rejections, which may occur when an AI-related invention is simply an implementation of an abstract idea. As such, applicants with applied AI inventions may want to emphasize technical improvements and concrete applications of their invention, and if relevant, its integration with hardware.

### AI for patents.

### Related articles

#### Page White Farrer Adopts Solve Intelligence for AI-Assisted Patent Drafting

#### The Honest Risks of Using AI in Patent Prosecution

### Key takeaways

Anyone presenting AI-assisted content to the USPTO must reasonably review it; relying on the tool's accuracy alone is not enough.
Courts have already sanctioned attorneys for AI-hallucinated citations, and similar risk applies to office-action responses and PTAB briefs.
The USPTO warns that AI tools on foreign servers can raise export-control, foreign-filing-license, and national-security problems.
Grounded citations, exposed reasoning, zero data retention, and attorney oversight are what materially reduce AI risk in patent prosecution.

#### Maiwald Chooses Solve Intelligence for Selected AI-Supported IP Workflows

#### PTAB Case Studies of AI Disclosure Requirements: Part II
