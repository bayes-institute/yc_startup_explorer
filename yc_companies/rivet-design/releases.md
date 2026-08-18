# What's New - Rivet

**URL:** https://docs.rivet.design/releases
**Description:** Catch up on the latest updates and improvements to Rivet.

---

## What's New

### ​
Variant output fixes

Version 0.14.19 July 31st, 2026

Simplified how we check variant output integrity, so variants stay consistent.

### ​
Never block clicking on a variant

Version 0.14.18 July 31st, 2026

Fixed an issue where you couldn’t click on a variant in certain cases. Now variants are always clickable.

### ​
Automatic CLI updates and localized variants

Version 0.14.17 July 30th, 2026

Rivet now updates the CLI and integrations for you automatically, so you’re always on the latest version.
Generated variant direction copy now gets localized.

### ​
Agent loop and preview fixes

Version 0.14.16 July 29th, 2026

Fixed the agent loop getting stuck on stale MCP registrations, wait timeouts, and rate-limited workers.
The preview now selects Original on initial load.
Added local and production Rivet QA channels.

### ​
Variant fidelity and CLI editor fixes

Version 0.14.15 July 29th, 2026

Running rivet on its own now opens the editor.
Fixed variants so your selected static entries stick around.
Variants now apply fidelity per request batch, and we pass full variant requests through to workers.

### ​
Preview frame header fix

Version 0.14.14 July 28th, 2026

Fixed preview frame header sanitization so previews render correctly.

### ​
Preview recovery and CLI connection fixes

Version 0.14.13 July 28th, 2026

Previews now recover from the most common failure modes instead of dropping you into a terminal error.
Made the CLI connect flow more reliable—it attaches first and lets the agent handle recovery.
Fixed blocking CLI recovery flows.
Removed a noisy status poll log.

### ​
Context assets and CLI auth fixes

Version 0.14.12 July 25th, 2026

Variant workers now receive the context assets you attach, so they have everything they need to work.
Fixed resumed CLI auth attempts so they’re handled separately and don’t collide.

### ​
Worker provider selection and create-mode fixes

Version 0.14.11 July 24th, 2026

#### ​
New Features

You can now pick the worker provider and model per run with --worker-provider and --worker-model.
Variant status surfaces now show the worker runtime.

#### ​
Bug Fixes

Create-mode workers no longer replace an existing app’s index.html with a standalone page.
The runtime now survives an artifact-invalid rewrite, with fixes to the history list and SSE emit.

### ​
Multi-vendor worker runtimes

Version 0.14.10 July 24th, 2026

Worker runtimes now resolve per request, so we pick the right vendor for each job.
Added preflight checks and a host-path fallback to keep workers running when the primary path isn’t available.

### ​
Preview health and worker error fixes

Version 0.14.9 July 23rd, 2026

Worker failures now show the actual error detail instead of just a code, so you can see what went wrong.
Fixed preview health checks to mark a preview as unhealthy when its upstream keeps returning 5xx errors.

### ​
Agent logins survive restarts

Version 0.14.8 July 23rd, 2026

Agent logins now survive process death. We moved PKCE completion to the proxy, so your login won’t break if the process dies mid-flow.

### ​
Pinterest reference support

Version 0.14.7 July 22nd, 2026

Paste any Pinterest link to use it as a reference. It now works for any link, not just specific ones.

### ​
Variant worker model and logging updates

Version 0.14.6 July 22nd, 2026

#### ​
New Features

All variants now run on a single worker model (Opus everywhere), with fidelity controlling how much effort goes in.

#### ​
Bug Fixes

Fixed a zero state showing up when the directions table actually had rows to display.

#### ​
Improvements

CLI server logs now forward to PostHog, and we added instrumentation for server mode.
Added a guard to catch Supabase auth config drift.

### ​
Fix hidden history rows

Version 0.14.5 July 17th, 2026

Fixed an issue where history rows could disappear. We now dedupe by exact live variant instead of hiding rows by session.

### ​
Variant references and version handshake

Version 0.14.4 July 17th, 2026

#### ​
New Features

You can now vary any persisted variant reference, whether it’s historical or currently active.
Added a version handshake that flags stale project servers and upgrades idle ones when you open a project.

#### ​
Bug Fixes

Projects without an original now boot into the newest past variant.
Fixed noisy stderr output when a healthy MCP server boots.

### ​
Fix Claude Desktop install

Version 0.14.3 July 17th, 2026

Running install claude now sets up Claude Desktop chat again.

### ​
Apply runner and PATH fixes

Version 0.14.2 July 17th, 2026

Fixed the apply runner so it resolves correctly.
GUI-spawned processes now inherit the right PATH from your login shell, so tools resolve as expected.

### ​
MCP registration fixes

Version 0.14.1 July 17th, 2026

We fixed MCP registration so it holds up under npx, and it now registers by default.

### ​
Server-side reference prep and design fidelity control

Version 0.14.0 July 17th, 2026

Variant generation now preps references server-side, so you can go from 0 to 1 with reference-backed results in about two minutes. You can also pick your design fidelity.
The server-owned worker executor is now the default execution path.
Fixed variant references to include project scope.

### ​
Variant references and onboarding carousel

Version 0.13.5 July 15th, 2026

#### ​
New Features

You can now add direct agent references to variants.
Projects without an entry file get a new onboarding carousel to help you get started.

#### ​
Bug Fixes

Fixed idle previews so they show up again when you select a variant.

#### ​
Improvements

Reduced coordinator token load and cut down on worker/poll overhead for variants.

### ​
Worker model controls and variant execution fixes

Version 0.13.4 July 15th, 2026

#### ​
New Features

Claude Code workers now default to Sonnet-5 with medium effort.
Set the model and effort level for individual workers.
Variant workers get their own assigned workspaces.

#### ​
Improvements

Worker briefings are now authored server-side.
Made variant execution deterministic, added latency instrumentation, and fixed provisioning issues.

### ​
Variant benchmarks and install fixes

Version 0.13.3 July 14th, 2026

Added performance measurement for variants so you can see how they stack up.
Fixed Claude Code detection in the desktop app.
Installs now require Node 22 without falling back to older versions.

### ​
Empty state for projects without an entry file

Version 0.13.2 July 11th, 2026

We now show a graceful empty state when a project doesn’t have an entry file, instead of leaving you staring at a broken screen.

### ​
Single-variant support and AI-authored briefs

Version 0.13.1 July 11th, 2026

Variants now generate from AI-authored briefs for more accurate results.
Added support for building a single variant instead of requiring multiple.

### ​
Variant history and draggable panel launcher

Version 0.13.0 July 10th, 2026

#### ​
New Features

Variants now keep a local history, so you can look back at how they’ve changed over time.
Added a draggable Rivet panel launcher you can move wherever you like.
You can now run multiple dev-server previews at once, each pointed at a different target.
Removing a variant now asks for confirmation first, so no more accidental deletes.

#### ​
Improvements

Renamed “Select” mode to “View” mode in the control bar for clarity.

### ​
Compact agent panel and share link fixes

Version 0.12.4 July 6th, 2026

Made the agent panel resizable and more compact, with tighter directions.
Share links now always render, showing a disabled state when they aren’t enabled.

### ​
First-run direction suggestions and UI cleanups

Version 0.12.3 July 4th, 2026

#### ​
New Features

On a first-run open, Rivet now proactively proposes 3 design directions to get you started.
Press P to toggle the side panel.

#### ​
Improvements

Tightened the status-surface copy and dropped the orange CTA.
Renamed the variant copy tooltip from “Copy” to “Copy description”.
Cleaned up the split-pane bar styling.

### ​
Status surfaces and reference connections

Version 0.12.2 July 3rd, 2026

#### ​
New Features

We unified how status surfaces show up across the UI, with a single loader for the building state so things feel consistent.
Design references now run through the local editor, so connectors behave more predictably.

#### ​
Improvements

Direction rows now use Fluid Functionalism tooltips.

#### ​
Bug Fixes

Auth responses no longer leak Rivet credit and spend info.

### ​
Design references dialog

Version 0.12.1 July 2nd, 2026

We added a design references dialog you can open right from the account menu.

### ​
Comment persistence and share link previews

Version 0.12.0 July 2nd, 2026

#### ​
New Features

Comments now stick around until you resolve them, with durable storage so nothing gets lost.
Share links now include social image previews and title-based URLs.
Variant history is now tree-based, so you can replay dev-server directions.

#### ​
Improvements

Moved the directions panel to the left and added a profile footer.
Reworked the footer with persistent comments, resolve actions, and panel cleanup.

#### ​
Bug Fixes

Stopped the auto-apply error loop when an apply gets rejected.
Fixed visual editor variant previews in MCP.
Kept the “directions applying” state visible while it runs.

### ​
Directions panel cleanup and comment fixes

Version 0.11.17 July 1st, 2026

#### ​
Improvements

Removed the Send button and Clear all button from the directions panel footer.
Moved the direction loader inline, to the left of the title.
Moved the variant loader into the right-hand label slot.
Lightened the profile popover surface.

#### ​
Bug Fixes

Fixed keyboard shortcuts and panel controls that felt broken.
Fixed comment marker stacking.

### ​
Comment pin markers and draft actions

Version 0.11.16 June 30th, 2026

Added a pin marker for comments so you can see exactly where they’re anchored.
Added a draft action bar to make working with comment drafts easier.

### ​
Variant building fixes and UI cleanups

Version 0.11.15 June 30th, 2026

#### ​
Bug Fixes

Fixed variant building UX states so they’re more consistent.
Default variant count is now 4, and you can configure it via an environment variable.

#### ​
Improvements

Cleaned up the Share label, profile menu, and menu states for consistency.
Renamed the variants search placeholder to “Search directions”.

### ​
Variant watch recovery and config fixes

Version 0.11.14 June 29th, 2026

#### ​
Bug Fixes

Cancelled variants no longer show up in the Directions panel or history.
Fixed variant watch recovery so it stays stable.
Pending comments and the Clear-all button now stay visible in the design panel.
Faster initial load for the Rivet UI.
The Rivet UI index now refreshes per request.

#### ​
Improvements

PostHog telemetry now routes through a managed Rivet proxy.
Cleaned up sandbox failure output during install.

### ​
Protected config fixes

Version 0.11.13 June 25th, 2026

Fixed MCP failing when writing protected editor config files.

### ​
Parallel Vary and Apply with instant placeholders

Version 0.11.12 June 24th, 2026

#### ​
New Features

You can now run Vary and Apply in parallel, with instant placeholders so you don’t have to wait around. Who said designers couldn’t multi-task?

#### ​
Bug Fixes

Fixed comment UX, worktree directory handling, preview scoping, and the stale-watcher banner across all agent hosts.

### ​
Connectors redesign and comment draft fixes

Version 0.11.11 June 22nd, 2026

#### ​
New Features

Redesigned the connectors dashboard as a card grid.
Land on the connectors screen right after you sign in.
Added a stop-motion logo animation to the sign-in screen.
Nested routes now work in the Rivet preview iframe.

#### ​
Bug Fixes

Fixed comment drafts closing when you selected text or double-clicked in the textarea.
Fixed the preview holding page so it loads when no upstream is bound.

#### ​
Improvements

Raised the variant count cap to 12.

### ​
Variant fixes and cleaner variant lists

Version 0.11.10 June 20th, 2026

#### ​
Bug Fixes

Fixed text getting selected while you drag directions.
Fixed variant routing in the static editor.
Static HTML previews now start directly instead of stalling.

#### ​
Improvements

Trimmed the subtitles in variant lists for a cleaner look.

### ​
Share variant canvases and auto-apply comments

Version 0.11.9 June 18th, 2026

#### ​
New Features

You can now share variant canvases with others.
Comments auto-apply when you submit, with new progress and stall indicators so you can see what’s happening.

#### ​
Improvements

Install once with a single rivet install for all agent harnesses.
After install, we now open the Rivet sign-in page instead of jumping straight to Google.

#### ​
Bug Fixes

Fixed variant preview readiness selection.

### ​
Variant preview rendering fix

Version 0.11.8 June 17th, 2026

Fixed static variant previews so libraries like p5 and three.js now render correctly.

### ​
Variant scope and instant Vary skeletons

Version 0.11.7 June 17th, 2026

#### ​
New Features

Variants now preserve the full page scope when you make changes.
Hit Vary and you’ll see skeleton directions show up right away, no waiting around.

#### ​
Bug Fixes

Fixed MCP stdio logs getting routed to the wrong place; they now go to stderr.

### ​
Variant assets and MCP sign-in prompts

Version 0.11.6 June 17th, 2026

Fixed missing host assets in existing static variant worktrees, so your variants load the way they should.
MCP now prompts you to sign in proactively when needed.

### ​
Show original state in Directions

Version 0.11.5 June 17th, 2026

We now show the original state in the Directions panel, so you can see where things started.

### ​
Fresh variant history path fix

Version 0.11.4 June 16th, 2026

Fixed the variant history path for fresh projects.

### ​
Persistent variant panel and MCP fixes

Version 0.11.3 June 15th, 2026

The variant-directions panel now stays put, with a per-variant action bar so you can act on each variant directly.
Fixed our hosted MCP server branding and made the HTTP transport stateless.
We now record a per-tool MCP transcript for variant benchmark runs.

### ​
Hosted OAuth for MCP

Version 0.11.2 June 15th, 2026

Added a hosted OAuth server for MCP, so connecting is more straightforward.

### ​
Connect Are.na and cleaner integrations

Version 0.11.1 June 15th, 2026

Connect your Are.na account with the new authenticated integration.
Cleaned up the integrations UX.

### ​
Browser evidence for URL-based designs

Version 0.11.0 June 14th, 2026

#### ​
New Features

Browser agents now render reference URLs as design evidence, so you can see exactly what the agent pulled from a source.
Codex supports inline variant reference images.

#### ​
Improvements

URL source plans now require browser evidence before they’re built.
We now preserve your raw context when planning variant sources.
Static previews now validate assetBase references.

### ​
Auto-start dev servers and MCP OAuth

Version 0.10.9 June 12th, 2026

#### ​
New Features

Agents now auto-start your project’s dev servers, so previews are ready to go.
Added native OAuth for MCP with HTTP transport, making Connect setup simpler.
Terminal variant sessions can now kick off new runs.

#### ​
Bug Fixes

Fixed the desktop bundle pipeline so releases build correctly.
Selected variants now open full-screen as expected.
Cleaned up text rendering on dark surfaces.

#### ​
Improvements

Tightened design QA gates for variants.

### ​
Unified variant controls and a component gallery

Version 0.10.8 June 9th, 2026

#### ​
New Features

We unified the explore and refine variant controls, so you manage everything from one place.
Added a Pinterest connect link right in the variant flow.
Added a Storybook component gallery for browsing your components.

#### ​
Bug Fixes

Variant previews now start on a free port instead of colliding with another one.

### ​
Connect Pinterest and variant fixes

Version 0.10.7 June 8th, 2026

#### ​
New Features

Connect Pinterest to pull in design context for your projects.

#### ​
Bug Fixes

Fixed dev-server variant comments routing to the wrong place, stopped duplicate tabs from opening, and fixed the toolbar z-index.
Fixed deleted-direction aborts, click-to-arm previews, and static previews in existing mode.
Smoothed out the boot loader, cutting jitter and the white flash.
Kept the dashboard OAuth redirect exact.

### ​
Variant row hover fix

Version 0.10.6 June 6th, 2026

Fixed an issue where row hover actions would stick around after you clicked in variants.

### ​
Redesigned Directions list

Version 0.10.5 June 6th, 2026

We redesigned the Directions list into a unified table. You can now edit names inline, copy or remove entries, and search through them.
Fixed an issue where static preview edits weren’t preserved in MCP.

### ​
Remove variants and a new table UI

Version 0.10.4 June 4th, 2026

You can now remove a variant you no longer need.
We redesigned the variant view with a new table UI.
Fixed theming for the DesignMD external viewer.

### ​
Variant start fix

Version 0.10.3 June 4th, 2026

Fixed an issue where starting variants could hang. We now bound worktree provisioning so it completes reliably.

### ​
Comment refinements across multiple previews

Version 0.10.2 June 3rd, 2026

#### ​
New Features

Added Generative Editor Interfaces (behind a flag) for controls.
You can now refine comments across multiple previews at once.
Added support for comments on static preview variants.

### ​
New themes and configurable terminal runners

Version 0.10.1 June 3rd, 2026

#### ​
New Features

Added a new visual theme across Rivet’s UI, including a refreshed Directions panel, right-hand panel, and profile avatar.
You can now configure which terminal runner the agent uses when applying changes.

### ​
Deploy prototypes to a shareable link

Version 0.10.0 June 2nd, 2026

You can now deploy a selected prototype to a shareable link. Pick a prototype, deploy it, and send the link to anyone you want to share it with.

### ​
Variant tweaks and MCP login

Version 0.9.10 June 2nd, 2026

#### ​
New Features

Added MCP login tools, so authentication now works directly through MCP.

#### ​
Improvements

Simplified the variant kickoff copy and cleaned up panel headers.
Removed the approval gate when starting variants.

#### ​
Bug Fixes

Fixed preview pinning for variants.
Split view now respects your selected static preview when falling back.

### ​
Zero-to-one variant fix

Version 0.9.9 June 1st, 2026

Fixed an issue where zero-to-one projects could end up with a nested .rivet/ folder.

### ​
Start zero-to-one variants outside git

Version 0.9.8 June 1st, 2026

#### ​
New Features

You can now start zero-to-one variants outside of git, including from empty or HTML-only folders.
Static preview commits now hand off cleanly and pull in sibling assets.

#### ​
Improvements

Set Opus 4.8 as the default desktop model.
Cleaned up frontend selection and preview behavior.

### ​
Comments and visual editing across variants

Version 0.9.7 May 29th, 2026

#### ​
New Features

You can now leave comments and make visual edits across variants in split view.
Reference other variants as context when writing a comment.

### ​
Drag variants to split the preview

Version 0.9.6 May 28th, 2026

Drag a variant card to split the preview and compare side by side.
Attach videos to use as a motion brief source for variants.
Attach images to use as a design source in the 0→1 variant flow.

#### ​
Bug Fixes

Fixed variant history artifacts not showing up for existing projects.
Fixed the preview iframe getting stuck on about:blank in CLI mode.

### ​
Variant history and Claude Opus 4.7

Version 0.9.5 May 27th, 2026

Generated variants now persist locally so you can browse your history.
Claude Opus 4.7 is the new default model.
Fixed an issue where CSS and JS could be lost when a variant’s static preview was a full HTML document.
Fixed MCP tool schema typing.

### ​
Zero-to-one variant fixes and improvements

Version 0.9.4 May 26th, 2026

#### ​
New Features

Agents now have shell access in agent-mod via bypassPermissions.
Add URL inspiration references in MCP, including follow-up URLs.

#### ​
Bug Fixes

Variant diffs now apply server-side on commit, with failures surfaced when sending to agent.
Unblocked zero-to-one sessions and added meaningful variant names.
Fixed variant previews and static project support.
Simplified the MCP awaiting-agent hint copy.
Aligned the desktop sidebar and account menu with the Rivet theme.

#### ​
Improvements

Consolidated the 0→1 variants flow with vite_app routing and history preservation.

### ​
Zero-to-one variant improvements

Version 0.9.3 May 18th, 2026

#### ​
New Features

Generate HTML and CSS previews for zero-to-one variants.
Trigger variants directly from comments in MCP sessions.
Unified start_variants flow that handles both existing projects and zero-to-one.
Pull design context from inspiration links via DESIGN.md extraction (with caching).

#### ​
Improvements

Reworked control bar shortcuts and panel toggle.
Each project now runs in its own isolated runtime, with a cleaner preview UX.
Simplified the zero-to-one flow by removing the refine step and design catalog.

#### ​
Bug Fixes

Stopped proxy errors from spamming PostHog as logger errors.
Desktop builds now ship the DESIGN.md catalog correctly.

### ​
Release notes bundled with desktop builds

Version 0.9.2 May 12th, 2026

Fixed an issue where the release notes catalog wasn’t properly packaged with desktop builds.

### ​
Claude Desktop as an install target

Version 0.9.1 May 12th, 2026

You can now install to Claude Desktop as an editor target.

### ​
MCP-first variants and desktop Create App flow

Version 0.9.0 May 11th, 2026

#### ​
New Features

MCP-first variants are here, making variant generation flow through MCP.
Added a Create App flow on desktop so you can spin up new projects without leaving the app.

#### ​
Bug Fixes

Fixed the CommandBar send button not showing in MCP, and the X button getting stuck during generation.

#### ​
Improvements

Variant requests are lighter now — we dropped computedStyles from the payload for faster generations.

### ​
Chat button in the control bar

Version 0.8.7 May 5th, 2026

Added a chat button with a pending count to the control bar.
Fixed a PostHog issue that was spamming $create_alias events on every process start.

### ​
Cmd+Z undo fix

Version 0.8.6 May 3rd, 2026

Fixed an issue where Cmd+Z could undo your last commit. It won’t do that anymore.
Git UI is now gated behind a feature flag across desktop and MCP.

### ​
Variant improvements

Version 0.8.5 April 30th, 2026

Variants got UX polish, performance improvements, and better persistence.

### ​
Faster variant directions

Version 0.8.4 April 28th, 2026

#### ​
New Features

Variant direction generation is 3x faster and more reliable.

#### ​
Bug Fixes

Fixed Cmd/Ctrl+C and Cmd/Ctrl+V being intercepted by mode shortcuts, so copy/paste works as expected.
Removed the loading spinner that appeared before selecting a project on desktop.
Stopped CLI stderr output from being logged as errors.

### ​
Desktop startup improvements and comment hover fixes

Version 0.8.3 April 24th, 2026

Comments now show different hover overlays depending on what you’ve selected.
Fixed the variants button.
Now we save how to start your projects in Rivet desktop. After Rivet’s agent figures out what commands to run to start your project, then it saves it for future user to save you time

### ​
Variant worktrees and chat streaming fixes

Version 0.8.2 April 22nd, 2026

#### ​
New Features

Variants now run in worktrees, so you can work on multiple variants in parallel without stepping on your own toes.
Variants persist across refreshes. Reload the page and they’ll still be there.

#### ​
Bug Fixes

Chat summaries no longer get truncated, and streaming feels smoother.
Fixed iframe scrolling getting blocked in edit and comment mode.

### ​
Default model switched to Opus 4.6

Version 0.8.1 April 21st, 2026

Switched the default model to Claude Opus 4.6.
Minor UI polish.

### ​
Variant carousel redesign

Version 0.8.0 April 21st, 2026

#### ​
New Features

Redesigned the variant carousel into a compact pill that shows one variant at a time.
Try Rivet in your browser at demo.rivet.design.

#### ​
Improvements

Desktop startup is more reliable, with a redesigned disconnect screen.

#### ​
Bug Fixes

Fixed a signup regression and various desktop UX issues.

### ​
MCP interface updated with new layout and change monitoring

Version 0.7.1 April 12th, 2026

Redesigned the MCP interface to remove the chat panel, giving it a cleaner, more focused layout.
Added monitoring for changes so you can track updates as they happen.

### ​
Eyedropper tool, drag-to-select comments, and bug fixes

Version 0.7.0 April 12th, 2026

#### ​
New Features

Added an eyedropper tool so you can sample colors directly from your canvas.
You can now drag to free-select multiple comments at once.

#### ​
Bug Fixes

Fixed Cmd+Z so native undo works correctly during inline text editing.
Fixed an issue with variant workflow stability and apply gating.
Cleaned up MCP tool call handling.
Fixed element targeting context for more accurate selections.
Added a Cmd+Return keyboard hint to the comment submit button so it’s easier to discover.

### ​
Desktop comment variants and image compression

Version 0.6.13 April 9th, 2026

We now compress uploaded images before sending them to the API, preventing errors caused by hitting size limits.
Fixed a bug where pressing Escape could close Rivet while you still had unsaved draft comment content.
Fixed an issue with text highlighting during inline editing - the mouse overlay was interfering with pointer events.
Desktop now has full parity with web for comment variants: generation, carousel preview, and applying changes all work as expected.

### ​
Bug fixes and input improvements

Version 0.6.12 April 8th, 2026

Fixed spacing in the failed onboarding action step.
Fixed the comment draft shake animation.
Fixed Enter to add a new line in text inputs, with Cmd+Enter to submit.
Fixed an auto-updater issue that was causing blockmap 404 errors during downloads.

### ​
Timeout support added

Version 0.6.11 April 4th, 2026

Added timeout handling to keep agent runs from hanging indefinitely.

### ​
Bug fixes and telemetry improvements

Version 0.6.10 April 3rd, 2026

Fixed an issue where the close button in the panel header wasn’t showing when git info was unavailable.
Fixed long file paths overflowing the width of chat messages.
Improved agent failure telemetry to capture more detail when things go wrong.

### ​
Pending comments saved locally, default model updated

Version 0.6.9 April 2nd, 2026

We now save pending comments to local storage, so your in-progress comments aren’t lost if you navigate away.
Changed the default AI model to Claude Opus 4.6.
Reduced noisy error logs from transient proxy and iframe issues, so error reporting is cleaner and more useful.

### ​
Bug fixes and error reporting improvements

Version 0.6.8 March 30th, 2026

Fixed an issue where hitting the Rivet credit limit showed a generic error. You’ll now see a clear message explaining what actually happened.
Fixed image layout in composers so images are properly constrained and don’t overflow.

### ​
More options to start Rivet from desktop

Version 0.6.7 March 28th, 2026

If the development server for your existing project is already running, you can now enter the port this is running on and Rivet will connect directly to the server.

### ​
Drag images into chat and comments

Version 0.6.6 March 27th, 2026

Added native image support so you can drag images directly into chat and comments.
Press Escape to exit comment mode.

### ​
Support ticket reporting and agent run traceability

Version 0.6.5 March 26th, 2026

You can now report support tickets directly from the product.
Added end-to-end traceability for agent runs on desktop and MCP, so you can follow what an agent did from start to finish.
Fixed an issue where literal \n characters were showing up as text in the element inspector chat instead of being handled as line breaks.
Polished the pending changes item UI with better alignment and cleaner styling.

### ​
Bug fixes

Version 0.6.4 March 24th, 2026

Fixed an issue where the preview would go blank or show as unavailable, so you no longer get stuck on an empty screen.

### ​
Inline pending changes in chat composer

Version 0.6.3 March 23rd, 2026

Pending changes now appear inline in the chat composer, with expand/collapse and quick remove controls.
Added an MCP uninstall command.

### ​
Bug fixes

Version 0.6.2 March 20th, 2026

Sidebar state now persists correctly between sessions.

### ​
Control bar redesign and icon updates

Version 0.6.1 March 20th, 2026

Redesigned the control bar with a cleaner layout.
Migrated all icons to a new icon set with bolder styling.

### ​
Bug fixes and UX improvements

Version 0.6.0 March 19th, 2026

We connected Rivet’s chat to your coding agent when running with MCP. This means it’s easier to stay in context when making design changes.
Removed background colors from element selection box model overlays.
Fixed a bug where draft comments weren’t dismissed when switching away from comment mode.

### ​
Comment mode is now the default

Version 0.5.14 March 16th, 2026

Comment mode is now the default when you open a project, with tabs reordered to Comments, Design, and View.
Refined the comment apply flow, status summaries, and chat UX to make reviewing and applying comments smoother.
Removed framework icons from project list entries.
Fixed onboarding scaffolding to be more robust with better error reporting on desktop.
MCP install now shows a welcome message after setup.

### ​
Infinite Rivets

Version 0.5.13 March 13th, 2026

#### ​
New Features

You can now run multiple Rivet sessions at the same time from different coding agents. Who said designers couldn’t multi-task too?

### ​
Attach images to comments

Version 0.5.11 March 13th, 2026

#### ​
New Features

We added support for uploading images as references in comments.
Set up with AI is now better at installing dependencies like yarn and node for you if they’re not already there.

#### ​
Bug Fixes

Fixed the chat token picker trigger, changing it from / to @ so you’re less likely to accidently trigger it.
We made Rivet ports dynamic and conflict-safe, eliminating port collision issues when running multiple instances.
Fixed the desktop release build incorrectly loading the Vitest config.

### ​
Improvements

Version 0.5.10 March 11th, 2026

Made Claude skill setup more reliable by automatically creating the skills folder and improving error messages when writing skill files.
Updated the npm README so only the Claude MCP install command uses ‎@latest, reducing the chance of version mismatches.

### ​
Smarter Installs

Version 0.5.9 March 11th, 2026

Added a rivet update command and switched installs to always use @latest, keeping your tools up to date automatically.

### ​
Use Rivet in Claude, Cursor, and Codex

Version 0.5.8 March 11th, 2026

Added Claude as an invokable skill in the MCP workspace.
Added support for Cursor and Codex in MCP.
Fixed a server hang issue by properly closing active sockets on shutdown.

### ​
Bug fixes

Version 0.5.7 March 10th, 2026

Fixed the Rivet MCP connection failure by switching to the Claude Code CLI for installation.

### ​
Bug fixes

Version 0.5.6 March 9th, 2026

Fixed an unresponsive Apply button by unifying the apply logic across the UI.
Fixed compatibility with Python 3.12 and newer versions.

### ​
Better desktop UX

Version 0.5.5 March 9th, 2026

Added a “See changes” link to the update version notification so you can review what’s new before updating.
The desktop app needed love. We shipped more polish to the gallery view UX and update experience.

### ​
Rivet MCP for Claude Code

Version 0.5.4 March 8th, 2026

#### ​
New Features

Added a Rivet MCP server for Claude Code, enabling AI agent integration directly from your workflow.
Added a npx rivet install quickstart command to simplify MCP setup.

#### ​
Improvements

Chat input drafts now persist across tab switches and element selections, so you never lose your work mid-conversation.
Removed the noisy “no component file found” warning while keeping your element selected without file context.
Centralized LLM prompts for more consistent AI behavior across the product.
Improved token validation logging and config handling for more reliable connections.

#### ​
Bug Fixes

Fixed tool call progress text being truncated in the chat panel.
Fixed a layout shift caused by the update download ellipsis toast.

### ​
Claude agents are faster

Version 0.5.3 March 5th, 2026

It’s now on order of 2x faster to make changes in Rivet thanks to some better context management we’ve implemented.
Fixed a few bugs with comments.
Better event tracking so we can improve the product faster for you!

### ​
Platform improvements

Version 0.5.2 March 3rd, 2026

Better telemetry on the cost and latency of agent sessions in Rivet.

### ​
Padding & margin UX

Version 0.5.1 March 2nd, 2026

Simpler UX for changing padding & margin, with real-time previews of your changes.
Lots of comments polish based on early feedback and usage.

### ​
Comments

Version 0.5.0 March 2nd, 2026

You can now make more precise visual changes faster with comments. Think of it as a new way to share design feedback, but with the AI agent you’re collaborating with. We think this can help designers iterate faster across more problems at once.
We added Claude Haiku 4.5 to the list of supported Claude models.

### ​
UX polish to chat

Version 0.4.7 March 1st, 2026

New keyboard shortcut! Press Command return to apply any design changes
Fixed issues with how Rivet shows selected elements after repositioning and saving
Fixed an issue where chat history was wiped after leaving the tab and returning.
More observability tools to help us build you a better product

### ​
Bug fixes

Version 0.4.6 February 27th, 2026

Fixed an issue where the desktop app ignored your custom port setting when scanning for available ports.

### ​
Gradients

Version 0.4.5 February 26, 2026

Create gradients in the editor now!
Accurate detection of gradients in existing projects

### ​
More Claude models

Version 0.4.4 February 26, 2026

Use Claude Sonnet 4.6 by default in Rivet now, with the option to switch to Opus 4.6 if you’d like to.
Persisted chat session and messages when you deselect an element, so you no longer lose your conversation context.
Added download progress when downloading a new update.

### ​
Improvements to resizing elements

Version 0.4.3 February 25, 2026

Resizing feels more fluid now. You can drag from anywhere on the element to make the change.
Added better error tracking with analytics from Sentry and Posthog to help us catch and fix issues before you hit them!

### ​
Community support

Version 0.4.2 February 24, 2026

The welcome email to new users now includes a Discord invite link.
Links in the platform for joining the Rivet discord from the help center in the desktop app.

### ​
Bug fixes

Version 0.4.1 February 23, 2026

Increased agent timeout limit when checking whether a user has run out of Rivet credits or not. If they have, we show a helpful message that alerts them and helps them upgrade.

### ​
Switch branches and better chat UX

Version 0.4.0 February 22, 2026

#### ​
New Features

Chat input now includes a stop button to cancel in-progress responses and a shimmer loading indicator for a smoother experience.
Branch switcher has been improved for faster, easier navigation between branches.

#### ​
Improvements

Pull request descriptions are now generated by the LLM, saving you time when submitting code changes.

#### ​
Bug Fixes

Credit exhaustion errors now surface immediately instead of causing the app to hang.
Usage limit hits are now properly flagged so you are always aware of your account status.
Fixed content clipping into the macOS title bar in the desktop app.

### ​
Live Resize Dimensions and Undo Support

Version 0.3.0 February 19, 2026

#### ​
New Features

Canvas elements now display live width and height values while being resized, giving you real-time size feedback.
Undo local design changes instantly using Cmd+Z.

#### ​
Bug Fixes

Fixed handling of fill-opacity in overlay animation to ensure accurate visual rendering.

### ​
Core visual editor improvements

Version 0.2.16 February 18, 2026

#### ​
Improvements

Git errors like commit or pull request failures now appear as toast notifications instead of inline red text, making them easier to notice and dismiss.
Stroke color values in the element inspector are now shown in hex format.
Faster initial load times.
Refined overlay transitions and selection state for a smoother experience.s

### On this page

Variant output fixes
Never block clicking on a variant
Automatic CLI updates and localized variants
Agent loop and preview fixes
Variant fidelity and CLI editor fixes
Preview frame header fix
Preview recovery and CLI connection fixes
Context assets and CLI auth fixes
Worker provider selection and create-mode fixes
New Features
Bug Fixes
Multi-vendor worker runtimes
Preview health and worker error fixes
Agent logins survive restarts
Pinterest reference support
Variant worker model and logging updates
New Features
Bug Fixes
Improvements
Fix hidden history rows
Variant references and version handshake
New Features
Bug Fixes
Fix Claude Desktop install
Apply runner and PATH fixes
MCP registration fixes
Server-side reference prep and design fidelity control
Variant references and onboarding carousel
New Features
Bug Fixes
Improvements
Worker model controls and variant execution fixes
New Features
Improvements
Variant benchmarks and install fixes
Empty state for projects without an entry file
Single-variant support and AI-authored briefs
Variant history and draggable panel launcher
New Features
Improvements
Compact agent panel and share link fixes
First-run direction suggestions and UI cleanups
New Features
Improvements
Status surfaces and reference connections
New Features
Improvements
Bug Fixes
Design references dialog
Comment persistence and share link previews
New Features
Improvements
Bug Fixes
Directions panel cleanup and comment fixes
Improvements
Bug Fixes
Comment pin markers and draft actions
Variant building fixes and UI cleanups
Bug Fixes
Improvements
Variant watch recovery and config fixes
Bug Fixes
Improvements
Protected config fixes
Parallel Vary and Apply with instant placeholders
New Features
Bug Fixes
Connectors redesign and comment draft fixes
New Features
Bug Fixes
Improvements
Variant fixes and cleaner variant lists
Bug Fixes
Improvements
Share variant canvases and auto-apply comments
New Features
Improvements
Bug Fixes
Variant preview rendering fix
Variant scope and instant Vary skeletons
New Features
Bug Fixes
Variant assets and MCP sign-in prompts
Show original state in Directions
Fresh variant history path fix
Persistent variant panel and MCP fixes
Hosted OAuth for MCP
Connect Are.na and cleaner integrations
Browser evidence for URL-based designs
New Features
Improvements
Auto-start dev servers and MCP OAuth
New Features
Bug Fixes
Improvements
Unified variant controls and a component gallery
New Features
Bug Fixes
Connect Pinterest and variant fixes
New Features
Bug Fixes
Variant row hover fix
Redesigned Directions list
Remove variants and a new table UI
Variant start fix
Comment refinements across multiple previews
New Features
New themes and configurable terminal runners
New Features
Deploy prototypes to a shareable link
Variant tweaks and MCP login
New Features
Improvements
Bug Fixes
Zero-to-one variant fix
Start zero-to-one variants outside git
New Features
Improvements
Comments and visual editing across variants
New Features
Drag variants to split the preview
Bug Fixes
Variant history and Claude Opus 4.7
Zero-to-one variant fixes and improvements
New Features
Bug Fixes
Improvements
Zero-to-one variant improvements
New Features
Improvements
Bug Fixes
Release notes bundled with desktop builds
Claude Desktop as an install target
MCP-first variants and desktop Create App flow
New Features
Bug Fixes
Improvements
Chat button in the control bar
Cmd+Z undo fix
Variant improvements
Faster variant directions
New Features
Bug Fixes
Desktop startup improvements and comment hover fixes
Variant worktrees and chat streaming fixes
New Features
Bug Fixes
Default model switched to Opus 4.6
Variant carousel redesign
New Features
Improvements
Bug Fixes
MCP interface updated with new layout and change monitoring
Eyedropper tool, drag-to-select comments, and bug fixes
New Features
Bug Fixes
Desktop comment variants and image compression
Bug fixes and input improvements
Timeout support added
Bug fixes and telemetry improvements
Pending comments saved locally, default model updated
Bug fixes and error reporting improvements
More options to start Rivet from desktop
Drag images into chat and comments
Support ticket reporting and agent run traceability
Bug fixes
Inline pending changes in chat composer
Bug fixes
Control bar redesign and icon updates
Bug fixes and UX improvements
Comment mode is now the default
Infinite Rivets
New Features
Attach images to comments
New Features
Bug Fixes
Improvements
Smarter Installs
Use Rivet in Claude, Cursor, and Codex
Bug fixes
Bug fixes
Better desktop UX
Rivet MCP for Claude Code
New Features
Improvements
Bug Fixes
Claude agents are faster
Platform improvements
Padding & margin UX
Comments
UX polish to chat
Bug fixes
Gradients
More Claude models
Improvements to resizing elements
Community support
Bug fixes
Switch branches and better chat UX
New Features
Improvements
Bug Fixes
Live Resize Dimensions and Undo Support
New Features
Bug Fixes
Core visual editor improvements
Improvements

---
## Images

![Gradients@2z](images/01_gradients_2z.png)
![Image](images/02_image-2.png)
![Image](images/03_image-4.png)
![Rivet MCP](images/04_integrations.png)
![Comments](images/05_padding-margin_2x.png)
![Comments](images/06_comments.png)
![Chat](images/07_chat_2x.png)
![Switcher](images/08_switcher.png)
