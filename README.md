<div align="center">

# CrewAI API Lab

**Role handoffs · local tools · structured output**

[Kaggle notebook](https://www.kaggle.com/code/syedasimalishah/crewai-agents-crews-flows-and-tools) · [Open notebook](./crewai-agents-crews-flows-and-tools.ipynb) · [Practical project](#practical-project) · [All 13 workshops](https://github.com/asimali004/ai-engineering-api-notebooks)

[![CrewAI API tree — click to explore](api-tree-preview.svg)](https://asimali004.github.io/ai-engineering-api-notebooks/crewai.html)

**[Launch the interactive API map](https://asimali004.github.io/ai-engineering-api-notebooks/crewai.html)** — expand branches, search sections and inspect the learning tree.

</div>

## What is inside?

| Resource | Description |
| --- | --- |
| [Notebook](./crewai-agents-crews-flows-and-tools.ipynb) | Original version-pinned workshop — clean, runnable source |
| [Live API tree](https://asimali004.github.io/ai-engineering-api-notebooks/crewai.html) | Independently hosted search, branch expansion and node inspection |
| [Offline API tree](./api-tree.html) | Self-contained HTML; download and open in a browser (GitHub renders it as source) |
| [Project](./project.py) | Evidence Review Crew, executable local CLI |
| [Tests](./test_project.py) | Deterministic behavioral assertions and no-network checks |
| [Requirements](./requirements.txt) | Exact main-framework dependencies |

**Pinned main package:** `crewai==1.15.56`. Actual orchestration with deterministic model/tool fixtures; no paid model calls. Local agents, crews, flows, tools, retries, persistence and human approval; model fixtures and explicit service gates.

## Expandable API tree

This is the same curated tree hierarchy as the interactive notebook navigator: **119 API/group nodes beneath the root**. Click a group to expand it, then follow the notebook section reference. Collapsible branches use native GitHub Markdown HTML; no JavaScript is needed to browse this README. These labels describe the workshop curriculum, not an exhaustive claim of executed public APIs.

<ul>
<li><details><summary><strong>CrewAI</strong> <small>(119 descendants)</small></summary><ul>
<li><details><summary><strong>Agent, task and crew foundations</strong> <small>(6 descendants)</small></summary><ul>
<li><strong>Custom BaseLLM fixture</strong> <small>[Section 1 · Fixture]</small> — A custom LLM implements call. The following returns finite prerecorded responses and records inputs. It never makes network requests. Exhaustion raises an error rather than inventing output. The call contract also accepts tools, callbacks and response…</li>
<li><strong>Construct a single agent</strong> <small>[Section 2 · Notebook example]</small> — Role defines identity, goal tells the agent what to achieve, and backstory supplies additional context. Prefer short bounded paths to extensive autonomous behavior.</li>
<li><strong>Tasks declare the contract</strong> <small>[Section 3 · Notebook example]</small> — A Task pairs a description with expected output and an Agent. Specifying an expected output is not a guarantee; validate it separately.</li>
<li><strong>A real sequential Crew kickoff</strong> <small>[Section 4 · Fixture]</small> — Kickoff structures the prompt, calls the configured local fixture, parses the response and records task/crew output. The answer string itself is scripted.</li>
<li><strong>Runtime inputs and substitutions</strong> <small>[Section 5 · Fixture]</small> — Curly-brace placeholders are substituted from kickoff inputs. Verify exactly which text reached the model fixture. Do not put secrets into interpolated prompts.</li>
<li><strong>Two agents with explicit task context</strong> <small>[Section 6 · Fixture]</small> — Use Task.context to make dependency edges explicit. The second agent&#x27;s fixture can see the output of the first; test input propagation, not just the final phrase.</li>
</ul></details></li>
<li><details><summary><strong>Structured output and tools</strong> <small>(9 descendants)</small></summary><ul>
<li><strong>Output formats: JSON</strong> <small>[Section 7 · Fixture]</small> — For machine-readable outputs, declare a Pydantic model using output_json. The fixture provides correct JSON; the framework parses the structured representation.</li>
<li><strong>Output formats: Pydantic</strong> <small>[Section 8 · Notebook example]</small> — output_pydantic instead returns an instance of your specified output model. Field constraints are deterministic; never trust a model&#x27;s textual assurance alone.</li>
<li><strong>A real Task guardrail with retry</strong> <small>[Section 9 · Fixture]</small> — A guardrail may reject output and request a retry. The first fixture response violates the rule; the second is valid. This is a deterministic validation layer, not a model judging itself.</li>
<li><strong>Task callbacks</strong> <small>[Section 10 · Notebook example]</small> — Callbacks observe completed results. Keep callbacks local and idempotent; do not send notifications unless a separate authorized workflow requests it.</li>
<li><strong>Crew before/after callbacks</strong> <small>[Section 11 · Notebook example]</small> — A before callback may enrich inputs; an after callback receives the output. Keep side effects out of these hooks in reproducible tests.</li>
<li><strong>Task output_file</strong> <small>[Section 12 · Notebook example]</small> — The output file is restricted to a per-run temporary directory. In production validate paths and avoid allowing model-generated arbitrary filenames.</li>
<li><strong>Decorated function tool</strong> <small>[Section 13 · Notebook example]</small> — The tool decorator exposes a Python function through a named wrapper with an input schema. Here the function reads only a fictional dictionary.</li>
<li><strong>Class-based BaseTool</strong> <small>[Section 14 · Notebook example]</small> — Use a Pydantic schema for typed tool inputs. The tool implementation can enforce additional constraints. This class performs integer multiplication, with neither external actions nor dynamic evaluation.</li>
<li><strong>Agent actually calls a tool</strong> <small>[Section 15 · Fixture]</small> — The scripted first response uses the framework&#x27;s textual action format; CrewAI routes to the real local tool and feeds its result back. The second scripted response finishes. This tests tool invocation and message flow, not model tool-choice accuracy.</li>
</ul></details></li>
<li><details><summary><strong>Async orchestration and flows</strong> <small>(9 descendants)</small></summary><ul>
<li><strong>Async kickoff</strong> <small>[Section 16 · Fixture]</small> — Run a crew asynchronously from an async application. Use separate agent instances and fixtures for separate requests.</li>
<li><strong>Native async kickoff</strong> <small>[Section 17 · Fixture]</small> — The pinned version also exposes akickoff. The fixture implements acall as a local async wrapper. A real provider should implement asynchronous I/O correctly.</li>
<li><details><summary><strong>Conditional tasks</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>ConditionalTask</strong> <small>[Section 18 · Notebook example]</small> — crewai.tasks.conditional_task.ConditionalTask appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Flows: an ordinary deterministic chain</strong> <small>[Section 19 · Notebook example]</small> — CrewAI Flow is not simply a Crew: methods define an event-driven process. A Flow can implement business rules without any LLM. This example computes a bill from local state.</li>
<li><strong>Structured Flow state and inputs</strong> <small>[Section 20 · Notebook example]</small> — Typed state is useful when downstream stages share a contract. kickoff input values populate that state, and data validation catches malformed values.</li>
<li><strong>Routing by named outcomes</strong> <small>[Section 21 · Notebook example]</small> — A router publishes a result label, and a listener subscribes to that label. Test both branches of the decision.</li>
<li><strong>Logical AND dependency</strong> <small>[Section 22 · Notebook example]</small> — The AND combinator ensures both prerequisite events complete before the join. This example does not imply simultaneous OS execution.</li>
</ul></details></li>
<li><details><summary><strong>Flow composition and validation</strong> <small>(6 descendants)</small></summary><ul>
<li><strong>Logical OR dependency</strong> <small>[Section 23 · Notebook example]</small> — An OR listener can subscribe to alternate paths. Keep routing outcomes mutually exclusive when a handler must execute only once.</li>
<li><strong>Async Flow kickoff and async listener</strong> <small>[Section 24 · Notebook example]</small> — Async methods can await local or remote I/O. This notebook only awaits a no-op scheduling event.</li>
<li><strong>Compose a Crew inside a Flow</strong> <small>[Section 25 · Fixture]</small> — A reliable production pattern separates procedural routing from model reasoning. The local flow decides when to run a real Crew; the agent&#x27;s output remains a fixture.</li>
<li><strong>Structured validation of agent output fields</strong> <small>[Section 26 · Notebook example]</small> — An output object&#x27;s format, summary and agent metadata are useful for downstream monitoring. Access what the runtime actually recorded rather than trusting a text answer.</li>
<li><strong>Validation of invalid crew configuration</strong> <small>[Section 27 · Notebook example]</small> — This is a deliberate failure test. No model is called. Framework configuration validation should fail fast when a task references future work.</li>
<li><strong>Tool result validation and explicit error handling</strong> <small>[Section 28 · Notebook example]</small> — A workflow should distinguish data not found from a real zero value. Use tested deterministic decisions rather than model hallucinations about inventory.</li>
</ul></details></li>
<li><details><summary><strong>Capstone and direct execution</strong> <small>(7 descendants)</small></summary><ul>
<li><strong>Capstone: service quote with human-controlled boundary</strong> <small>[Section 29 · Fixture]</small> — Build a support workflow with data checks, real local calculation, and a scripted reporting crew. A large total becomes a pending proposal, not a charge or a message to a customer. Test valid, unknown and review cases.</li>
<li><strong>Agent interpolation and standalone task prompt</strong> <small>[Section 30 · Notebook example]</small> — Public helpers interpolate placeholders before running a crew and build a task prompt. Repeated runs should not permanently erase original placeholders.</li>
<li><strong>Direct Task execution</strong> <small>[Section 31 · Notebook example]</small> — A Task can be run without building a full Crew. This example uses an explicit local Agent and no other infrastructure.</li>
<li><strong>Native async task method</strong> <small>[Section 32 · Notebook example]</small> — The native async path differs from the Future-returning method. Use this method when your application already has an asyncio event loop.</li>
<li><strong>Direct Agent execution of a Task</strong> <small>[Section 33 · Notebook example]</small> — Agent.execute_task accepts the Task plus optional context and tools. This uses the real executor directly but bypasses a Crew&#x27;s coordination.</li>
<li><strong>Agent asynchronous execution</strong> <small>[Section 34 · Notebook example]</small> — The direct native async executor is useful for an async service. An external provider still needs its own validated implementation.</li>
<li><strong>Lite agent kickoff</strong> <small>[Section 35 · Fixture]</small> — A single agent can answer a message without a full Task/Crew setup. The output is a LiteAgentOutput; generation remains a fixture.</li>
</ul></details></li>
<li><details><summary><strong>Batching, tool adapters and persistence</strong> <small>(12 descendants)</small></summary><ul>
<li><strong>Lite agent async kickoff</strong> <small>[Section 36 · Notebook example]</small> — Both the legacy asynchronous wrapper and native method are demonstrated with independent agents.</li>
<li><strong>Crew fetch_inputs and batch kickoff</strong> <small>[Section 37 · Fixture]</small> — Find template placeholders before building a UI. Batch kickoff runs the same configuration once per independent input; the model fixture intentionally supplies two identical replies for the batch.</li>
<li><strong>Async batch kickoff</strong> <small>[Section 38 · Fixture]</small> — These two methods exercise the asynchronous per-input execution wrapper. Each call gets a fresh fixture and uses local examples only.</li>
<li><strong>Usage metrics: distinguish estimated tokens from money</strong> <small>[Section 39 · Fixture]</small> — A scripted LLM has no actual provider token report. CrewAI may estimate usage. Inspect metrics honestly; these are not model billing or performance measurements.</li>
<li><strong>Structured tool conversion</strong> <small>[Section 40 · Notebook example]</small> — BaseTool.to_structured_tool adapts the local tool to a structured runtime representation without executing an external system.</li>
<li><strong>Asynchronous tool execution</strong> <small>[Section 41 · Notebook example]</small> — A custom async implementation may be provided for actual async I/O. This local tool returns a deterministic result and exercises arun.</li>
<li><strong>Flow visualization export</strong> <small>[Section 42 · Notebook example]</small> — Plot writes an HTML diagram. Disable opening a browser and confine the generated output to a temporary directory. No external rendering is necessary.</li>
<li><details><summary><strong>Local persistence with the persist decorator</strong> <small>(4 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(3 descendants)</small></summary><ul>
<li><strong>SQLiteFlowPersistence</strong> <small>[Section 43 · Notebook example]</small> — crewai.flow.persistence.sqlite.SQLiteFlowPersistence appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>persist</strong> <small>[Section 43 · Notebook example]</small> — crewai.flow.persistence.persist appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>load_state</strong> <small>[Section 43 · Notebook example]</small> — crewai.flow.persistence.sqlite.SQLiteFlowPersistence.load_state appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Hierarchical crews and configuration</strong> <small>(16 descendants)</small></summary><ul>
<li><strong>Async task inside a sequential crew</strong> <small>[Section 44 · Notebook example]</small> — An asynchronous task can execute as part of a crew, and a subsequent task consumes its output. Use separate agents and explicitly join their outputs.</li>
<li><strong>Hierarchical process with an explicit manager</strong> <small>[Section 45 · Fixture]</small> — Hierarchical crews coordinate through a manager. Use a local manager fixture to test the manager contract; it supplies one answer directly without delegating, so this does not claim autonomous allocation quality.</li>
<li><strong>Agent configuration groups</strong> <small>[Section 46 · Notebook example]</small> — Agent fields control prompt formatting, execution bounds and tools. Construct representative safe configurations and assert the resulting values. These are accepted configuration values, not a claim that every provider honors them.</li>
<li><details><summary><strong>Public model serialization and fingerprint</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>generate</strong> <small>[Section 47 · Notebook example]</small> — crewai.security.Fingerprint.generate appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>from_dict</strong> <small>[Section 47 · Notebook example]</small> — crewai.security.Fingerprint.from_dict appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Local cache and rate-limit configuration</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>CacheHandler</strong> <small>[Section 48 · Notebook example]</small> — crewai.agents.cache.cache_handler.CacheHandler appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>add</strong> <small>[Section 48 · Notebook example]</small> — crewai.agents.cache.cache_handler.CacheHandler.add appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>RPMController</strong> <small>[Section 48 · Notebook example]</small> — crewai.utilities.rpm_controller.RPMController appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>stop_rpm_counter</strong> <small>[Section 48 · Notebook example]</small> — crewai.utilities.rpm_controller.RPMController.stop_rpm_counter appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>read</strong> <small>[Section 48 · Notebook example]</small> — crewai.agents.cache.cache_handler.CacheHandler.read appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Delegation tool factory</strong> <small>[Section 49 · Notebook example]</small> — The framework can construct delegation tools for other agents. List the generated names without calling them or asking another agent to do unexpected work.</li>
<li><strong>Agent executor and tool-failure records</strong> <small>[Section 50 · Notebook example]</small> — Construct a local executor for an explicit task. Inspect tool-failure reporting from a successful execution and reset the local record. This does not hide any errors in real workflows.</li>
</ul></details></li>
<li><details><summary><strong>Output contracts, validators and metadata</strong> <small>(10 descendants)</small></summary><ul>
<li><details><summary><strong>Task counters and execution metadata</strong> <small>(4 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(3 descendants)</small></summary><ul>
<li><strong>execution_duration</strong> <small>[Section 51 · Notebook example]</small> — crewai.tasks.conditional_task.ConditionalTask.execution_duration appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>start_time</strong> <small>[Section 51 · Notebook example]</small> — crewai.tasks.conditional_task.ConditionalTask.start_time appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>end_time</strong> <small>[Section 51 · Notebook example]</small> — crewai.tasks.conditional_task.ConditionalTask.end_time appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Guardrail and output-path configuration validators</strong> <small>[Section 52 · Notebook example]</small> — The framework applies validation while constructing Tasks. Probe these public helpers with safe inputs and one intentionally malformed guardrail. No external files are opened.</li>
<li><strong>Output helper methods and structured dictionaries</strong> <small>[Section 53 · Notebook example]</small> — Output objects are richer than strings. Their helper methods expose structured data and tool-failure metadata. Test with actual parsed output from a completed crew.</li>
<li><strong>BaseTool usage controls</strong> <small>[Section 54 · Notebook example]</small> — Use the actual framework properties and a bounded call counter. The tool only computes local integer values; the counter is reset for a new test.</li>
<li><strong>BaseLLM offline helper API</strong> <small>[Section 55 · Notebook example]</small> — Custom LLMs can expose basic token bookkeeping and formatting. The framework may estimate counts for unrecognized models. No actual paid token usage is recorded.</li>
<li><strong>Crew configuration validation</strong> <small>[Section 56 · Notebook example]</small> — Construct a safe sequential Crew with explicit flags. Configuration helper methods inspect accepted inputs; a hierarchical process without a manager should fail before any provider request.</li>
</ul></details></li>
<li><details><summary><strong>Replay, streaming and conversation flow</strong> <small>(16 descendants)</small></summary><ul>
<li><details><summary><strong>Crew replay from a local completed task</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>id</strong> <small>[Section 57 · Fixture]</small> — crewai.tasks.conditional_task.ConditionalTask.id appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Flow metadata and direct native async entry</strong> <small>[Section 58 · Notebook example]</small> — Flow metadata exposes the flow identity and method outputs. The flow schema is created by the class declaration and can be inspected without sending it to any service.</li>
<li><strong>Flow stream sessions</strong> <small>[Section 59 · Notebook example]</small> — The actual local Flow stream emits structured events, not synthetic language-model tokens. Consume the session fully before reading its result.</li>
<li><strong>Async flow stream session</strong> <small>[Section 60 · Notebook example]</small> — The async session provides the same event-driven pattern through async iteration. Continue to distinguish progress frames from the final completed result.</li>
<li><details><summary><strong>Install local persistence explicitly</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>SQLiteFlowPersistence</strong> <small>[Section 61 · Notebook example]</small> — crewai.flow.persistence.sqlite.SQLiteFlowPersistence appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>load_state</strong> <small>[Section 61 · Notebook example]</small> — crewai.flow.persistence.sqlite.SQLiteFlowPersistence.load_state appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Conversational Flow with deterministic routing</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>ConversationConfig</strong> <small>[Section 62 · Notebook example]</small> — crewai.flow.ConversationConfig appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Explicit conversational messages and private agent results</strong> <small>[Section 63 · Notebook example]</small> — Add an assistant note and an internal agent result deliberately. The visibility rules matter when an application returns history to an end user. Never place sensitive content in these example records.</li>
<li><strong>Explicit human input provider fixture</strong> <small>[Section 64 · Fixture]</small> — A Flow can request input. This test injects a local provider that supplies a preapproved fixture answer. It proves request/response plumbing, not actual human approval. Real consequential actions require a real authorized reviewer.</li>
<li><strong>Agent conversion to a Flow</strong> <small>[Section 65 · Fixture]</small> — as_flow constructs a conversational wrapper around an Agent. The fixture remains the only model configured. Merely inspect its type rather than starting an interactive shell.</li>
</ul></details></li>
<li><details><summary><strong>Lifecycle, checkpoints and human input</strong> <small>(14 descendants)</small></summary><ul>
<li><strong>Local task and crew fingerprints</strong> <small>[Section 66 · Notebook example]</small> — The Task and Crew identity helpers support metadata and stable keys. Only inspect newly created fictional entities, never infer authentication from a fingerprint.</li>
<li><details><summary><strong>Local Flow checkpoint configuration and restore</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>CheckpointConfig</strong> <small>[Section 67 · Notebook example]</small> — crewai.CheckpointConfig appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Agent message convenience, converter and deprecated code tools</strong> <small>[Section 68 · Notebook example]</small> — The message method builds a temporary task and crew. The output converter can be inspected without another provider call. The removed CodeInterpreterTool API returns an empty list and emits a deprecation warning; do not enable it to pretend code…</li>
<li><strong>Conversation input helper and explicit classifier</strong> <small>[Section 69 · Fixture]</small> — The lower-level receive_user_message helper saves a fictional user message. classify_intent is a real orchestration function, but the chosen label is a scripted reply rather than a model decision.</li>
<li><details><summary><strong>Deferred human feedback, local resume</strong> <small>(4 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(3 descendants)</small></summary><ul>
<li><strong>SQLiteFlowPersistence</strong> <small>[Section 70 · Fixture]</small> — crewai.flow.persistence.sqlite.SQLiteFlowPersistence appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>human_feedback</strong> <small>[Section 70 · Fixture]</small> — crewai.flow.human_feedback appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>HumanFeedbackPending</strong> <small>[Section 70 · Fixture]</small> — crewai.flow.async_feedback.types.HumanFeedbackPending appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Async resume from persisted pending state</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>SQLiteFlowPersistence</strong> <small>[Section 71 · Fixture]</small> — crewai.flow.persistence.sqlite.SQLiteFlowPersistence appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Production, reference and exercises</strong> <small>(3 descendants)</small></summary><ul>
<li><strong>Practical production limits</strong> <small>[Section 72 · Notebook example]</small> — Notebook section covering Practical production limits. Follow the linked notebook for worked examples and exact evidence.</li>
<li><strong>API inventory and honest coverage</strong> <small>[Section 73 · Gated]</small> — The registry distinguishes genuinely demonstrated interfaces, fixture-dependent behavior, inspected public model fields/methods, and external integrations not executed. Inspectable members are a scoped public-surface inventory, not coverage proof.</li>
<li><strong>Exercises</strong> <small>[Section 74 · Fixture]</small> — The useful habit is keeping model behavior replaceable while workflows, tool contracts and validation remain testable.</li>
</ul></details></li>
</ul></details></li>
</ul>


## Practical project

### Evidence Review Crew

An evidence-review workflow is useful only when the conclusion can be traced back to the source record. Three fictional cases, a clearly stated toy retention policy, and three cooperating roles demonstrate how evidence and deterministic findings travel through a genuine CrewAI crew.

```mermaid
flowchart TD
  A[Select synthetic case] --> B[Evidence collector]
  B --> C[Read-only evidence tool]
  C --> B
  B --> D[Policy reviewer]
  D --> E[Toy policy tool]
  E --> D
  B --> F[Structured report writer]
  D --> F
  F --> G[Typed Pydantic report]
  G --> H[Independent source verifier]
  H -->|Matches| I[Human review]
  H -->|Mismatch| J[Reject report]
```

### Run locally

Use Python 3.12 in a new virtual environment. Package setup may require Internet access to a public package registry; project execution itself uses fictional local data. No account, provider keys, GPU or paid service is needed.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python project.py --case all
python project.py --case gap
python -m unittest -v
```

Windows activation: `.venv\Scripts\activate`.

### Verified results

| Fixture | Findings | Result |
| --- | ---: | --- |
| Complete record (LAB-001) | 0 | ready for human review |
| Gapped record (LAB-002) | 3 | needs remediation |
| Exactly 30 days, missing deletion proof (LAB-003) | 1 | needs remediation |

Verified run: **6/6 unittest tests passed**. A separate complete-case CLI run with socket guards installed before imports recorded zero connection attempts. Each case ran three actual CrewAI tasks, exactly two local tool calls and five finite fixture-model calls (2+2+1). The task-context assertions confirmed that evidence and policy results reached subsequent roles. The deliberately corrupted final status was rejected after crew execution.

### Design and limitations

- Actual CrewAI `Agent`, `Task`, `Crew`, sequential `Process`, context dependencies, `@tool`, `BaseLLM`, and `output_pydantic` schema handling.
- The explicit deterministic finite model fixture emits ReAct tool calls and structured answers from known synthetic inputs. It demonstrates orchestration and contracts, **not** real language-model reasoning.
- The separate deterministic verifier rejects a report whose case, evidence, findings, status or recommendations do not match the known toy policy.
- **Scope:** toy maximum retention is 30 days solely for this synthetic exercise; this is not legal advice, a real compliance assessment, or certification. Human review remains required. No external system, private document, paid provider or real inference is involved.

## Study the API

The [Kaggle notebook](https://www.kaggle.com/code/syedasimalishah/crewai-agents-crews-flows-and-tools) contains successful CPU-run outputs. The [GitHub notebook](./crewai-agents-crews-flows-and-tools.ipynb) is the exact clean source, cross-linked to the other twelve notebook titles. Read the searchable API inventory and distinguish direct execution, local fixtures, inspected attributes, and external features that are gated.

Main collection: [AI Engineering API Notebooks](https://github.com/asimali004/ai-engineering-api-notebooks) · [All interactive maps](https://asimali004.github.io/ai-engineering-api-notebooks/).

## Sources and responsible reuse

Official versioned API references are cited in the notebook's inventory. Projects use original fictional scenarios. The relevant library licenses and upstream terms continue to apply; this repository does not declare a new repository-wide license.

