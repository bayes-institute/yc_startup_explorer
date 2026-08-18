# Freestyle Git - Git Filesystems for AI Agents

**URL:** https://www.freestyle.sh/products/git
**Description:** The best way to handle an agent's filesystem: API-first Git repos with commits, branches, diffs, rollback, permissions, webhooks, and GitHub sync.

---

## Git Filesystems for
AI Agents

The best way to handle an agent's filesystem: real Git repos with branches, diffs, rollback, and review.

### The agent filesystem should be Git

Freestyle Git is a multi-tenant, API-first Git platform for agent filesystems. Agents get normal files; your product gets commits, branches, diffs, rollback, review, and automation.

mission scaffold completemission scaffold completeassign guidance computersassign guidance computerssplit nav and control APIssplit nav and control APIstrack every stage eventtrack every stage eventstream telemetry to groundstream telemetry to groundredact sensitive payload IDsredact sensitive payload IDsset retention by mission phaseset retention by mission phaseadd launch-site policy rulesadd launch-site policy rulesbackfill logs from sim flightsbackfill logs from sim flightsbuild telemetry rollup workerbuild telemetry rollup workergenerate mission control digestgenerate mission control digestpolish digest timing windowspolish digest timing windowstune rollup thresholdstune rollup thresholdsenable preflight checks in CIenable preflight checks in CIcache hot flight read pathscache hot flight read pathsmerge branch 'fuel-optimizer'merge branch 'fuel-optimizer'mission brief lockedmission brief lockedmerge branch 'flight-telemetry'merge branch 'flight-telemetry'collect engine cycle metricscollect engine cycle metricsadd trajectory snapshot reportsadd trajectory snapshot reportspublish burn-rate indicatorspublish burn-rate indicatorssimulate alternate burn curvesimulate alternate burn curveretry dropped comm packetsretry dropped comm packetstune thrust profile modeltune thrust profile modelfix uplink queue deadlockfix uplink queue deadlockrun final launch rehearsalrun final launch rehearsalmerge branch 'comms-hotfix'merge branch 'comms-hotfix'launch window approved at T-0launch window approved at T-0flight-telemetryfuel-optimizersafety-checklistsmission-rollupsengine-metricscomms-hotfixmainHEAD

### Git as an API for agent filesystems

Provision filesystem state, manage access, and commit agent changes from your backend in seconds.

01
Create repositories

Provision a repository for each project in one API call.

freestyle.git.repos.create()
02
Import existing code

Bring in code from Git URLs, tarballs, or raw files.

import: { ... }
03
Grant repo access

Assign read, write, and merge permissions per identity.

permissions.git.grant()
04
Issue scoped tokens

Mint tokens for secure clone and push operations.

identity.tokens.create()
05
Clone and start shipping

Clone with your issued token and push immediately.

git clone https://x-access-token:${token}@git.freestyle.sh/${repoId}

#### Create repositories

Provision a repository for each project in one API call.

freestyle.git.repos.create()

#### Import existing code

Bring in code from Git URLs, tarballs, or raw files.

#### Grant repo access

Assign read, write, and merge permissions per identity.

permissions.git.grant()

#### Issue scoped tokens

Mint tokens for secure clone and push operations.

identity.tokens.create()

#### Clone and start shipping

Clone with your issued token and push immediately.

git clone https://x-access-token:${token}@git.freestyle.sh/${repoId}

### Operate on the filesystem through Git

Explore repos, file contents, diffs, and raw Git objects.

### Operate on the filesystem through Git

Explore repos, file contents, diffs, and raw Git objects.

#### Repositories in seconds

Create repos, branch per task, and automate on push.

Fork from GitHub

const { repo } = await freestyle.git.repos.create({
  source: {
    url: "https://github.com/user/repo.git"
  }
})

Branch per task

repo.branches.create("feature-auth")

Deploy on push

repo.triggers.create({
  trigger: {
    event: "push",
    branches: ["main"]
  },
  action: { ... }
})

#### Read agent filesystems serverlessly

Inspect files, compare branches, and export archives — no checkout needed.

Read any file

repo.contents.get({
  path: "src/index.ts",
  rev: "main"
})

Compare branches

repo.compare({
  base: "main",
  head: "feature"
})

Download as archive

repo.contents.downloadTarball({ rev: "main" })

Create a commit

const { commit } = await repo.commits.create({
  message: "Add new feature",
  branch: "main",
  files: [
    { path: "README.md", content: "# My Project" },
    { path: "src/index.ts", content: "console.log('Hello!');" }
  ],
  author: { name: "John Doe", email: "john@example.com" }
})

#### Plumbing-level access

Traverse trees, read blobs, and inspect commits by SHA.

Walk a tree

repo.git.trees.get({ sha: "a1b2c3" })

Read a blob

repo.git.blobs.get({ hash: "d4e5f6" })

Inspect a commit

repo.git.commits.get({ hash: "f7a8b9" })

### Batteries included

Integrates with the workflows around your agent filesystem.

#### Granular Webhooks

Configure granular webhooks per repo. Filter by branch, path, or event type.

#### Sync with GitHub

Bidirectional sync between Freestyle and GitHub repos.

#### Clone into VMs

Clone a Freestyle Git repo into a VM so agents can work with normal files, branches, and commits.

### Frequently Asked Questions

Why use Git for an agent filesystem?
Can agents still use normal filesystem tools?
How is Freestyle Git different from GitHub for agents?

#### Why use Git for an agent filesystem?

#### Can agents still use normal filesystem tools?

#### How is Freestyle Git different from GitHub for agents?

### Start building with Freestyle Git

Create your first repository in seconds. No credit card required.

Get started free
View documentation

#### AI Coding Platforms

Build coding platforms where each agent filesystem gets an isolated repo, history, and branching from day one.

#### Agent Filesystems

Give each customer or task a durable, branchable filesystem with controlled access for collaborators and automation.

#### Automation Apps

Build apps that react to pushes with webhooks for CI, previews, and VM workflows.
