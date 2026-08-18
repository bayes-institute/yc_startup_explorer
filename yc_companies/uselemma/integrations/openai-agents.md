# OpenAI Agents SDK - Lemma

**URL:** https://docs.uselemma.ai/integrations/openai-agents
**Description:** Record OpenAI Agents SDK traces with Lemma

---

### On this page

TypeScript
Python
Root input, output, user, and thread
Flush and shutdown
What Lemma records
Privacy
Debugging

## OpenAI Agents SDK

### ​
TypeScript

Install both packages:

npm install @uselemma/tracing @openai/agents

Register the Lemma processor before running agents. By default, credentials are read from LEMMA_API_KEY and LEMMA_PROJECT_ID:

import { addTraceProcessor } from "@openai/agents";
import { openAIAgents } from "@uselemma/tracing";

addTraceProcessor(openAIAgents());

You can also pass credentials and identity options directly:

addTraceProcessor(
  openAIAgents({
    apiKey: process.env.LEMMA_API_KEY,
    projectId: process.env.LEMMA_PROJECT_ID,
    baseUrl: process.env.LEMMA_BASE_URL,
    metadata: { service: "support" },
    threadIdKey: "threadId",
    userIdKey: "userId",
  }),
);

### ​
Python

Install the Python extra:

pip install "uselemma-tracing[openai-agents]" openai-agents

Register the Lemma processor before running agents. By default, credentials are read from LEMMA_API_KEY and LEMMA_PROJECT_ID:

from uselemma_tracing import instrument_openai_agents

instrument_openai_agents()

You can also pass credentials and identity options directly:

import os

from uselemma_tracing import instrument_openai_agents

instrument_openai_agents(
    api_key=os.environ["LEMMA_API_KEY"],
    project_id=os.environ["LEMMA_PROJECT_ID"],
    base_url=os.getenv("LEMMA_BASE_URL", "https://api.uselemma.ai"),
    metadata={"service": "support"},
    thread_id_key="thread_id",
    user_id_key="user_id",
)

### ​
Root input, output, user, and thread

Both TypeScript and Python processors promote the same root fields on the Lemma trace:

Field	Source
Root input	First generation/response messages — last user message content
Root output	Last successful generation/response output
Root error	Hard errors on terminal span types (agent, task, guardrail, custom) — not recovered soft tool errors
threadId / thread_id	OpenAI Agents group_id, then configurable metadata key
userId / user_id	Metadata (userId, user_id, or resourceId by default; override with userIdKey / user_id_key)

Soft tool failures (isError / is_error / Mastra error: true) mark the tool span as ERROR without failing the root when a later generation succeeds.

### ​
Flush and shutdown

Call forceFlush() / force_flush() (or shutdown()) to finalize any still-open traces exactly once. A later onTraceEnd / on_trace_end for a flushed trace is a no-op, so spans are never duplicated in the append-only ingest store.

const processor = openAIAgents();
addTraceProcessor(processor);
// ...
await processor.forceFlush();

from uselemma_tracing import openai_agents

processor = openai_agents()
# register processor, run agents...
processor.force_flush()

### ​
What Lemma records

OpenAI Agents event	Lemma record
Trace start/end	One Lemma trace named from the OpenAI Agents trace, with root I/O and timing from span bounds
Generation or response span	Generation with model, input, output, timing, and OpenAI span attributes
Function span	Tool call with tool name, input, output or error, timing, and parent ID
Other span types	Regular span with OpenAI trace/span fields preserved in attributes

OpenAI Agents trace group_id is recorded as the Lemma thread id, so runs in the same conversation stay grouped.

### ​
Privacy

The integration records prompts, tool inputs, tool outputs, and model output by default. Disable input/output recording when you need structure and timings without payload contents. When recordOutputs / record_outputs is false, root error status is kept but the message is redacted to "error".

addTraceProcessor(openAIAgents({ recordInputs: false, recordOutputs: false }));

from uselemma_tracing import instrument_openai_agents

instrument_openai_agents(record_inputs=False, record_outputs=False)

### ​
Debugging

Use debug mode to confirm spans are arriving live and nested under the expected parent:

import { enableDebugMode } from "@uselemma/tracing";

enableDebugMode();

from uselemma_tracing import enable_debug_mode

enable_debug_mode()

Look for span started and span ended logs. Tool/function spans should include the generation or agent span ID as parentId in TypeScript or parent_id in Python.
