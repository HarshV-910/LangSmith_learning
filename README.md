# LangSmith Learning Examples

Small Python examples for learning LangSmith tracing with LangChain and LangGraph. They show how to inspect model calls, chain steps, retrieval, and graph nodes.

## What is LangSmith?

LangSmith helps teams observe and improve applications powered by language models. A trace can show inputs and outputs, intermediate steps, latency, token usage, cost, errors, tags, metadata, and feedback.

Three useful terms:

- **Run:** one component's execution, such as a model call or parser.
- **Trace:** the complete execution of an application flow, made up of runs.
- **Project:** a collection of traces, often grouped by application or environment.

This is useful for finding unexpected model loops and cost increases, diagnosing incorrect answers, and seeing where a RAG pipeline went wrong. In RAG traces, inspect retrieval, context, model output, and timing to investigate issues such as irrelevant results, missing context, hallucinations, or slow steps.

## Examples in this project

| File | What it demonstrates |
| --- | --- |
| `1_simple_llm_call.py` | A basic prompt, model call, and output parser |
| `2_sequential_chain.py` | Chaining a report-generation step with a summary step |
| `3_rag_v1.py` | A basic PDF question-answering pipeline |
| `3_rag_v2.py` | Tracing PDF loading, splitting, and indexing steps |
| `3_rag_v3.py` | Grouping setup and question answering under one parent trace |
| `3_rag_v4.py` | Saving and reusing a local FAISS index |
| `4_agent.py` | An agent with search and weather tools |
| `5_langgraph.py` | A LangGraph essay-evaluation workflow |
| `all_models.py` | Shared model and embedding configuration |

LangChain components appear as runs in a trace. LangGraph represents a workflow as nodes and edges; a full graph execution is a trace and its node executions are runs. LangSmith visualizes the path through the graph. Use `@traceable` from `langsmith` to include your own Python functions as runs, including multiple steps inside one graph node.

## Set up

1. Use Python 3.10 or later and install the dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

   On Windows, activate the environment with `.venv\Scripts\activate`.

2. Copy `.env.example` to `.env` and add the keys for the providers you plan to use. Never publish `.env`.

3. In LangSmith, create an account, create an API key in **Settings → API Keys**, then set `LANGCHAIN_API_KEY`. Set `LANGCHAIN_TRACING_V2=true` and choose a `LANGCHAIN_PROJECT` name to enable tracing. The project uses several model providers; see `all_models.py` for the configured models and fallbacks.

4. Run an example from the project directory, for example:

   ```bash
   python 1_simple_llm_call.py
   ```

   For the RAG examples, provide a PDF named `islr.pdf` in the project directory. It is intentionally excluded from Git; use a document you have permission to use.

## Using LangSmith

LangSmith also supports LLMOps work beyond tracing. In your workspace, look for these areas (menu names can vary):

- **Monitoring:** In project traces and dashboards, review latency, errors, and usage patterns.
- **Alerts:** In alert or monitoring settings, set notifications for conditions such as error or latency thresholds.
- **Evaluation:** In Evaluations, run test examples and compare outputs with expected results or evaluator scores.
- **Prompt experimentation:** In Prompts or the Playground, edit and compare prompt versions against examples.
- **Datasets and annotation:** In Datasets, save example inputs and outputs, then label them for evaluation or training.
- **User feedback:** On a trace's details page, attach ratings or comments to identify helpful and unhelpful responses.
- **Collaboration:** Use workspace and project sharing to work with teammates on traces, prompts, datasets, and evaluation results.

Available features may vary by workspace plan and LangSmith version.
