# PromptCompiler Product Requirements Document

Version: 0.1  
Source: PromptCompiler technical review and project specification PDF  
Date: 2026  
Status: Draft PRD

## 1. Executive Summary

PromptCompiler is a developer infrastructure platform for LLM context optimization, compression, and observability. It operates as a transparent middleware layer between AI applications and large language model providers. Its purpose is to reduce unnecessary token usage, prevent context overflow, preserve critical instructions and facts, and give developers visibility into how prompt budgets are being consumed.

Modern LLM applications often send large, repetitive, and poorly structured context to models. Multi-turn conversations, RAG retrieval, tool outputs, logs, agent traces, and memory systems can silently grow from a few hundred tokens to tens of thousands of tokens. This increases API cost, increases latency, and can degrade output quality when important information is pushed out of the model context window.

PromptCompiler treats LLM context as an optimizable resource. The product applies concepts similar to traditional compilers, query optimizers, caching systems, and memory managers to prompt engineering and LLM application infrastructure.

The platform combines:

- Token analysis and cost observability.
- Query-aware semantic redundancy detection.
- Safe prompt and context compression.
- Pinned critical segments that must never be compressed.
- Session-level adaptive memory management.
- Model-specific tokenization and budget planning.
- Semantic caching with correctness guards.
- Output quality verification through evaluation loops.
- Enterprise zero-retention controls for sensitive prompts.
- Dashboards, prompt heatmaps, and integration tooling.

The intended end state is a production-grade DevTools platform that makes LLM context measurable, optimizable, integration-ready, privacy-aware, and quality-verified.

## 2. Mission Statement

PromptCompiler's mission is to bring infrastructure-level maturity to LLM context management.

Traditional computing systems use compilers, query planners, caches, memory managers, and profilers to optimize compute resources automatically. LLM applications currently lack equivalent infrastructure for context windows and prompt budgets. PromptCompiler fills that gap by turning raw, bloated, and repetitive context into a managed resource that can be measured, optimized, protected, and verified.

The product should help developers reduce token usage by up to approximately 84 percent in aggressive mode while preserving at least 95 percent semantic meaning and maintaining response quality.

## 3. Problem Space

LLM applications burn cost and degrade performance when context is allowed to grow without observability or control. Developers often do not know which parts of a prompt are valuable, redundant, risky, or wasteful.

### 3.1 High Token Usage

Problem: Prompts become unnecessarily large because they include repeated messages, redundant retrieval chunks, verbose tool outputs, logs, and old conversation turns.

Impact: API costs increase rapidly at scale. A small amount of token waste per request becomes significant across thousands or millions of requests.

### 3.2 Context Overflow

Problem: As conversations or agent sessions grow, important system instructions, user constraints, or earlier facts can be pushed out of the context window.

Impact: The model may ignore critical rules, forget user intent, or fail to satisfy the original task.

### 3.3 Redundant Retrieval in RAG

Problem: RAG systems often retrieve overlapping or near-duplicate chunks. These chunks consume prompt budget without adding new evidence.

Impact: The model receives repetitive noise, useful content is crowded out, and retrieval quality appears lower than it actually is.

### 3.4 Zero Observability

Problem: Developers usually lack visibility into token allocation across system prompts, conversation history, RAG context, tool calls, memory, JSON outputs, and user input.

Impact: Teams cannot easily diagnose why costs are high, why latency is rising, or why certain requests fail.

### 3.5 No Verification Loop

Problem: Compression and truncation can silently remove important meaning. Developers often rely on manual inspection or embedding similarity without checking final output quality.

Impact: Prompt optimization can introduce regressions that are difficult to detect, especially in production.

## 4. Product Positioning

### 4.1 What PromptCompiler Is

PromptCompiler is a production-oriented context optimization and observability platform for LLM applications. It acts like a compiler or optimizer for LLM context, combining analysis, compression, caching, memory management, and quality measurement.

It is designed to be:

- Observable.
- Measurable.
- Integration-ready.
- Provider-agnostic.
- Quality-verified.
- Enterprise-aware.

### 4.2 What PromptCompiler Is Not

PromptCompiler is not:

- A one-shot summarizer.
- A simple prompt wrapper.
- A demo that compresses text and assumes the result is safe.
- A generic chatbot UI.
- A replacement for RAG, agent frameworks, or LLM providers.

Every meaningful optimization should be backed by a computable safeguard, a measurement, or a configurable policy.

## 5. Goals

### 5.1 Product Goals

- Reduce wasted prompt tokens across production LLM applications.
- Make token usage and prompt structure observable.
- Preserve critical instructions, user constraints, facts, schemas, code requirements, and safety rules.
- Provide safe compression modes for different risk profiles.
- Improve cost efficiency without sacrificing response quality.
- Prevent context overflow in long-running sessions and agents.
- Reduce redundant RAG context while maintaining retrieval quality.
- Provide middleware integrations that require minimal application changes.
- Support privacy-sensitive enterprise deployments.
- Provide evidence-based evaluation of compression impact.

### 5.2 Business Goals

- Position PromptCompiler as core infrastructure for production LLM applications.
- Provide clear value to teams spending significant money on model input tokens.
- Create a defensible category around LLM context optimization and observability.
- Support enterprise adoption through RBAC, quotas, privacy controls, and zero-retention mode.
- Enable both SaaS dashboard usage and middleware/API integration.

### 5.3 Developer Experience Goals

- Developers should be able to install PromptCompiler and observe token usage quickly.
- Existing OpenAI and Anthropic client usage should be patchable through an SDK wrapper.
- HTTP proxy mode should support adoption through a base_url change.
- Framework integrations should work with LangChain and LlamaIndex.
- The dashboard should make waste visually obvious through token breakdowns, diffs, and heatmaps.

## 6. Non-Goals

PromptCompiler should not initially attempt to:

- Replace model provider prompt caching.
- Replace vector databases or retrieval systems.
- Replace full LLM observability suites unless token/context optimization is the primary focus.
- Guarantee perfect semantic equivalence under aggressive compression.
- Compress all content types equally without domain-specific safety policies.
- Store raw enterprise prompts when zero-retention mode is enabled.
- Treat embedding similarity alone as sufficient proof of output quality.

## 7. Target Users and Personas

### 7.1 AI Application Developer

Builds chatbots, copilots, agents, and RAG systems. Wants to reduce cost, avoid context overflow, and understand why prompts are growing.

Needs:

- Easy SDK integration.
- Clear token/cost reports.
- Safe default compression.
- Debuggable prompt diffs.

### 7.2 AI Platform Engineer

Owns shared AI infrastructure for multiple teams or products. Wants governance, cost controls, observability, and provider abstraction.

Needs:

- Organization-level settings.
- Quotas and budget controls.
- RBAC.
- Metrics export.
- Deployment-safe policies.

### 7.3 RAG Engineer

Builds retrieval pipelines and wants to reduce redundant chunks without hurting answer quality.

Needs:

- Query-aware chunk filtering.
- Redundancy scores.
- nDCG or retrieval quality metrics.
- Chunk-level heatmaps and explanations.

### 7.4 Autonomous Agent Developer

Builds coding assistants, workflow agents, or tool-using systems. Wants to manage long-running session history, logs, failed attempts, and tool traces.

Needs:

- Session-level adaptive compaction.
- Tool-output summarization.
- Protection for master instructions.
- Preservation of failed paths and important state.

### 7.5 Enterprise Admin or Security Owner

Approves deployment for sensitive data environments.

Needs:

- Zero-retention mode.
- No raw prompt storage.
- Ability to disable external judge calls.
- Auditability.
- Configurable organization policies.

### 7.6 Product or Finance Stakeholder

Tracks AI cost and performance.

Needs:

- Cost savings reports.
- Latency reports.
- Token budget breakdowns.
- Organization-level usage analytics.

## 8. Primary Use Cases

### 8.1 Customer Support Chatbots

Scenario: A 32-turn technical support conversation becomes bloated with repeated JSON tool-call outputs, such as shipping status retrievals.

Expected result:

- Compress session from approximately 18,400 tokens to approximately 2,900 tokens.
- Achieve around 84 percent token reduction.
- Preserve the user's hardware environment.
- Preserve the final shipping address for RMA.
- Use the @pin mechanism for critical facts.

### 8.2 Enterprise RAG Systems

Scenario: A legal assistant retrieves 15 overlapping 500-token chunks from a corporate database.

Expected result:

- Detect chunks that overlap semantically without adding new relevance to the specific user query.
- Remove approximately 6 redundant chunks.
- Reduce final prompt from approximately 12,000 tokens to approximately 4,500 tokens.
- Maintain retrieval quality at or above 0.95 nDCG against a held-out answer set.

### 8.3 Autonomous AI Agents

Scenario: An agentic coding assistant loops through 5 failed compile attempts and accumulates large error logs in the context window.

Expected result:

- Reduce approximately 10,000 tokens of verbose error history into an approximately 800-token summary.
- Preserve failed logic paths.
- Preserve master system instructions.
- Avoid evicting important constraints from the context window.

## 9. Core Product Tiers

PromptCompiler is organized around a three-tier feature model.

### 9.1 Tier 1: Token Analysis Engine

The Token Analysis Engine provides observability into prompt structure and cost.

Requirements:

- Break raw prompts into structural components:
  - System prompt.
  - User input.
  - Conversation history.
  - RAG context.
  - Tool outputs.
  - Short-term memory.
  - Long-term memory.
  - Function/tool definitions.
  - JSON/tool-call payloads.
- Calculate token counts per component.
- Calculate precise or estimated API cost per component.
- Calculate relative budget contribution.
- Highlight high-cost prompt regions.
- Expose analysis through API and dashboard.
- Support multiple model tokenizers through dynamic tokenizer routing.

Outputs:

- Total prompt tokens.
- Tokens by component.
- Estimated input cost.
- Component cost contribution.
- Budget utilization percentage.
- Compression opportunity score.
- Risk score for compressing each component.

### 9.2 Tier 2: Semantic Compression Engine

The Semantic Compression Engine optimizes prompts using configurable modes and safeguards.

Compression modes:

- Lossless mode.
- Balanced mode.
- Aggressive mode.

#### 9.2.1 Lossless Mode

Behavior:

- Removes only exact or near-exact duplicates.
- Avoids summarization.
- Preserves original meaning as much as possible.

Use cases:

- Financial contexts.
- Legal contexts.
- Compliance-sensitive workflows.
- Production systems that require very low behavioral risk.

#### 9.2.2 Balanced Mode

Behavior:

- Performs moderate summarization of older history and verbose tool outputs.
- Targets approximately 60 to 75 percent token reduction where safe.
- Preserves key facts, current user intent, and protected segments.

Use cases:

- Standard chatbots.
- Internal copilots.
- Long customer support sessions.

#### 9.2.3 Aggressive Mode

Behavior:

- Maximizes compression to fit a target token budget.
- Respects all @pin annotations.
- Uses summarization, redundancy removal, and budget-aware context selection.

Use cases:

- Cost-constrained autonomous agents.
- Very long sessions.
- Workflows where context would otherwise overflow.

### 9.3 Tier 3: Prompt Heatmaps

Prompt Heatmaps provide a visual token-density overlay in the developer dashboard.

Requirements:

- Highlight token-heavy and low-relevance regions in red.
- Highlight moderately redundant regions in yellow.
- Highlight efficient or high-value regions in green.
- Support prompt inspection inside an editor.
- Help developers understand what the optimizer changed and why.
- Support side-by-side prompt diffs.

Purpose:

- Make inefficiency immediately legible.
- Turn prompt optimization into an observable engineering workflow.

## 10. Core Architectural Innovations and Differentiators

### 10.1 Query-Aware Redundancy Detection and Semantic Chunking

Generic redundancy tools can detect that two chunks are similar, but similarity alone can be misleading. Two chunks about the same topic may serve different conceptual purposes. PromptCompiler must score each chunk against the user's actual query intent.

Requirements:

- Score each chunk for semantic similarity to other chunks.
- Score each chunk for relevance to the current user query.
- Remove chunks only when they are both:
  - Semantically similar to another retained chunk.
  - Lower in query relevance than an existing retained chunk.
- Preserve chunks that appear similar but add distinct query-relevant evidence.

Implementation details:

- Perform semantic chunking at ingestion.
- Use a sliding window of 256 tokens.
- Use a 32-token overlap.
- Align splits to sentence boundaries.
- Use spaCy sentence segmentation to preserve grammatical integrity.

### 10.2 Output Quality Feedback Loop

Embedding similarity is useful but insufficient. It measures prompt similarity, not whether the final response remains correct.

PromptCompiler must include a Layer 2 A/B evaluation system that compares output quality between original and compressed prompts.

Requirements:

- Sample a configurable fraction of production traffic.
- Default sample rate: 5 percent.
- Organization-level configurable range: 1 to 20 percent.
- Run original and compressed prompts in parallel for sampled requests.
- Score response equivalence and response quality.
- Use an LLM-as-judge G-Eval style framework.
- Score on a 1 to 5 scale.

Evaluation criteria:

- Factual consistency: no hallucinated changes to pinned context or important facts.
- Instruction adherence: compressed prompt preserves behavioral instructions.
- Task completion: final answer still completes the user's task.

Privacy requirement:

- In zero-retention mode, this Layer 2 evaluation must be disabled if it would send sensitive raw text to an external judge model.

### 10.3 Pinned Segments and Abuse Prevention

Developers need a way to mark critical context as compression-resistant.

Pinned segments use the @pin annotation.

Requirements:

- Any segment marked with @pin must be excluded from redundancy checks.
- Any segment marked with @pin must never be summarized.
- Pinned content must be preserved exactly unless a future policy explicitly allows safe normalization.
- Pinned content must be counted against the request token budget.

Examples of pinned content:

- System rules.
- Code constraints.
- User preferences.
- Security policies.
- Output schemas.
- IDs.
- Dates.
- Names.
- Legal text.
- Payment or compliance requirements.

Abuse prevention:

- Pinned segments must have a hard cap.
- Default cap: 25 percent of the total target token budget per request.
- Cap must be configurable per organization through API/settings.
- If pinned content exceeds the quota, the API must reject the request with HTTP 413 Payload Too Large.
- The rejection should prevent silent budget blowouts.

### 10.4 Session-Level Adaptive Management

PromptCompiler should manage context across the entire session, not only immediately before one API call.

Requirements:

- Track accumulated session history in real time.
- Trigger compression when accumulated history exceeds 70 percent of the target token budget.
- Avoid naive FIFO eviction as the only policy.
- Prioritize eviction or summarization of turns with the lowest query-relevance score.
- Recompute query-relevance scores against the current turn's query only when the 70 percent threshold is crossed.
- Optimize for accuracy and backend compute cost.

### 10.5 Dynamic Tokenizer Routing

Token counts vary across model providers. Assuming 1 token equals 1 word is not acceptable, and using one provider's tokenizer for all models produces incorrect budget calculations.

Requirements:

- Route each payload through the tokenizer corresponding to the target model.
- Support OpenAI token counting through tiktoken.
- Support Anthropic token counting through Anthropic-compatible tokenizers or SDK facilities.
- Support Gemini and other providers as provider adapters mature.
- Use tokenizer results for:
  - Prompt budget planning.
  - Cost estimation.
  - Compression thresholds.
  - Pinned segment quota checks.
  - Context overflow prevention.

### 10.6 Semantic Cache Layer with Correctness Guards

PromptCompiler should reduce optimization overhead through caching, but semantic caching can be dangerous when similar prompts imply opposite actions.

Example risk:

- "Do X" and "Do not X" may be semantically close in embedding space but behaviorally opposite.

Requirements:

- Use a Redis-backed semantic cache.
- Use a strict two-tier verification system.
- Initial cache check threshold: cosine similarity >= 0.97.
- Add exact-match entity extraction safety checks.
- Verify that dates match exactly.
- Verify that IDs match exactly.
- Verify that proper nouns match exactly.
- Treat risky near-hits as cache misses.
- On cache miss, use the standard compression pipeline.
- On risky near-hit, use the standard compression pipeline.

### 10.7 Enterprise Data Security and Zero-Retention Mode

Enterprise prompts may contain personally identifiable information, proprietary code, legal text, credentials, customer data, or private business information.

Requirements:

- Provide Local-Only / Zero-Retention mode.
- In zero-retention mode, process raw text payloads in memory only.
- Immediately discard raw text after processing.
- Store only telemetry and metrics such as token counts, sizes, latency, and cost.
- Do not store raw prompt text.
- Disable Layer 2 A/B evaluation if it would send raw text to external judge models.
- Make privacy mode configurable at organization or project level.

## 11. Detailed Feature Requirements

### 11.1 Prompt Analysis API

The product must provide an API that accepts raw prompt/context payloads and returns analysis without necessarily modifying the prompt.

Inputs:

- Target provider.
- Target model.
- Prompt/messages.
- Optional tool definitions.
- Optional RAG chunks.
- Optional session ID.
- Optional organization ID.
- Optional compression mode.
- Optional budget target.
- Optional @pin annotations.

Outputs:

- Total token count.
- Per-component token count.
- Estimated model input cost.
- Relative component contribution.
- Pinned token percentage.
- Redundancy score.
- Query relevance score where applicable.
- Compression recommendation.
- Risk classification.
- Heatmap metadata.

### 11.2 Compile/Optimize API

The product must provide an API that returns an optimized prompt or message payload.

Inputs:

- Same as Prompt Analysis API.
- Compression mode: lossless, balanced, or aggressive.
- Target token budget.
- Optional hard max tokens.
- Optional policy overrides.

Outputs:

- Optimized prompt/messages.
- Token reduction percentage.
- Cost reduction estimate.
- List of transformations applied.
- Preserved pinned segments.
- Removed duplicate regions.
- Summarized regions.
- Risk score.
- Evaluation status.
- Cache status.

### 11.3 Dry Run Mode

Dry run mode should allow developers to see what PromptCompiler would do without changing the final prompt sent to the model.

Requirements:

- Show original prompt token usage.
- Show proposed optimized prompt token usage.
- Show diff between original and optimized prompt.
- Show compression opportunities.
- Show reasons for each proposed transformation.
- Show risk level.
- Allow developers to tune policies before enabling active optimization.

### 11.4 Pinned Segment Handling

Requirements:

- Detect @pin annotations in prompt text or structured payload metadata.
- Preserve pinned segments exactly.
- Exclude pinned segments from summarization.
- Exclude pinned segments from redundancy removal.
- Count pinned segments toward pinned quota.
- Enforce default 25 percent cap.
- Return HTTP 413 Payload Too Large if cap is exceeded.
- Provide clear error metadata explaining pinned token usage and budget limits.

### 11.5 RAG Chunk Optimization

Requirements:

- Accept RAG chunks as structured inputs.
- Score each chunk for query relevance.
- Score chunk-to-chunk semantic overlap.
- Remove chunks that are redundant and lower relevance.
- Preserve chunks with unique evidence.
- Track removed chunk IDs.
- Preserve source/citation metadata.
- Maintain retrieval quality target of at least 0.95 nDCG for benchmarked RAG tasks.

### 11.6 Tool Output Optimization

Requirements:

- Detect verbose tool outputs, especially repeated JSON payloads.
- Preserve fields that are referenced by current user intent.
- Preserve IDs, dates, statuses, amounts, names, and other structured entities.
- Deduplicate repeated tool results.
- Summarize long logs into compact failure or state summaries.
- Preserve tool-call validity when structured outputs are required.

### 11.7 Conversation History Optimization

Requirements:

- Track session growth over time.
- Preserve recent user intent.
- Preserve unresolved tasks.
- Preserve pinned user preferences.
- Summarize older conversation turns when budget pressure requires it.
- Trigger adaptive management at 70 percent of target token budget.
- Prefer relevance-aware summarization over simple FIFO eviction.

### 11.8 Compression Cost-Benefit Heuristic

PromptCompiler must avoid spending more on compression than it saves.

Requirement:

- Estimate summarization cost using input length as a proxy for output length.
- Use fixed compression ratio theta = 0.2, derived from benchmark suite median.
- If estimated API savings from the compressed payload exceed 1.5x the estimated summarization call cost, active summarization proceeds.
- The 1.5x buffer accounts for embedding computation overhead and cache write costs.
- If the heuristic is not satisfied, the system defaults to cheap lossless deduplication.

### 11.9 Evaluation Requirements

PromptCompiler must measure both prompt-level retention and final output quality.

Layer 1 evaluation:

- Compute embedding cosine similarity between original and compressed prompts.
- Target retention score: >= 95 percent.
- Use this as a fast proxy, not as the sole quality guarantee.

Layer 2 evaluation:

- Run A/B response comparison on sampled production traffic.
- Default sample rate: 5 percent.
- Configurable range: 1 to 20 percent per organization.
- Use LLM-as-judge scoring.
- Score factual consistency, instruction adherence, and task completion.
- Target composite output quality score: >= 4.0 / 5.0.

### 11.10 Observability Dashboard

Requirements:

- Show request-level token breakdown.
- Show component-level token breakdown.
- Show estimated API cost.
- Show cost savings after optimization.
- Show prompt heatmaps.
- Show side-by-side original vs optimized prompt diff.
- Show session growth over time.
- Show compression mode usage.
- Show cache hit/miss rate.
- Show evaluation scores.
- Show organization-level usage.
- Show errors such as pinned quota violations.

### 11.11 Integration Requirements

PromptCompiler should support multiple integration paths.

Python SDK:

- Provide promptcompiler.wrap(client).
- Patch official OpenAI clients natively.
- Patch official Anthropic clients natively.
- Preserve normal client calling patterns where possible.

Framework integrations:

- Provide custom callbacks for LangChain.
- Provide Node postprocessors for LlamaIndex.

HTTP proxy:

- Provide optional drop-in proxy server.
- Developers should be able to route standard HTTP requests through PromptCompiler by changing base_url.
- Proxy should preserve provider-compatible request and response shapes where possible.

## 12. System Architecture

### 12.1 Frontend

Framework:

- Next.js with App Router.
- Tailwind CSS.

Editor:

- Monaco Editor.
- Custom syntax highlighting for @pin annotations.
- Prompt inspection and editing.

Visualization:

- Recharts for token component breakdowns.
- Custom SVG overlay algorithms for text heatmapping.
- Side-by-side prompt diffs.

Interactions:

- Framer Motion for compression progress bars.
- Framer Motion for side-by-side diff transitions.

### 12.2 Backend

Core API:

- Python FastAPI.
- Handles routing, orchestration, scoring, compression, and policy enforcement.

NLP and chunking:

- spaCy for sentence boundary detection.
- Sliding-window semantic chunking.
- 256-token window.
- 32-token overlap.

Tokenization:

- Dynamic Tokenizer Engine.
- tiktoken for OpenAI models.
- Anthropic-compatible tokenizers or anthropic-sdk-supported token counting.
- Provider adapters for Gemini and future models.

Embeddings:

- sentence-transformers.
- all-MiniLM-L6-v2 for high-speed routing.
- BGE models for higher-quality fallback.

Caching:

- Redis-backed Semantic Cache.
- Strict correctness guards.
- Similarity threshold >= 0.97.
- Exact entity verification for dates, IDs, and proper nouns.

Evaluation:

- Async LLM-as-judge pipeline.
- Triggered on sampled Layer 2 traffic.
- Default sample rate: 5 percent.

### 12.3 Data and Telemetry Layer

State management and auth:

- Supabase.
- PostgreSQL.
- User accounts.
- Organizations.
- RBAC.
- Billing.
- Quotas.
- Relational settings.

Telemetry and metrics:

- ClickHouse.
- Optimized for high-velocity append-heavy time-series data.
- Stores token counts.
- Stores latency metrics.
- Stores heatmap aggregations.
- Supports thousands of metrics per second without locking the primary relational database.

### 12.4 Integration Layer

SDK and middleware:

- Python SDK.
- promptcompiler.wrap(client).
- Native wrapping for OpenAI and Anthropic clients.

Frameworks:

- LangChain callbacks.
- LlamaIndex Node postprocessors.

HTTP proxy:

- Optional drop-in proxy.
- Developers change base_url to route through PromptCompiler.

## 13. Suggested API Surface

This section expands the implementation shape implied by the product spec.

### 13.1 Analyze Prompt

Endpoint:

POST /v1/analyze

Purpose:

- Analyze prompt structure, token usage, cost, redundancy, and compression opportunities.

### 13.2 Compile Prompt

Endpoint:

POST /v1/compile

Purpose:

- Return an optimized prompt according to mode, budget, and policy.

### 13.3 Session Append

Endpoint:

POST /v1/sessions/{session_id}/append

Purpose:

- Add a turn or tool output to a managed session.
- Trigger adaptive compression if the session crosses the 70 percent budget threshold.

### 13.4 Evaluation Results

Endpoint:

GET /v1/evaluations

Purpose:

- View Layer 1 and Layer 2 quality metrics.

### 13.5 Organization Settings

Endpoint:

GET /v1/org/settings  
PATCH /v1/org/settings

Purpose:

- Configure compression defaults.
- Configure pinned token cap.
- Configure privacy mode.
- Configure Layer 2 sample rate.
- Configure provider credentials.

### 13.6 Metrics

Endpoint:

GET /v1/metrics

Purpose:

- Retrieve usage, savings, latency, and cache metrics.

## 14. Data Model Requirements

### 14.1 Organization

Fields:

- organization_id.
- name.
- plan.
- billing status.
- default compression mode.
- pinned token cap.
- zero-retention enabled.
- Layer 2 evaluation sample rate.
- created_at.
- updated_at.

### 14.2 User

Fields:

- user_id.
- organization_id.
- email.
- role.
- auth provider ID.
- created_at.
- updated_at.

### 14.3 Project or Application

Fields:

- project_id.
- organization_id.
- name.
- default provider.
- default model.
- budget settings.
- privacy settings.
- created_at.
- updated_at.

### 14.4 Request Trace

Fields:

- trace_id.
- organization_id.
- project_id.
- session_id.
- provider.
- model.
- original_token_count.
- optimized_token_count.
- token_reduction_percent.
- estimated_cost_before.
- estimated_cost_after.
- compression_mode.
- cache_status.
- evaluation_status.
- latency_before_estimate.
- latency_after_estimate.
- created_at.

Zero-retention constraint:

- Raw prompt text must not be stored when zero-retention mode is enabled.

### 14.5 Prompt Component

Fields:

- component_id.
- trace_id.
- component_type.
- token_count.
- cost_estimate.
- relevance_score.
- redundancy_score.
- risk_score.
- was_pinned.
- was_removed.
- was_summarized.

### 14.6 Evaluation Result

Fields:

- evaluation_id.
- trace_id.
- layer.
- retention_score.
- factual_consistency_score.
- instruction_adherence_score.
- task_completion_score.
- composite_score.
- judge_model.
- created_at.

### 14.7 Cache Entry

Fields:

- cache_key.
- organization_id.
- project_id.
- provider.
- model.
- embedding_hash.
- entity_fingerprint.
- optimized_payload_reference.
- hit_count.
- created_at.
- expires_at.

Zero-retention constraint:

- Cache design must be compatible with raw text discard policies. If optimized text storage violates zero-retention, cache must be disabled or limited to non-sensitive fingerprints and metrics.

## 15. Metrics and Success Criteria

### 15.1 Target Product Metrics

Token reduction:

- Target: approximately 84 percent in aggressive mode.
- Primary efficiency metric.

Cost reduction:

- Target: approximately 72 percent.
- Directly derived from token reduction after accounting for compression overhead.

LLM-side latency gain:

- Target: approximately 34 percent TTFT improvement.
- Net latency depends on semantic cache and compression overhead.

Layer 1 retention score:

- Target: >= 95 percent.
- Measured using embedding cosine similarity between original and compressed prompt.

Layer 2 output quality:

- Target: >= 4.0 / 5.0 G-Eval composite.
- Criteria: factual consistency, instruction adherence, task completion.

RAG quality:

- Target: >= 0.95 nDCG in benchmarked retrieval scenarios.

### 15.2 Benchmarking Methodology

Initial benchmark suite:

- 500 synthetic multi-turn conversation logs.
- Baseline model: gpt-4o-mini.
- Synthetic logs generated using gpt-4o.
- Five domains:
  - Customer support.
  - Legal Q&A.
  - Coding assistance.
  - General chat.
  - RAG-style retrieval.
- Conversation lengths: 15 to 60 turns.
- Distribution: uniform.

Required benchmark outputs:

- Token reduction.
- Cost reduction.
- TTFT improvement.
- Retention score.
- Output quality score.
- Failure cases.
- Compression overhead.
- Cache hit contribution.

## 16. Competitive Positioning

PromptCompiler is designed to outperform academic compression methods and simple enterprise wrappers by combining optimization, observability, middleware integration, pinned safety controls, and output quality verification.

### 16.1 Capability Comparison

| Capability | RECOMP | Selective Context | LLMLingua | PromptCompiler |
| --- | --- | --- | --- | --- |
| Token budgeting | Yes | No | Partial | Yes |
| Redundancy detection | Yes, summary focus | Yes, information entropy | No | Yes, query-aware |
| Semantic scoring | No | No | Partial | Yes, G-Eval framework |
| Pinned segments | No | No | No | Yes, 25 percent hard cap |
| Output quality A/B | No | No | No | Yes |
| Session-level memory | No | No | No | Yes, 70 percent threshold eviction |
| Prompt heatmaps | No | No | No | Yes |
| SDK / middleware | No | No | Partial | Yes |
| Enterprise zero-retention | No | No | No | Yes |

### 16.2 Differentiation

PromptCompiler's differentiation comes from combining:

- NLP and semantic analysis.
- Systems optimization.
- Developer tooling.
- Quality verification.
- Privacy controls.
- Middleware integrations.

The most important distinction is that PromptCompiler does not simply compress text. It manages context as a production resource and verifies that optimization does not break behavior.

## 17. Privacy, Security, and Compliance Requirements

### 17.1 Zero-Retention Mode

Requirements:

- Raw text processed only in memory.
- Raw text discarded immediately after processing.
- No raw prompt storage.
- No raw response storage unless explicitly allowed.
- Metrics may be stored:
  - Token counts.
  - Component sizes.
  - Latency metrics.
  - Cost estimates.
  - Aggregate heatmap data.
- Layer 2 external judge evaluation disabled if raw text would leave the trusted environment.

### 17.2 RBAC

Requirements:

- Organization-level roles.
- Admin role for billing, quotas, privacy settings, and API keys.
- Developer role for integrations and dashboard access.
- Viewer role for observability-only access.

### 17.3 Quotas

Requirements:

- Organization-level pinned token cap.
- Request-level target budget.
- Project-level usage budgets.
- Evaluation sample rate cap.

### 17.4 Sensitive Data Handling

Requirements:

- Avoid storing raw sensitive text by default for enterprise deployments.
- Make retention behavior explicit in settings.
- Provide clear warnings when evaluation requires external model calls.
- Preserve IDs, dates, names, and other entities during compression.

## 18. UX Requirements

### 18.1 Dashboard Views

Required views:

- Overview.
- Prompt Inspector.
- Session Timeline.
- Token Breakdown.
- Prompt Heatmap.
- Original vs Optimized Diff.
- RAG Chunk Analysis.
- Cache Metrics.
- Evaluation Metrics.
- Organization Settings.
- Integration Setup.

### 18.2 Prompt Inspector

Requirements:

- Use Monaco Editor.
- Support @pin syntax highlighting.
- Show inline token counts.
- Show high-cost regions.
- Show compression suggestions.
- Support side-by-side diff.

### 18.3 Heatmap

Requirements:

- Red for token-heavy and low-relevance regions.
- Yellow for moderate redundancy.
- Green for efficient or high-value context.
- Must support visual inspection of prompt structure.

### 18.4 Settings UI

Requirements:

- Configure default compression mode.
- Configure pinned segment cap.
- Configure zero-retention mode.
- Configure Layer 2 evaluation sampling.
- Configure target token budgets.
- Configure model/provider defaults.

## 19. Rollout Plan

### 19.1 Phase 1: Observability MVP

Scope:

- Prompt Analysis API.
- Dynamic tokenizer routing for initial providers.
- Token breakdown dashboard.
- Prompt Inspector.
- Cost estimation.
- SDK wrapper prototype.
- HTTP proxy prototype.

Goal:

- Make token waste visible before attempting aggressive optimization.

### 19.2 Phase 2: Safe Compression MVP

Scope:

- Lossless mode.
- Duplicate and near-duplicate removal.
- @pin annotation support.
- 25 percent pinned token cap.
- 413 Payload Too Large handling.
- Dry run mode.
- Side-by-side diff.

Goal:

- Provide low-risk savings that developers can trust.

### 19.3 Phase 3: Session and Tool Context Management

Scope:

- Session tracking.
- 70 percent threshold trigger.
- Tool-output compaction.
- Conversation summarization.
- Relevance-aware eviction.

Goal:

- Support long-running chat and agent workflows.

### 19.4 Phase 4: RAG Optimization

Scope:

- Semantic chunking.
- 256-token sliding windows.
- 32-token overlap.
- Query-aware redundancy detection.
- Chunk relevance scoring.
- Source/citation preservation.

Goal:

- Reduce redundant retrieval context without lowering answer quality.

### 19.5 Phase 5: Semantic Cache and Evaluation

Scope:

- Redis-backed semantic cache.
- >= 0.97 similarity threshold.
- Entity verification safety net.
- Layer 1 retention scoring.
- Layer 2 sampled A/B evaluation.
- G-Eval scoring.

Goal:

- Reduce overhead and prove quality impact.

### 19.6 Phase 6: Enterprise Readiness

Scope:

- Supabase/PostgreSQL auth and RBAC.
- ClickHouse telemetry.
- Billing and quotas.
- Zero-retention mode.
- Organization policy controls.
- Framework integrations.

Goal:

- Prepare for production enterprise use.

## 20. Risks and Mitigations

### 20.1 Overcompression Risk

Risk: Compression removes a detail required for the model to answer correctly.

Mitigation:

- Pinned segments.
- Conservative defaults.
- Layer 1 retention checks.
- Layer 2 sampled output evaluation.
- Dry run mode.

### 20.2 False Semantic Cache Hits

Risk: Similar prompts have opposite meanings.

Mitigation:

- >= 0.97 similarity threshold.
- Exact entity matching.
- Risky near-hit fallback.
- Disable cache for high-risk workflows where needed.

### 20.3 Latency Overhead

Risk: Embeddings, summarization, and evaluation add enough latency to offset gains.

Mitigation:

- Cost-benefit heuristic.
- Cache layer.
- Async evaluation.
- Trigger expensive work only when budget pressure justifies it.

### 20.4 Evaluation Cost

Risk: A/B evaluation requires additional model calls.

Mitigation:

- Default 5 percent sample rate.
- Organization-configurable 1 to 20 percent range.
- Disable in zero-retention mode.
- Use cheaper judge models when acceptable.

### 20.5 Provider Tokenizer Drift

Risk: Provider tokenization changes and budget estimates become inaccurate.

Mitigation:

- Provider-specific tokenizer adapters.
- Regular tokenizer validation.
- Conservative buffer margins.

### 20.6 Privacy Conflict

Risk: Quality evaluation or caching stores or transmits sensitive data.

Mitigation:

- Zero-retention mode.
- Disable external judge calls.
- Store only metrics.
- Make retention policy explicit.

### 20.7 Developer Misuse of @pin

Risk: Developers pin too much content and eliminate possible savings.

Mitigation:

- Default 25 percent cap.
- Configurable organization policy.
- 413 rejection when exceeded.
- Dashboard warnings showing pinned token budget.

### 20.8 Competitive Pressure from Provider Caching

Risk: Model providers reduce token costs and latency with native prompt/context caching.

Mitigation:

- Focus on dynamic, messy, non-cacheable context.
- Optimize tool outputs, RAG overlap, and session history.
- Provide observability and quality verification that provider caching does not provide.

## 21. Open Questions

- What exact algorithm will power balanced and aggressive summarization?
- Which model will be used for summarization by default?
- Which judge model will power G-Eval?
- How will PromptCompiler handle structured outputs and function-calling schemas?
- How should cache entries behave in zero-retention mode?
- What are the exact TTL and invalidation policies for semantic cache entries?
- What is the pricing model?
- What provider adapters are required for launch?
- Should @pin be text syntax, structured metadata, or both?
- How should the system identify automatically protected content without relying only on @pin?
- What is the minimum acceptable latency overhead for production requests?
- How will benchmark data be released or audited?
- How will customer-specific evaluation datasets be supported?

## 22. Acceptance Criteria

### 22.1 Prompt Analysis

- Given a prompt and target model, the system returns accurate token counts.
- The system breaks the prompt into structural components.
- The dashboard shows token and cost breakdowns.

### 22.2 Pinned Segments

- Given @pin content, the optimizer preserves it exactly.
- Pinned content is excluded from summarization and redundancy checks.
- If pinned content exceeds the configured quota, the API returns HTTP 413 Payload Too Large.

### 22.3 Compression Modes

- Lossless mode removes duplicates without summarizing.
- Balanced mode summarizes older or lower-priority content while preserving critical facts.
- Aggressive mode targets a token budget while respecting pinned content.

### 22.4 Session Management

- The system tracks accumulated session tokens.
- The system triggers adaptive management after crossing 70 percent of the target token budget.
- The system prioritizes low-relevance content for compression or eviction.

### 22.5 RAG Optimization

- The system identifies redundant chunks.
- The system preserves query-relevant chunks.
- The system reports removed chunk IDs and retained chunk IDs.
- Benchmark RAG quality target remains at or above 0.95 nDCG.

### 22.6 Semantic Cache

- Cache hits require >= 0.97 cosine similarity.
- Entity checks must pass for dates, IDs, and proper nouns.
- Risky near-hits fall back to the standard compression pipeline.

### 22.7 Evaluation

- Layer 1 retention score is computed for compressed prompts.
- Layer 2 A/B evaluation runs on the configured traffic sample.
- Composite output quality target is >= 4.0 / 5.0.
- Layer 2 is disabled in zero-retention mode when external judging would expose raw text.

### 22.8 Zero-Retention

- Raw prompt text is processed in memory only.
- Raw prompt text is not persisted.
- Metrics are stored without raw text.
- External judge calls are disabled unless explicitly allowed.

## 23. Final Product Narrative

PromptCompiler uniquely combines NLP, semantic analysis, systems optimization, developer tooling, and quality evaluation to solve a core problem in production AI applications: uncontrolled context growth.

The product should be understood as context infrastructure for LLM applications. It helps teams see where tokens are going, identify waste, preserve critical information, safely reduce context size, and verify that optimization does not damage final response quality.

The strongest initial product wedge is context observability plus safe compaction for tool-heavy agents, RAG systems, and long-running chat applications. From there, PromptCompiler can expand into a broader platform for prompt compilation, semantic caching, session memory management, enterprise governance, and quality-verified optimization.

