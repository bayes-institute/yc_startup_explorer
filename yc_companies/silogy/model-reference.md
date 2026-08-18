# Choose your model | Viv Documentation

**URL:** https://docs.silogy.io/model-reference
**Description:** Viv is an AI agent for digital verification by Silogy. It automatically debugs failing test cases in hardware designs by analyzing RTL code, testbenches, logs, and waveforms to find the root cause of bugs.

---

## Choose your model

### How to update the model​

The models used by Viv are set in the config file at $HOME/.viv/config.json. The Viv debugging agent and the chat functionality use the fields llm.models.agent and llm.models.chat respectively. For example:

{
  "llm": {
    // ... other fields ...
    "provider": "vllm",
    "models": {
      "agent": "meta-llama/llama-4-maverick",
      "chat": "meta-llama/llama-4-maverick"
    }
  }
}

After you change the model in this file and save it, your new model choice will take effect in subsequent Viv runs. This file is fully documented in the configuration reference.

### Default models by provider​

All information is current as of Viv version 0.2.12.

Provider	List of available models	Default agent model if not specified	Default chat model if not specified
openai	All snapshots and aliases listed at https://platform.openai.com/docs/models which support the Responses API. For example: gpt-5.4 or gpt-5.4-2026-03-15.	gpt-5.4	gpt-5.4
claude	All model API IDs and aliases listed at https://platform.claude.com/docs/en/about-claude/models/overview. For example: claude-opus-4-6 or claude-sonnet-4-6.	claude-sonnet-4-6	claude-sonnet-4-6
claudecode	Whatever models your local claude CLI is authorized for. Viv passes the model name through unchanged.	claude-sonnet-4-6	claude-sonnet-4-6
vllm	Depends on which provider you've chosen, which you can do via base_url. The model name is provided as the model key in the JSON payload sent to the chat completion API. For example, if you've started the server with vllm serve NousResearch/Meta-Llama-3-8B-Instruct, then use NousResearch/Meta-Llama-3-8B-Instruct.	N/A	N/A

NOTE

viv knowledge add-spec routes PDFs through a vision-LLM ingest path by default when the configured provider supports vision. All defaults above are vision-capable. If you're on vllm with a text-only model, Viv falls back to the heuristic pdfjs extractor automatically; you can also force this with --producer=heuristic or by setting knowledge_pdf_producer: "heuristic" in config.json. See PDF producer routing for details.
