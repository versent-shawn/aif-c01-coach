# Domain 2 · Fundamentals of GenAI (24%)

Tests: tokens, embeddings, chunking, transformers, generative model types, the FM lifecycle, context engineering, agents and MCP, GenAI strengths, limits and business metrics, Bedrock vs JumpStart vs SageMaker AI, Nova / Kiro / Quick, pricing modes and cost levers. The deck puts agents and context engineering under Task 2.1; that numbering is kept. Aligned to exam guide v1.2.

## Task 2.1 · Explain the basic concepts of generative AI

🔥 Hot topics: 07.2 embeddings, vectors, chunking · 07.4 generative model types · 07.6 GenAI use cases · 12.3 MCP

**Building blocks**: Token ≈ 4 characters or 0.75 words, the billing unit · Context window = max tokens (input plus output) in one request · Embedding = vector of numbers capturing meaning, similar meanings sit close · Vector database = stores embeddings for fast similarity search · Chunking = split documents before embedding (fixed-size, hierarchical, semantic) · Transformer = self-attention over all tokens in parallel, predicts the next token.

> Remember: Text becomes tokens, tokens become embeddings (vectors), vectors go in a vector database for similarity search.

| Model | One line |
|---|---|
| Foundation model | huge model pre-trained on broad data, adapts to many tasks |
| LLM | an FM for text in, text out |
| Multi-modal | mixes text, image, audio, video as input or output |
| Diffusion | creates images by removing noise step by step (Stable Diffusion, Nova Canvas) |
| Embedding model | turns content into vectors (Titan Text Embeddings, Nova multimodal embeddings) |
| GANs and VAEs | older approaches: generator vs discriminator; encoder-decoder |

> Remember: Text-to-image = diffusion. "Describe this photo" = multi-modal.

**FM lifecycle**: 1 Data selection → 2 Model selection → 3 Pre-training (self-supervised, unlabelled) → 4 Fine-tuning (labelled task data) → 5 Evaluation (benchmarks, humans, metrics) → 6 Deployment (API or endpoint) → 7 Feedback.

> Remember: Most organisations start at model selection with a pre-trained FM. Pre-training yourself is rare and very expensive.

**Good fit**: summarisation, translation, drafting, assistants and customer service agents, code generation and migration, image / video / audio generation, semantic search and recommendations. **Poor fit**: exact calculations, deterministic rule-based decisions, guaranteed outcomes, decisions needing full explanation. **Advantages (ARCS)**: Adaptability, Responsiveness, Conversational, Scale.

> Remember: Advantages = ARCS: Adaptability, Responsiveness, Conversational, Scale.

**Token-based pricing, effect on cost and performance** (v1.2 objective): input and output tokens are priced separately and output usually costs more; chat apps resend history each turn so tokens grow; longer output means higher latency; the context window caps input plus output (09.5).

| | Prompt engineering | Context engineering |
|---|---|---|
| Manages | the instruction wording: role, task, format, examples | everything in the context window: system instructions, retrieved chunks, chat history, memory, tool definitions and results |
| How | iterate on phrasing | retrieve only what is relevant; summarise or trim history |

Irrelevant context costs tokens and hurts accuracy.

> Remember: Prompt engineering = what you ask. Context engineering = what the model knows when you ask.

**Agent anatomy**: Goal (instructions: role, task, rules) → Reason and plan (FM breaks the task into steps) → Act (calls tools: APIs, databases, code) → Observe (reads results) → Remember (short-term session memory, long-term memory) → Repeat or finish (loop until done, human approval where needed). ReAct = reason, act, observe.

> Remember: Agent = model + tools + memory + loop (ReAct: reason, act, observe). RAG only retrieves; agents act.

| Connect and coordinate | Meaning |
|---|---|
| MCP | open standard (from Anthropic) linking agents to tools and data; host embeds the assistant, client manages connections, server exposes tools |
| A2A | Agent2Agent protocol: agents talking to other agents |
| Supervisor | an orchestrator delegates to specialist sub-agents; hierarchical = layers of supervisors |
| Sequential | pipeline, each agent's output feeds the next |
| Swarm / peer-to-peer | agents hand off to each other directly, no supervisor |

Fixed-step workflow orchestration = Bedrock Flows (see domain-3, Task 3.1).

> Remember: MCP = agent to tools. A2A = agent to agent. More agents = more specialisation, but more tokens and latency.

## Task 2.2 · Understand the capabilities and limitations of GenAI for solving business problems

🔥 Hot topics: 08.2 GenAI limitations · 08.4 business value and metrics

| Limitation | What it means | Mitigation |
|---|---|---|
| Hallucination | confident but false output | RAG grounding, contextual grounding check, human review |
| Nondeterminism | same prompt, different answers | lower temperature, prompt templates, evaluation |
| Interpretability | can't see why it answered | citations, documentation, human oversight |
| Inaccuracy and bias | outdated or skewed training data | RAG for fresh data, diverse data, bias testing |
| Toxicity | harmful or offensive output | Bedrock Guardrails content filters |
| Cost | token spend grows with usage | smaller models, caching, concise prompts |

> Remember: "Model invents facts" = hallucination. "Different answer each run" = nondeterminism.

**Choosing a model and measuring value**: Capability (model type, modality, task fit, quality on your own data) · Performance (latency, throughput) · Constraints (context window, languages, model size, customisation) · Compliance and cost (data residency, licensing, price per token) · Business value (ROI, average revenue per user, customer lifetime value, conversion rate) · Efficiency and quality (time saved, accuracy, cross-domain performance). Operational metrics (08.4): financial effect = cost per conversation; agent effort = average call duration; engagement / order value / return visits = CTR / AOV / retention rate.

> Remember: Pick the smallest, cheapest model that meets the quality bar, then prove it with a business metric.

## Task 2.3 · Describe AWS infrastructure and technologies for building GenAI applications

🔥 Hot topics: 09.1 Bedrock overview · 09.2 Bedrock vs JumpStart vs SageMaker AI · 09.3 Quick and Kiro · 09.4 Nova and Titan · 09.5 pricing modes · 12.4 AgentCore

**Amazon Bedrock**: serverless API to FMs from Amazon (Nova) and others (Anthropic, Meta, Mistral). Knowledge Bases = managed RAG with citations · Agents and Flows = managed agents with action groups, visual workflows · Guardrails = content, topic, PII, grounding and reasoning checks · Prompt Management versions prompts, Model Evaluation compares models · private customisation (fine-tune, continued pre-training, distil); your data never trains base models.

> Remember: "Use FMs with no infrastructure to manage" = Amazon Bedrock.

| | Amazon Bedrock | SageMaker JumpStart | SageMaker AI |
|---|---|---|---|
| What | FMs through an API | pre-trained open models to deploy | build, train, deploy any model |
| Infrastructure | serverless | your SageMaker endpoint | your instances, full control |
| Effort | lowest | medium | highest |
| Pricing | per token or Provisioned Throughput | per instance hour (idle too) | per instance hour |
| Pick when | fastest path to GenAI | a specific open model in your account | custom ML or full control |

PartyRock = zero-code playground on Bedrock for learning and prototypes, not production.

> Remember: Control and responsibility rise left to right: Bedrock, then JumpStart, then SageMaker AI.

| Agent tooling | What to remember |
|---|---|
| Strands Agents | open-source SDK; model-driven agents in a few lines; MCP and multi-agent support |
| Bedrock Agents | managed, configuration-based: instructions, action groups, knowledge bases |
| AgentCore Runtime | serverless hosting, per-session isolation, any framework, any model |
| AgentCore Memory | short-term and long-term context |
| AgentCore Gateway | turns APIs and Lambda functions into agent tools; connects MCP servers |
| AgentCore Identity and Policy | who can call the agent and whose access it uses; which actions it may take |
| Browser, Code Interpreter, Observability, Evaluations | built-in tools, tracing and dashboards, quality scoring |

> Remember: Strands builds the agent. AgentCore runs it securely in production.

**Other in-scope services**: Amazon Nova = Micro (text, cheapest), Lite (multimodal, cheapest), Pro, Premier; Canvas (image), Reel (video), Sonic (speech) · Kiro = agentic IDE and CLI, spec-driven development · Amazon Quick = agentic workspace for business users (chat agents, Quick Sight BI, Research, Flows, Automate; formerly QuickSight) · AWS Transform (v1.1) = agentic AI to migrate and modernise mainframe, VMware, .NET · Trainium for training, Inferentia for low-cost inference. Amazon Q Developer and Q Business are not on the v1.2 in-scope list; older questions still use them as answers, so choose Kiro / Quick only when the options include them and the stem fits (09.3).

> Remember: Developer = Kiro. Business user = Amazon Quick. Legacy modernisation = AWS Transform.

**Why build GenAI on AWS**: lower barrier to entry (managed APIs, no GPU fleet or ML team) · speed to market (prototype in days) · cost-effectiveness (pay as you go, choose model size and pricing mode) · security (encryption, IAM, VPC, PrivateLink, data not shared with model providers) · compliance (inherits ISO, SOC; Bedrock is HIPAA eligible) · safety (Guardrails plus the shared responsibility model).

> Remember: The guide's advantage words: accessibility, lower barrier to entry, efficiency, cost-effectiveness, speed to market.

| Pricing option / lever | How it works | Best for |
|---|---|---|
| On-demand | pay per input and output token, no commitment | variable or unpredictable traffic |
| Provisioned Throughput | buy model units for guaranteed throughput; optional 1 or 6-month term | steady high volume; serving custom models |
| Batch inference | asynchronous jobs at a lower price (about 50%) | large, non-urgent workloads |
| Prompt caching | reuse a repeated prompt prefix | long repeated context; cuts cost and latency |
| Cross-Region inference | spread requests across Regions | availability and throughput |
| Smaller model, shorter prompts | fewer, cheaper tokens | everything, if quality holds |

Regional coverage and availability: not every model or feature is in every Region, prices vary by Region, and data residency rules can limit the choice (v1.2 objective; 09.6).

> Remember: Output tokens usually cost more than input tokens. Custom models add training, storage and hosting cost.

## Stem signal → Answer

| Stem says | Answer | Topic |
|---|---|---|
| 🔥 creates images from text | Diffusion model | 07.4 |
| 🔥 design a search application for queries with text and images | Multi-modal embedding model | 07.2 |
| identify its products in images | Multimodal understanding LLM (diffusion only generates) | 07.5 |
| 🔥 same prompt / same input, different answers | Nondeterminism: lower the temperature | 08.2 |
| 🔥 confident but false answer | Hallucination: ground with RAG | 08.2 |
| complex hard-coded logic, scale across markets | Adaptability | 08.1 |
| 🔥 measure the financial effect of the chatbot | Cost for each customer conversation | 08.4 |
| 🔥 reduce the effort agents need during support calls | Average call duration (not first contact resolution) | 08.4 |
| 🔥 how engaging / total purchase value / users come back | CTR / AOV / retention rate | 08.4 |
| 🔥 revenue per user per month / total revenue over the relationship / share who buy | ARPU / CLV / conversion rate | 08.4 |
| 🔥 use FMs with no infrastructure to manage | Amazon Bedrock | 09.1 |
| 🔥 load proprietary model weights, no infrastructure | Bedrock Custom Model Import (no PT needed) | 09.1 |
| 🔥 specific open model in my account; pre-trained models, templates, notebooks | SageMaker JumpStart | 09.2 |
| 🔥 learn GenAI in an experimental, zero-code environment, cheapest | PartyRock | 09.2 |
| 🔥 AI-assisted IDE; spec-driven development | Kiro (no Kiro in options: Q Developer; CodeGuru only reviews code) | 09.3 |
| 🔥 ask in plain English, auto-generate sales charts, dashboards | Amazon Quick (formerly Q in QuickSight) | 09.3 |
| modernize legacy .NET / mainframe, migrate VMware with agentic AI | AWS Transform | 03.9 |
| 🔥 cheapest, fastest Nova text model | Nova Micro | 09.4 |
| 🔥 multimodal, multilingual, MOST cost-effective | Nova Lite | 09.4 |
| 🔥 generate video / images / real-time speech | Nova Reel / Canvas / Sonic | 09.4 |
| 🔥 steady high volume or custom model | Provisioned Throughput | 09.5 |
| 🔥 custom model trained in Bedrock, use it on Bedrock | Purchase Provisioned Throughput (SageMaker endpoint and Model Registry are distractors) | 09.5 |
| 🔥 limited budget, no commitment, unpredictable usage | On-demand | 09.5 |
| 🔥 not immediate, large volume of prompts | Batch inference (about 50% price) | 09.5 |
| 🔥 factor that drives inference cost | Number of tokens (input + output) | 09.5 |
| 🔥 10 few-shot examples, invoked once daily, lower monthly bill | Cut tokens in the prompt | 09.5 |
| same long system prompt and document on every request | Prompt caching | 10.5 |
| requests throttled during spikes, no capacity purchase | Cross-Region inference | 09.6 |
| 🔥 run any agent framework securely at scale | AgentCore Runtime | 12.4 |
| 🔥 turn existing APIs into agent tools | AgentCore Gateway | 12.4 |
| 🔥 remember earlier chat and next week's preference | AgentCore Memory (short-term and long-term) | 12.4 |
| 🔥 score whether the agent finished tasks and picked the right tools | AgentCore Evaluations (traces and dashboards = Observability) | 12.4 |
| 🔥 dashboards / execute code securely / browser runtime | Observability / Code Interpreter / Browser | 12.4 |
| 🔥 standard way to connect agents to tools | MCP (agent to agent is A2A) | 12.3 |
| 🔥 check live inventory in the warehouse system | MCP (RAG searches pre-indexed documents) | 12.3 |
| 🔥 embeds the assistant / manages connections / exposes tools | MCP host / client / server | 12.3 |
| write an agent in Python code, open-source SDK | Strands Agents (not AgentCore Runtime) | 12.5 |
| one agent hands each part to a specialist and combines answers | Supervisor (swarm has no supervisor, sequential is a fixed pipeline) | 12.1 |
| use context engineering to improve summaries | Put reviewed, approved examples in the prompt | 13.4 |

## Traps

- Nondeterminism is "different each time"; hallucination is "wrong content". Predictability is not a GenAI advantage.
- Custom model on Bedrock = buy Provisioned Throughput; a SageMaker endpoint or Model Registry looks right but is another path. Custom Model Import needs no PT.
- PT is wasteful at low use; a JumpStart endpoint bills while idle. "Low usage / unpredictable / cheapest" stems pick neither.
- Nova Micro reads text only; Lite, Pro, Premier read image and video but output text; only Reel generates video. Titan Image Generator is the older Canvas. Older questions use the Nova 1 names; a Nova 2 generation also exists.
- Q Developer and Q Business are not on the v1.2 in-scope list; Quick was QuickSight, so old "Q in QuickSight" stems now map to Amazon Quick. For code-assistant stems choose Kiro only when options have it and the stem says spec-driven or agentic IDE.
- Bedrock Agents = configure (action groups); AgentCore = host any framework; Strands = SDK to write the agent; Flows = fixed workflow; Marketplace = model catalogue. "Will decide deployment later" is not a requirement.
- MCP fetches live external data; RAG searches pre-indexed documents. Pick RAG for fast-changing data only when MCP is not an option.
- Agent memory is AgentCore Memory, not invocation logging and not a larger context window.
- A "context engineering" answer changes the input content (add examples), not a bigger context window.
- Prompt caching needs a repeated prefix. Distractors that train or retrain a model to save cost are wrong.
- An embedding model outputs vectors; it neither generates text nor "understands" images. Multimodal understanding does.
- Code generation for developers → a code-recommendation tool inside the IDE (Kiro, or Amazon Q Developer in older questions), not a generic NLP tool.
- "Raise revenue with GenAI": agree measurable, revenue-linked goals with stakeholders first; customer satisfaction alone does not measure revenue.
