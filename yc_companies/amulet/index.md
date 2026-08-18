# Amulet — High-performance file systems for parallel AI workloads

**URL:** https://amulet.so/
**Description:** Instantly fork isolated, writable file systems without copying data. Mount in under 100 ms and keep work available across parallel AI workloads.

---

## Hero

Y
Backed by 
Y Combinator
High-performance
file systems for parallel
AI workloads

Instantly fork isolated, writable workspaces without copying data. Mount in under 100 ms, persist across disposable compute, and merge the work that matters.

Sign in
Request access

## High-performance
file systems for parallel
AI workloads

## A faster foundation for parallel AI.

## Snapshot, branch, and roll back instantly

## Keep every worker on the same data

## Experiment freely. Keep your data safe.

## Reach any dataset instantly

## Frequently asked questions

## What is Amulet?
+

## How fast are mounts and forks?
+

## How does versioning work?
+

## Do agents need cloud credentials to use Amulet?
+

## How do I get access?
+

Instantly fork isolated, writable workspaces without copying data. Mount in under 100 ms, persist across disposable compute, and merge the work that matters.

Built by researchers and engineers from

Built for the work that cannot wait

Freeze a clean dataset, branch in milliseconds, and merge or roll back without copying.

/workspace
one writable namespace · 4 writers

People and agents share one live workspace, so every run picks up where the last one ended.

main — 4.2 TB
same blocks · new heads · 0 B copied

Work survives interruptions, failures, and restarts—ready when you return.

Open what you need fast, from a few gigabytes to an entire data estate.

Amulet is a high-performance file system for parallel AI workloads. Workspaces mount as ordinary Linux filesystems in under 100 ms, fork instantly without copying data, and keep a versioned history of every change — so agents, training runs, and evals can work in parallel from shared state without losing work.

Mounts complete in under 100 ms regardless of workspace size, because nothing is scanned or copied up front. Forking a workspace takes milliseconds and copies zero bytes — data is shared until a fork writes changes of its own.

Work is captured as immutable, content-addressed commits that record the full state of the workspace along with who produced it — which agent, session, and run. Any published revision can be inspected or restored exactly, and publishing is conflict-checked so parallel writers never silently overwrite each other.

Agents mount with a short-lived bearer token and a pinned cell CA — they see an ordinary filesystem path. Customers never supply object-store buckets or keys; all hot and cold data stays in the Amulet cell.

Amulet is in private beta. Join the waitlist with your work email, company, and use case — we approve partners in small batches. Approved accounts sign in at app.amulet.so with GitHub or Google.
