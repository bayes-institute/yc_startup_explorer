# LangGraph - Lemma

**URL:** https://docs.uselemma.ai/integrations/langgraph
**Description:** Record LangGraph graph runs with Lemma callback handlers

---

### On this page

TypeScript
Python
What Lemma records
Debugging

## LangGraph

### ​
TypeScript

Install LangGraph and the Lemma SDK:

npm install @uselemma/tracing @langchain/langgraph

Pass langGraph() in the graph invoke config:

import { StateGraph, START, END } from "@langchain/langgraph";
import { langGraph } from "@uselemma/tracing";

type GraphState = {
  input: string;
  output?: string;
};

const graph = new StateGraph<GraphState>()
  .addNode("answer", async (state) => ({
    output: `You said: ${state.input}`,
  }))
  .addEdge(START, "answer")
  .addEdge("answer", END)
  .compile();

export async function callGraph(userMessage: string) {
  const result = await graph.invoke(
    { input: userMessage },
    {
      callbacks: [
        langGraph({
          apiKey: process.env.LEMMA_API_KEY,
          projectId: process.env.LEMMA_PROJECT_ID,
          agentName: "support-graph",
        }),
      ],
    },
  );

  return result.output;
}

### ​
Python

Install the optional extra:

pip install "uselemma-tracing[langgraph]" langgraph

Pass langgraph() in the graph invoke config:

import os
from typing_extensions import TypedDict
from langgraph.graph import END, START, StateGraph
from uselemma_tracing import langgraph


class GraphState(TypedDict):
    input: str
    output: str


def answer(state: GraphState):
    return {"output": f"You said: {state['input']}"}


graph = (
    StateGraph(GraphState)
    .add_node("answer", answer)
    .add_edge(START, "answer")
    .add_edge("answer", END)
    .compile()
)


def call_graph(user_message: str):
    result = graph.invoke(
        {"input": user_message},
        {
            "callbacks": [
                langgraph(
                    api_key=os.environ["LEMMA_API_KEY"],
                    project_id=os.environ["LEMMA_PROJECT_ID"],
                    agent_name="support-graph",
                )
            ]
        },
    )
    return result["output"]

### ​
What Lemma records

LangGraph callback	Lemma record
Root graph run	One owned Lemma trace (default name langgraph-agent) with current-turn input from state, final output or root error, thread_id / user_id, wall times
Graph node	Child span with node input, output, timing, and parent ID
LLM or chat model	Generation with normalized messages, structured assistant output, derived provider/model, timing, parent ID
Tool call	Tool span with input, output or soft/hard error, timing, and parent ID
Retriever	Span with query input, output, timing, and parent ID

langGraph() / langgraph() is an explicit LangChain-callback adapter — LangGraph emits LangChain callback events; Lemma does not use a separate LangGraph tracer.

Use langGraph({ recordInputs: false, recordOutputs: false }) in TypeScript or langgraph(record_inputs=False, record_outputs=False) in Python to avoid sending prompts, tool inputs, tool outputs, or model output text while keeping span structure and status.

### ​
Debugging

Enable debug mode while developing to confirm that spans arrive live and parent IDs are attached:

import { enableDebugMode } from "@uselemma/tracing";

enableDebugMode();

from uselemma_tracing import enable_debug_mode

enable_debug_mode()
