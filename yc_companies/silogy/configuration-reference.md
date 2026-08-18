# Configuration reference | Viv Documentation

**URL:** https://docs.silogy.io/configuration-reference
**Description:** This is an exhaustive reference for manually configuring Viv.

---

## Configuration reference

### config.json​

By default, Viv will expect this file to be located at $HOME/.viv/config.json. It should be a single JSON object with the following keys:

llm: An object with the following key-value pairs:
provider: The model provider type. Should be one of the following values:
openai: OpenAI
claude: Claude
claudecode: Drive the agent via the locally installed claude CLI (the Claude Code tool) instead of calling the Anthropic API directly. Requires the claude binary on PATH; authentication and routing are handled by claude itself, so base_url, query_params, and the API key file are not used. The agent runs with Claude Code's built-in read-only tools (Read, Grep, Glob) plus Viv's MCP servers for waveforms, SystemVerilog, and the knowledge store. If the binary is not on PATH, set claudecode_path (see below).
vllm: A vLLM-compatible model provider. This protocol is similar to but slightly different from the OpenAI API. Note: If you are using vllm, you must supply both models and the base_url below.
base_url: The base URL for the model provider. This is how you choose where your LLM calls should be routed. For example, if the chat completions URL is located at https://example.com/v1/chat/completions, then set "base_url": "https://example.com/v1" here. The default base URLs are:
openai: https://api.openai.com/v1
claude: https://api.anthropic.com. Note that there is no v1; the SDK appends it.
vllm: http://localhost:8000/v1
query_params: Any additional query parameters that are added to the URL. This should be an object with keys and values as strings. These query parameters will be added to all API calls.
models: (optional, except for vllm) An object with the following key-value pairs. Detailed instructions are located in the model reference.
agent: The model that drives the main debugging agent, as well as subagents that perform specific tasks during debugging. For example: "agent": "meta-llama/Llama-3.3-70B-Instruct".
chat: The model that drives the chat function and answers user questions. For example: "chat": "meta-llama/Llama-3.3-70B-Instruct".
reasoning_effort: (optional) Controls how much reasoning the LLM performs. Valid values: fast, balanced, thorough. See Reasoning effort below.
claudecode_path: (optional) Explicit path to the Claude Code (claude) executable. Only used when provider is claudecode. If omitted, Viv resolves claude from your PATH. Set this when the binary is in a non-standard location.
fsdb_reader_paths: A list of strings. The directory path or paths containing FSDB reader libraries for your machine, specifically the files libnffr.so and libnsys.so. Most users will just pass a single directory, which will be: [ "(your Synopsys installation directory)/verdi/(your Verdi version)/share/FsdbReader/linux64" ].
fsdb2vcd_path: (optional) A string. Explicit path to the fsdb2vcd binary, used by the waveform server to decode signal types the FSDB reader cannot handle directly. When omitted, the waveform server discovers fsdb2vcd automatically via PATH, the directory containing the FSDB reader libraries (see fsdb_reader_paths above), or $VERDI_HOME/bin/. Set this only if your fsdb2vcd binary lives somewhere none of those defaults can find. Example: "/opt/synopsys/verdi/X-2025.06-SP1/bin/fsdb2vcd".
rascal_workspace: (optional) A directory path where the waveform server (Rascal) stores its data and logs. When set to a path X, Rascal will use X/data for temporary files and downloads, and X/log/ for its log files (each session creates a timestamped log file like rascal-YYYYMMDD-HHMMSS-PID.log). Directories are created automatically; Viv will report a clear error if the path is not writable. This is useful when the default directory (~/.viv/rascal) is not writable. The --wave-server-logs CLI flag, if provided, overrides the log file location.
quiet: (optional) Boolean. When true, only the latest tool call is shown in the UI instead of all tool calls. Default: false (show all). Can be overridden per-run with --quiet or --no-quiet.
exit_on_finish: (optional) Boolean. When true, Viv exits immediately after analysis completes instead of entering the chat phase. Requires --log-file (-l) or --export-markdown to be specified so results are captured. Default: false. Can be overridden per-run with --exit-on-finish or --no-exit-on-finish.
slang: (optional) Configuration for the SV language server (slang-server), which provides SystemVerilog code intelligence during analysis.
enabled: Boolean. Set to false to disable the language server entirely. Default: true. Can also be disabled per-run with --disable-lsp.
binary_path: (optional) Explicit path to the slang-server binary. If omitted, Viv searches PATH.
args: (optional) Extra CLI arguments for slang-server.
indexing_timeout_ms: (optional) Indexing timeout in milliseconds. Default: 120000.
export_template: (optional) A natural language string describing how Markdown exports should be formatted. When set, both --export-markdown and the /export slash command use an LLM call to format the output according to this template instead of the default format. See Export template below.
knowledge: (optional) Boolean. Controls the persistent project knowledge store. The agent remembers spec locations, block-to-spec mappings, and codebase facts across sessions. Default: true. Set to false to disable. See Knowledge store below.
knowledge_path: (optional) Path to the knowledge store directory. Default: $HOME/.viv/projects/. Override this for CI/CD or container environments where $HOME/.viv/ is ephemeral (e.g., "/mnt/viv-knowledge"). Can also be set via the VIV_KNOWLEDGE_PATH environment variable, which takes priority over this config field.
knowledge_pdf_batch_pages: (optional) Number. Pages per batch on the vision-LLM PDF ingest. Default: 10. The binding constraint on per-batch coverage is the model's self-imposed section-count cap under forced single-tool-call mode, not the output-token budget. Smaller batches mean more outer-loop API calls but each call covers its range completely; larger batches risk in_progress_partial outcomes where the model emits sections for only the first portion of the batch and stops. Raise to 25-50 if a specific model consistently covers the full batch range; lower to 5 if in_progress_partial keeps firing on the default.
knowledge_pdf_batch_timeout_ms: (optional) Number. Wall-clock timeout per agentic batch, in milliseconds. Default: 900000 (15 minutes). The batch fails if the model has not finished within the timeout; the next ingest resumes from the last checkpointed section. Raise this for very large batches on slow models.
knowledge_pdf_confirm_above_tokens: (optional) Number. Projected-input-token threshold that triggers a pre-ingest y/n confirm prompt. Default: 5000000. The prompt fires when the total projected input tokens for the ingest exceed this value; declining returns without touching disk. Pair with --show-cost-estimate to see the projection without arming the prompt.
search_exclude: (optional) A list of glob patterns for directories to exclude from code search. When set, the agent's code_file_finder and regex_code_search tools will skip files matching these patterns. Log search tools (regex_log_search, log_fetcher) are not affected. See Search exclude below.
language: (optional) Output language for the user-facing analysis artifacts (bug description and fix steps). Valid values: en (default), ko (Korean). The agent loop itself continues to reason in English regardless of this setting — only the final summary artifacts switch language. This separation keeps reasoning quality intact, since frontier models still perform best when their chain-of-thought is in English. Can be overridden per-run with --lang en or --lang ko. This setting applies to viv submit only; viv swarm currently produces its synthesized output in English regardless of the language chosen.
git_tool: (optional) Controls the agent's read-only git tool, which lets it inspect repository history (git log, blame, show, diff) to understand when and why a line of code changed. Write and network commands (push, commit, reset, fetch, etc.) are always rejected regardless of the mode. Valid values:
off (default): The git tool is disabled and never offered to the agent.
safe: Only a fixed allowlist of read-only commands runs; anything outside it is rejected. Fully deterministic and never modifies the repository.
full: In addition to the allowlist, commands that are neither clearly read-only nor clearly a write are sent to a quick LLM check that allows them only if they read, and rejects on any doubt. More flexible, but relies on a non-deterministic LLM call.
analysis_timeout: (optional) Wall-clock timeout for the agent analysis loop, in seconds. Default: 1800 (30 minutes). When the limit is reached, the iterative agent (OpenAI/Claude/vLLM providers) finishes with a partial result, and the Claude Code agent surfaces a clear "Analysis timed out after Ns" error instead of the SDK's generic "process aborted by user" message. Increase this when deep investigations on slower models are being cut short. Can be overridden per-run with --analysis-timeout <seconds>.
triage_max_deep_debugs: (optional) Number. The maximum number of representative test cases viv triage deep-debugs before stopping, so a large regression does not attempt to debug every distinct failure. Default: 50. Can be overridden per-run with --max-debugs.
mcp_servers: This key is managed by the viv mcp command. You can skip this key or leave it as the empty array []. Once this has been populated by adding MCP servers, it should not be edited manually.

A typical config.json looks like this:

{
  "mcp_servers": [],
  "fsdb_reader_paths": [
    "/opt/synopsys/verdi/X-2025.06-SP1/share/FsdbReader/linux64"
  ],
  "rascal_workspace": "/my/special/rascal/workspace",
  "quiet": false,
  "exit_on_finish": false,
  "llm": {
    "provider": "vllm",
    "base_url": "https://my-internal-model-server/api/v1",
    "models": {
      "agent": "meta-llama/llama-4-maverick",
      "chat": "meta-llama/llama-4-maverick"
    }
  },
  "export_template": "Format as a JIRA ticket with Summary, Root Cause, and Suggested Fix sections. Use bullet points and keep it under 500 words.",
  "search_exclude": ["**/3PS*", "**/GEN*"]
}

NOTE

You can pass an alternate location for config.json, as well as all other configuration files, using the command-line configuration override options.

### License file​

Depending on your setup, Viv will either use a fixed license (also called a node-locked license) or a floating license. If you're not sure which you're using, it's probably a fixed license.

#### Fixed license​

If you're using a per-machine license, the default expected location for the file is $HOME/.viv/license. The file must contain just the license, with no quotation marks or other formatting except optional whitespace. Set it like so:

# Set a variable with the license key data. The license will be a long string
# that always starts with the characters "eyJh".
VIV_LICENSE_KEY=eyJh...

# Write to the license file
echo $VIV_LICENSE_KEY > $HOME/.viv/license

To ensure the license is valid, run:

path/to/viv license info

This will print something like:

$ viv license info

✓ Valid License

License Information:
  Licensee: Example Corporation
  Email: alice@example.com
  Expires: 12/3/2026 (in 322 days)

#### Floating license​

If you're using a floating license, please reach out to your Silogy point of contact for one-on-one help.

### API key file​

A file containing the API key for your language model server. By default, the file name must be one of openai-key.txt, claude-key.txt, or vllm-key.txt corresponding to your chosen provider. The file must contain just the API key, with no quotation marks or other formatting, for example, sk-proj-....

As with other configuration, you can override the location of this API key file using the --api-key-file <path to key file> command, or pass an API key directly as a string using --api-key <key>.

NOTE

The claudecode provider does not use an API key file. Authentication is delegated to the local claude CLI — sign in once with claude login and Viv will route requests through it.

### Command-line configuration overrides​

Instead of using the default $HOME/.viv/ directory, you can specify alternate paths for configuration files using command-line flags. These flags apply to all Viv commands.

Flag	Description
--config <path>	Path to a config.json file (replaces $HOME/.viv/config.json)
--license <path>	Path to a license file (replaces $HOME/.viv/license)
--api-key <key>	API key value passed directly on the command line
--api-key-file <path>	Path to a file containing the API key

NOTE

--api-key and --api-key-file are mutually exclusive. Use one or the other, not both.

#### When to use command-line overrides​

These flags are useful when:

Running in CI/CD pipelines: Pass secrets and configuration without writing to the filesystem.
Managing multiple projects: Use different configurations for different projects without modifying ~/.viv.
Testing configuration changes: Try a new config without overwriting your current setup.

#### Example usage​

# Use a project-specific configuration
viv submit --artifact-path ./logs \
  --config ./project-config.json \
  --license ./team-license.txt \
  --api-key-file ./secrets/openai-key.txt

# Pass API key directly (useful in CI where secrets are environment variables)
viv submit --artifact-path ./logs \
  --config ./config.json \
  --api-key "$OPENAI_API_KEY"

#### Resolution order​

When determining which configuration to use, Viv checks in this order:

Command-line flags (--config, --license, --api-key, --api-key-file)
Environment variables (OPENAI_API_KEY, ANTHROPIC_API_KEY, GOOGLE_API_KEY, LLAMA_API_KEY, VLLM_API_KEY)
Default files in $HOME/.viv/

### Reasoning effort​

The reasoning_effort field inside llm controls how much reasoning the LLM performs at each step. This is the config-file equivalent of the --effort CLI flag. Valid values are fast, balanced, and thorough.

{
  "llm": {
    "provider": "openai",
    "reasoning_effort": "fast"
  }
}

When no reasoning_effort config or --effort flag is set, Viv uses its built-in defaults tuned for each stage of the analysis (equivalent to balanced). The --effort CLI flag takes priority over the config file setting.

### Export template​

The export_template field lets you customize the Markdown format produced by --export-markdown and the /export slash command. Set it to a natural language description of the format you want, and Viv will use an LLM call to transform the analysis results accordingly.

{
  "export_template": "Format as a JIRA ticket with Summary, Root Cause, and Suggested Fix sections. Use bullet points and keep it under 500 words."
}

When export_template is not set, Viv uses its built-in default format which includes metadata, a bug description, and investigation steps.

If the LLM formatting call fails, the export will fail with an error message indicating that the template was not applied.

### Knowledge store​

The knowledge store gives Viv persistent memory across debug sessions. The agent automatically remembers specification file locations, block-to-spec associations, and codebase observations. On subsequent runs against the same project, the agent starts with this context instead of a blank slate.

The knowledge store is enabled by default. To disable it, set "knowledge": false in your config.json.

#### How it works​

Project detection. Viv automatically identifies the project using the git remote URL. If no git remote is available, the --project <name> flag provides an explicit override.
Bootstrap. On the first run against a new project, Viv scans the code directories for specification files (PDFs, docs in spec/ directories, etc.) and stores their locations.
viv init facts. Running viv init distills its codebase exploration into a layer of project facts (specific modules, interfaces, signals, log fields) that elaborate on the generated VIV.md, and stores them for later viv submit / viv swarm runs to query. These age out like any other fact if the agent never retrieves them.
Session learning. During analysis, the agent can store new knowledge it discovers (spec locations, block-to-spec mappings, codebase facts) using built-in tools.
Consolidation. At the end of each session, high-confidence knowledge is promoted to the core prompt so it's immediately available on the next run.

#### Storage​

Knowledge is stored locally at $HOME/.viv/projects/<project-id>/. No data leaves the customer's machine.

For CI/CD or container environments, override the storage path:

# Via environment variable (highest priority)
export VIV_KNOWLEDGE_PATH=/mnt/viv-knowledge

# Or via config.json
{
  "knowledge_path": "/mnt/viv-knowledge"
}

#### Spec ingest tuning​

The PDF spec digest pipeline has a few knobs in config.json. The defaults are tuned for the common case and you should not need to touch them in normal use.

knowledge_pdf_batch_pages: Pages per agentic-ingest batch. Default: 10. Raise to 25-50 if your model consistently covers the full batch range; lower to 5 if in_progress_partial keeps firing.
knowledge_pdf_batch_timeout_ms: Wall-clock timeout per agentic batch, in milliseconds. Default: 900000 (15 minutes).
knowledge_pdf_confirm_above_tokens: Confirm-prompt threshold on projected input tokens. Default: 5000000.
knowledge_spec_cross_check_sample_size: Post-ingest spot-check sample size. After agentic ingest completes, this many sections are independently scored by the vision-LLM against the source PDF; sub-threshold scores downgrade the spec's quality grade. Capped at 10% of the spec's section count. Default: 5. Set to 0 to disable. The cross-check pass fires before add-spec returns, so an ingest with the default settings makes up to five extra vision-LLM calls and writes a second cross_check line to ~/.viv/cost-events.jsonl alongside the existing digest line.
knowledge_spec_cross_check_threshold: Mean cross-check score (1-10) below which the quality grade is downgraded. Default: 7.

#### Management​

Use viv knowledge to inspect and manage the store. See viv knowledge in the CLI reference for the full list of subcommands.

#### PDF ingest pipeline​

viv knowledge add-spec runs PDFs through the vision-LLM ingest. Each PDF page is rendered to a 200-DPI PNG via pdftoppm, attached as an image block, and the model emits per-section markdown directly. Markdown and plain-text specs take a separate code path that does not need vision — they're extracted via heading detection and run through the same per-section LLM contextualizer that produces the back-of-book index.

A vision-capable model on the active provider — Anthropic Claude 3.5 Sonnet+ and 4.x, OpenAI gpt-4o+ and gpt-5.x with vision, Claude Code on a vision-capable underlying model, or a served vision-capable Llama / vLLM checkpoint.
pdftoppm (from poppler-utils) on PATH.
A configured API key for the active provider.

Any of those missing produces a one-line terminal error and a non-zero exit code. There is no lower-fidelity fallback path — silent degradation to a regex extractor was the previous behavior and is the reason it was removed; ingested content downstream investigations trust must reflect the real source.

#### On-disk shape for the vision-LLM ingest​

The vision-LLM ingest produces <id>.md, INDEX.md, SUMMARY.md, and progress.json artifacts under <spec-sections>/<hash>/, plus two coordination files:

section-ids.ndjson — append-only NDJSON lock file. Each line records the section IDs the first ingest minted; subsequent re-ingests resolve emitted sections against this file before assigning IDs so existing [spec:<hash>:0042-recovery-rcvrlock] citations keep resolving across re-runs. NDJSON tail-truncation tolerance recovers a corrupted last line without breaking earlier records.
.in_progress — sentinel file containing the running ingest's PID. Detected on a second concurrent writer so the user gets a clear "already running" error instead of a torn lock file.

progress.json carries these optional fields: producer (always "agentic" on new writes; legacy "heuristic" journals from pre-removal Viv versions are still read and trip the cross-producer guard so the operator can --force-rescan), agentic_attempt ("ok" / "failed_malformed_json" / "failed_refused" / "failed_stream_cut" / "failed_other"), last_completed_page (the 1-indexed PDF page where the last section finished), and digest_status (mirrors the spec entry's lifecycle marker, including the "in_progress_partial" value). Older progress.json files are read transparently — every field is optional and back-compatible.

The digest_status: "in_progress_partial" value reports a spec whose vision-LLM ingest stopped mid-flight (Ctrl-C, batch timeout) and is not currently running. The spec MCP tools surface this with the partial completed/total counts and the last_completed_page hint so the agent routes content past that page through code_pdf_reader instead of citing a non-existent digest section.

#### Debug logging for spec ingestion​

viv knowledge add-spec runs a per-section LLM digest pipeline that writes a progress.json and per-section .md files under <knowledge_path>/<project-id>/extended/spec-sections/<spec-hash>/. Routine failures (a single section's LLM refusal, a transient progress-write error) are silenced by default so a long ingest doesn't spam stderr. Set VIV_DEBUG_DIGEST=1 to enable a debug stream that surfaces those failures on stderr:

VIV_DEBUG_DIGEST=1 viv knowledge add-spec ./pcie5.pdf

Use this when an ingest "looks like it finished" but a section is missing from the resulting INDEX.md — the debug log shows whether the digest LLM call refused, the term-extract pass failed, or a progress write hit an EIO.

### Search exclude​

The search_exclude field lets you exclude directories from the agent's code search tools. This is useful when your code root contains large directories (e.g., build output, regression results) that slow down searches, especially on NFS-mounted filesystems.

{
  "search_exclude": ["**/3PS*", "**/GEN*"]
}

Each entry is a glob pattern. The patterns are applied to the code_file_finder and regex_code_search tools. Log search tools (regex_log_search and log_fetcher) are not affected, since the log/artifact path is passed separately via --artifact-path and often resides inside a directory that would otherwise be excluded.

When search_exclude is set, the excluded patterns are automatically appended to the agent's tool descriptions so the agent knows which areas are off-limits for code search.

An empty array ([]) or omitting the field entirely means no directories are excluded.

### Special note for Docker/Podman setups​

If you are running Viv inside our container image, the configuration files must be inside the /home/viv-user/.viv directory. We recommend starting the container with a no-op command, copying all necessary files into it, and running Viv using exec. For example:

# Create local configuration directory on the host machine:
mkdir my-viv-config

# Make changes to config.json:
vim my-viv-config/config.json

# Set up Viv license
cat 'eyJ...' > my-viv-config/license

# Set up provider key, for example if you're using OpenAI:
cat 'sk-proj-...' > my-viv-config/openai-key.txt

# Start the container
CONTAINER_ID=$(podman run -d silogy-viv:0.1.0 bash -c 'while true; do sleep 1; done')

# Copy configuration
podman cp ./my-viv-config $CONTAINER_ID:/home/viv-user/.viv

# Test that Viv runs correctly
podman exec -it $CONTAINER_ID viv version
