# The Context Graph Engine — Zep's runtime for governed context at scale | Zep

**URL:** https://www.getzep.com/platform/context-graph-engine/
**Description:** Zep's proprietary runtime for the Context Lake. Millions of governed graphs, sub-200ms retrieval, graph and search primitives over a three-tier data layer.

---

## The Context Graph Engine

### Built for the workload, not retrofitted.

#### API

WRITE

mutate

READ

search (BFS, PageRank, Semantic, BM25)
·
patterns
·
list / get

Typed surface for mutations, traversals, graph algorithms, and lookups.

#### WAL

append-only
·
replicated
·
ordered

Mutations durably appended to the write-ahead log before acknowledgment.

#### Graph Primitives

ALGORITHMS
BFS
·
PageRank
·
pattern matching
·
path analysis
·
temporal weighting
STRUCTURE
adjacency & CSR matrices
·
vector index
·
BM25 index

Graph algorithms, traversals, and pattern matching run over compact in-memory structures.

#### Governance

ABAC
·
multi-tenant isolation
·
customer key encryption
·
retention policies
·
audit
·
provenance

Native to the substrate, not a layer bolted on. Every read and write is policy-gated for access and provenance; retention runs across the data lifecycle.

#### Tiered Data Layer

HOT
RAM
microseconds
WARM
Local NVMe
microseconds
COLD
Object Store
milliseconds

Hot graphs serve at memory speed. Inactive graphs are evicted to NVMe and object-store, and rehydrated in milliseconds.

#### Durable Storage

WAL
·
content
·
metadata
·
graphs
·
indexes

Snapshots and WAL persist on a multi-AZ, highly durable object and document store.

### Scaling in constant time.

### Storage that tracks activity.

#### Unified retrieval.

Vector similarity, BM25, graph traversal, and pattern matching run over the same data. One query, one ranked answer — no separate retrieval stack to stitch together.

Vector
cos
BM25
k1=1.2
Traversal
d≤3
Pattern
match
RANKED ANSWER
01
.94
02
.81
03
.72
04
.61

#### Graph primitives in memory.

Hot graphs are held as adjacency lists and CSR matrices. Cache-friendly, deterministic layout, ready for matrix operations.

BFS, PageRank, pattern matching, path analysis, and temporal weighting run at microsecond latencies over those structures.

ALGORITHMS
BFS
PageRank
pattern match
path analysis
temporal weight
CSR · ADJACENCY

#### Governance and temporality, native.

ABAC, multi-tenant isolation, customer key encryption, retention policies, audit, and provenance are properties of the substrate, not a layer above it. Every read and write is policy-gated.

Every edge carries four timestamps. Point-in-time queries, automatic invalidation, and temporal weighting follow from the data model.

ABAC
Tenant isolation
Customer key encryption
Retention
Audit
Provenance
VALID FROM
2025-08-14
VALID TO
2026-03-02
OBSERVED
2025-08-14
RECORDED
2025-08-15

#### Durable by default.

Mutations are appended to a replicated, ordered write-ahead log before acknowledgment. Snapshots, indexes, and content persist on multi-AZ durable storage. Point-in-time recovery across the lifecycle.

WAL · APPEND-ONLY
seq 8 014 392
us-east-1a
healthy
us-east-1b
healthy
us-east-1c
healthy

### Talk to the team building it.
