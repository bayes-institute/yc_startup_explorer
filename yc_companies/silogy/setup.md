# Setup | Viv Documentation

**URL:** https://docs.silogy.io/setup
**Description:** Viv is an AI agent for digital verification by Silogy. It automatically debugs failing test cases in hardware designs by analyzing RTL code, testbenches, logs, and waveforms to find the root cause of bugs.

---

## Setup

### 0. Prerequisites​

Have the following ready before you start:

An x64 Linux machine with glibc version 2.28 or higher.

To ensure that your version of glibc is new enough, run ldd --version. If it is older than 2.28, it's generally possible to run a container with a newer version.

A way of getting a language model API key for one of the following model families. Either direct access from the model creator's API (e.g. api.openai.com) or a third-party cloud provider (e.g. Azure) are supported.

Claude
OpenAI GPT family
Any model running on an OpenAI-compatible server using chat completions endpoint (e.g. OpenRouter)
Any model running on a vLLM server

Alternatively, if you have a Claude Code subscription, you can use the local claude CLI instead of a separate API key. See Using Claude Code as your provider below.

### 1. Install Viv​

curl/npm (fastest)
Tarball
Docker/Podman

Install CLI by running:

curl -fsSL install.silogy.io | bash


This will:

Install Node.js ≥ 22, if it doesn't exist. Node.js is a JavaScript runtime that Viv is built on.
Install the CLI tool from https://www.npmjs.com/package/@silogy/viv

If you don't want to run this script, you can also run these steps manually.

Run viv version to verify installation. Ensure that the Viv version is as expected.

### 2. License and LLM provider credentials setup​

Viv requires a Viv license and LLM provider credentials in order to use. The easiest way to get started is to type:

viv
# or path/to/viv if it's not in your $PATH

The first time you run this command, you'll be prompted to set up a Viv license and LLM configuration. Follow the prompts to get started. Here's what it'll look like:

As you can see in the video, the quickstart process sets up a license key and a model provider API key. You'll also be asked to pick a language for user-facing output (English or Korean) — the agent still reasons in English internally, so this only affects the final bug description and fix steps.

MANUAL SETUP

For more details on how to set up Viv, or to modify your setup after initially setting it up, see the configuration reference.

#### Alternative: use the Claude Code CLI instead of an API key​

If you already use Claude Code, you can have Viv drive the agent through your local claude installation instead of managing an API key. Install claude and run claude login once. You can then select Claude Code in the first-run setup picker, or manually set "llm": { "provider": "claudecode" } in ~/.viv/config.json. Either way, no claude-key.txt is required.

During the setup picker, Viv:

Auto-detects claude on PATH and verifies the install is signed in via a minimal claude -p call.
Prompts for an explicit path if claude is not on PATH, and saves it as llm.claudecode_path in config.json.
Surfaces the claude CLI's own error (e.g. Not logged in · Please run /login) if the sign-in check fails, and lets you retry after running /login in another terminal.

Trade-off: the agent runs with Claude Code's built-in read-only tools (Read, Grep, Glob) rather than Viv's native tool set. For most failing-test workflows this is equivalent; for heavily customized setups the claude provider gives you more control over tools and model selection.

### Appendix: How to create an API key​

Just to make things easier, here's how you create an API key:

#### Create an OpenAI API key​

If you are using OpenAI:

Go to https://auth.openai.com/log-in and sign up.

In the upper right of the screen, click on the gear icon to go to Settings.

If you see "Start building" in the upper right, click on it and fill in your information to create an organization on the OpenAI platform, pressing "I'll do it later" for everything. If you're prompted to create an API key, skip it for now.

Ensure you have sufficient credit: in the left panel, under the Organization heading, click Billing. If you don't have at least a few dollars in your account, add some.

Also in the left panel under Organization, click on "API keys."

Click on "+ Create new secret key."

If you are setting up Viv to use interactively, then under "Owned by," select "You." If you intend for Viv to be called by automation such as CI, choose "Service account" instead.

Give the key a meaningful name and under "Project" select "Default project."

If you chose "Owned by: You" above, set the Permissions to Restricted. Under "Model capabilities," set "Responses (/v1/responses)" to "Write." You do not need to set any other permissions. It should look like this:

Press "Create secret key" to view the secret key. Save this key somewhere secure.

#### Create a Claude API key​

If you are using Claude:

Go to https://platform.claude.com/login and sign up.
Expand the left hand side panel. Under Manage, click Settings.
Go the Billing section, add your payment information, and purchase a few dollars' worth of credits.
Go to the API keys section and click "+ Create key."
Select the Default workspace and give your key a name.
Press "Add" to view the secret key. Save this key somewhere secure.

---
## Images

![OpenAI API key permissions](images/02_openai-permissions-57c0ccc9ea68e2657.png)
