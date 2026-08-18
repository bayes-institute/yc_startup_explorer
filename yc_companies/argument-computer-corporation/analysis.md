# Argument Computer Corporation — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** Boston, MA | **Category:** Crypto / Web3 / Security / Cryptography / Verifiable Computing
**Team:** 8 | **Founded:** 2020 | **Website:** https://argument.xyz
**Data Confidence:** Medium — website crawled with mission statement and blog post titles; GitHub repository exists; company has been active for 5+ years with substantial technical output but limited commercial disclosure.

---

## Industry Reality and Underlying Pain

Software systems underpin virtually every critical function in modern society — financial markets, healthcare records, democratic infrastructure, supply chains — yet the correctness and security of most software is asserted rather than proven. Bugs and vulnerabilities in software cost billions of dollars annually (the 2021 Log4Shell vulnerability alone was estimated to affect hundreds of millions of systems) and create systemic risks that manual auditing and testing cannot fully mitigate. The fundamental problem is that there is no practical way to mathematically prove that a general-purpose software system behaves correctly, and even the most rigorous testing can only find bugs, never prove their absence.

Argument Computer Corporation is betting that the convergence of three verification technologies — formal verification (proof assistants and dependently-typed languages), zero-knowledge cryptography (ZK proofs), and distributed consensus (blockchain networks) — can create a new paradigm for software trust. In this vision, critical software can be formally verified to be correct, the proofs of correctness can be compressed into succinct cryptographic arguments, and those arguments can be deployed on decentralized networks in ways that are publicly verifiable without trusting any central authority.

## Why This Problem Deserves a Company Now

The technical infrastructure for this vision has matured significantly in the past few years. ZK proof systems — particularly ZK-SNARKs and ZK-STARKs — have moved from theoretical constructs to practical systems capable of proving the correct execution of general-purpose programs, albeit with significant computational overhead. The emergence of zkEVMs (zero-knowledge Ethereum Virtual Machine implementations) has created a massive commercial demand for ZK proving technology in the blockchain scaling space. Argument's specific contribution — the Lurk programming language and its associated ZK proof system — represents one approach to making ZK proofs easier to program and more expressive.

The formal verification ecosystem has also matured: the Lean 4 theorem prover, Coq, and Isabelle have active communities building verified software components. The Curry-Howard correspondence (the mathematical relationship between proofs and programs) provides the theoretical foundation for Argument's approach. The company's open-source work — Lurk, the Sphinx ZK virtual machine, and ZK light clients for Ethereum and Aptos — positions it in the growing ZK infrastructure ecosystem.

## What Customers Did Before

The customers for Argument's technology are primarily blockchain projects (Layer 1 and Layer 2 networks) that need ZK proving infrastructure, and potentially enterprise software organizations that want formal verification of critical code. Before Argument, blockchain projects building ZK systems used alternative ZK proving frameworks: zkSync's own SNARK library, Polygon's Plonky2, or general-purpose libraries like Groth16 and PLONK implementations. Formal verification of blockchain smart contracts used Certora, Echidna, or manual theorem proving in Coq or Lean. No single platform integrated ZK proving, formal verification, and blockchain deployment in the way Argument's mission describes.

## Product Mechanics

Argument's public technical output, based on the blog post titles and mission statement, includes several specific products. Lurk is a programming language designed for writing zero-knowledge provable programs — a Lisp-like language that can express computations whose correct execution can be verified cryptographically. The blog posts reference Lurk 0.5 benchmarks, lookup implementations in Lurk, and an alpha and beta release sequence, suggesting active development over multiple years. Sphinx is a ZK virtual machine that Argument open-sourced, enabling programs to be proven in a ZK context without writing Lurk directly. ZK Light Clients for Ethereum and Aptos enable blockchain nodes to verify the state of another chain using ZK proofs rather than downloading the full chain state — a specific application of ZK technology that enables more efficient cross-chain communication.

The Linera partnership (announced via a blog post) enables provable real-time applications through ZK integration. The overall product philosophy is infrastructure — Argument builds the foundational layers that other teams use to build applications, rather than building end-user applications directly.

## Key Wedge and Differentiation

Argument's differentiation is the explicit integration of all three verification paradigms: formal verification (Lurk's type system and proof assistant integration), ZK cryptography (the ZK proof generation infrastructure), and blockchain consensus (smart contract deployment and verification). Most competitors address one or two of these areas. The Lurk language itself is a differentiated technical approach — using content-addressable computation (similar to IPFS content addressing) and a Lisp-based syntax to enable more expressive ZK programs than alternatives. The depth of the team's cryptographic expertise (evidenced by the technical depth of the blog posts) is a meaningful moat in a space where expert cryptographers are scarce.

## Customer Profile

The primary customers are blockchain infrastructure projects — Layer 2 networks, ZK rollup teams, and cross-chain bridge projects — that need reliable, high-performance ZK proving infrastructure and are willing to work with open-source, research-grade tools. Secondary customers, if Argument moves further into formal verification applications, would be enterprise software organizations in financial services, healthcare, and government that have a need to prove the correctness of critical code. The buyer is a technical lead or CTO at a blockchain infrastructure project, and the evaluation involves technical assessment of the proving system's performance, expressiveness, and integration complexity.

## Business Model and Pricing

No public pricing is available. Argument's business model is not clearly described in public materials. (Inference) Given the open-source nature of Lurk and Sphinx, the likely monetization approaches are: enterprise support and integration contracts for organizations using Argument's tools in production; licensing fees for proprietary enhancements built on top of the open-source base; and consulting or development contracts for custom ZK circuit development. The blockchain ecosystem tends to fund infrastructure through grants (Protocol Labs, Ethereum Foundation, etc.) and token-based arrangements. Whether Argument has received such grants, has enterprise contracts, or is primarily VC-funded is not clear from public data.

## Competitive Landscape

The ZK infrastructure space is technically sophisticated and well-funded. Primary competitors in ZK proving infrastructure include Risc Zero (ZK proof system for general computation, well-funded with significant enterprise traction), Succinct Labs (SP1 ZK proving system, competitive with Sphinx), =nil; Foundation (ZK proof marketplace and tooling), and Matter Labs (zkSync team, building their own ZK infrastructure). The RISC-V ZK VM space specifically — which Argument addresses with Sphinx — is explicitly competitive given the blog post titled "RISC-V ZKVMs: the Good and the Bad." Each of these companies is well-funded and technically capable, making this a competitive space that requires continuous innovation.

## Expansion Path

The natural expansion from ZK infrastructure is toward the application layer: building or enabling provable smart contracts, provable AI inference (proving that an AI model produced a specific output), and provable cross-chain applications. Each of these application areas represents a much larger addressable market than ZK infrastructure tooling. The formal verification angle is also an expansion toward enterprise software assurance — a market that is large (every major enterprise software company has compliance and security certification needs) but requires building bridges between the academic formal verification community and enterprise software procurement.

## What Is Missing from Public Data

Revenue, customer count, and the specific commercial relationships that generate income for the company are entirely absent from public data. The relative performance of Lurk and Sphinx compared to competing ZK systems (Risc Zero, Succinct's SP1) is referenced in blog posts but not summarized quantitatively. The team composition beyond the three listed founders is not detailed — with a team of 8, understanding the full team is important for assessing execution capacity. The five-year existence of the company (founded 2020, W22 batch) raises questions about the pace of commercial progress relative to technical development.

## Founder Interview Questions

1. What is Argument's current revenue, and what is the primary source — grants, enterprise contracts, or something else?
2. How does Sphinx compare to Risc Zero's zkVM and Succinct's SP1 in terms of proving speed, proof size, and ease of programming?
3. You have been building since 2020 — what does the commercial landscape look like today versus when you started, and what has changed most about the market?
4. The Lurk language is a distinctive technical choice — what has the developer adoption looked like, and what is the barrier to entry for a developer coming from Rust or Solidity?
5. What does the Linera partnership involve commercially — is it a revenue-generating relationship or a technical collaboration?
6. The formal verification angle (Curry-Howard systems, proof assistants) is theoretically compelling but practically far from mainstream enterprise software development — how much of your current revenue comes from this angle versus pure ZK infrastructure?
7. With 5 years of development, what is the current proving speed for a typical ZK circuit on Lurk or Sphinx, and how does it compare to alternatives?
8. What is your current team composition beyond the three founders, and what is the monthly burn rate?
9. How do you think about the open-source business model — what proprietary features or services are you building to convert open-source users into paying customers?
10. Risc Zero has raised over $50M — what is Argument's fundraising history and current runway, and how do you plan to compete in a capital-intensive infrastructure space?