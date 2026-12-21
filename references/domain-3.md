# Domain 3 · Applications of Foundation Models (28%)

Tests: FM selection, inference parameters, RAG and Bedrock Knowledge Bases, vector stores, the customisation ladder, agents vs workflows, prompt engineering and its attacks, how FMs are trained and fine-tuned, and how FM output is evaluated. Aligned to exam guide v1.2.

## Task 3.1 · Describe design considerations for applications that use FMs

🔥 Hot topics: 10.1 FM selection criteria · 10.2 inference parameters · 11.2 when to choose RAG · 11.5 vector stores · 12.2 Bedrock Agents (12.3 MCP, 12.4 AgentCore are covered in domain-2)

| Selection criterion | Consider |
|---|---|
| Cost | price per token, hosting, customisation spend |
| Modality | text, image, audio, video, in and out |
| Latency and size | smaller = faster and cheaper; larger = more capable (model size is the lever when "within 30 seconds" and no training) |
| Multi-lingual | the languages your users need |
| Input / output length | context window and maximum output tokens (max token count differs between Bedrock models) |
| Customisation | fine-tuning, distillation, RAG support; prompt caching |

Prompt caching: reuse a repeated prompt prefix to cut cost and latency; needs a minimum prefix length, has a short TTL (about 5 minutes), and does not apply to batch inference (10.5).

> Remember: Shortlist on these criteria, then test on your own data with Amazon Bedrock Model Evaluation.

| Inference parameter | Controls | Low vs high |
|---|---|---|
| Temperature | randomness of token choice | low: factual Q&A, extraction, code. High: brainstorming, copy |
| Top P | sample from tokens whose cumulative probability reaches P | low: focused. High: diverse |
| Top K | sample from the K most likely tokens | low: focused. High: diverse |
| Max tokens | cap on output length | too low truncates answers; also caps cost |
| Stop sequences | strings that end generation | enforce structure, stop rambling |

Image models: generation steps = more detail (fewer = more abstract); CFG scale = how closely output follows the prompt (higher = more specific).

> Remember: Too random or inconsistent? Lower the temperature. Answer cut off mid-sentence? Raise max tokens.

**RAG flow**: 1 Ingest (S3, Confluence, SharePoint) → 2 Chunk → 3 Embed and store (vector database) → 4 Retrieve (embed the question, find similar chunks) → 5 Augment (add chunks to the prompt) → 6 Generate (FM answers, with citations). Embedding documents and building the index run offline; embedding the user's query is online.

> Remember: RAG = an open-book exam for the model. Fresh, proprietary knowledge, fewer hallucinations, citations, no retraining.

**Amazon Bedrock Knowledge Bases**: fully managed RAG (ingestion, chunking, embedding, retrieval, citations). Data sources: S3, web crawler, Confluence, SharePoint, Salesforce. APIs: RetrieveAndGenerate (answer with citations) or Retrieve (chunks only, you write the prompt). Chunking: fixed-size with overlap, hierarchical, semantic, none. Vector stores: OpenSearch Serverless (default), Aurora PostgreSQL, Neptune Analytics, S3 Vectors, Pinecone. Structured data: natural language to SQL over stores such as Redshift.

> Remember: "Managed RAG with source attribution and minimal code" = Bedrock Knowledge Bases.

| Where to store embeddings | Remember it for |
|---|---|
| Amazon OpenSearch Service | k-NN vector search, Serverless vector engine; the default exam answer |
| Aurora PostgreSQL / RDS for PostgreSQL | pgvector extension; you already run PostgreSQL |
| Amazon Neptune (Analytics) | graph plus vectors; relationships between entities (GraphRAG); Neptune ML = graph-based ML |
| Amazon DocumentDB | vector search for MongoDB-compatible apps (pick only when the stem says MongoDB; not a Bedrock KB store) |
| Amazon S3 Vectors | low-cost, durable vector storage at large scale |

> Remember: Already on PostgreSQL = pgvector. Relationships = Neptune. Otherwise OpenSearch.

**Customisation ladder, cheapest to most expensive**: 1 Prompt engineering (in-context learning, no training, more tokens per call) → 2 RAG (no training; adds retrieval and vector storage) → 3 Fine-tuning (labelled data, training compute, custom-model hosting) → 4 Continued pre-training (large unlabelled domain corpus) → 5 Pre-training (from scratch, rarely justified). Distillation sits to the side: a small student copies a big teacher for cheaper inference.

> Remember: Climb only as high as you need.

| | In-context learning | RAG | Fine-tuning |
|---|---|---|---|
| Changes weights? | no | no | yes: a new custom model |
| Solves | task and format via examples in the prompt | missing or changing knowledge; citations | behaviour, tone, style, specialised task |
| Cost | tokens on every call | retrieval plus vector database | upfront training plus hosting |
| To update | edit the prompt | re-sync the documents | retrain |

> Remember: Knowledge problem = RAG. Behaviour problem = fine-tuning. Few-shot = in-context learning; nothing is retrained.

| Agents and workflows | Workflow | Agent |
|---|---|---|
| Steps | fixed, predefined (Bedrock Flows) | model chooses steps and tools at run time |
| Strength | predictable, auditable, easy to test; known, compliance-heavy processes | flexible for open-ended tasks; needs guardrails, policies, human approval |

Business uses: claims processing, IT help desk resolution, bookings / refunds / order changes, code migration.

> Remember: Bedrock Agents = instructions + action groups (Lambda or OpenAPI) + knowledge bases. "Must act in backend systems" = agent.

## Task 3.2 · Choose effective prompt engineering techniques

🔥 Hot topics: 13.2 prompting techniques · 13.5 cheapest customisation first · 13.7 Prompt Management · 14.1 prompt risk overview

**Anatomy of a prompt**: Instruction (the task) · Context (role and background: "You are a claims analyst") · Input data (the text or question) · Output indicator (format, length, tone) · Negative prompt (what to avoid; for images "no text, no blur") · System prompt (persistent role and rules framing every user message).

> Remember: ICIO: Instruction, Context, Input, Output. Add negative prompts to fence it in.

| Technique | How | Use when |
|---|---|---|
| Zero-shot | task only, no examples | simple, common tasks |
| Single-shot | one worked example | show the format once |
| Few-shot | several examples | output is inconsistent or the format is unusual |
| Chain-of-thought | "think step by step" | maths, logic, multi-step reasoning |
| Prompt template | reusable prompt with variables | consistency at scale |
| Prompt chaining | one prompt's output feeds the next (sequential subtasks) | complex tasks in stages |
| ReAct | reason, act with a tool, observe, repeat | agents |

> Remember: Inconsistent format? Few-shot. Bad reasoning? Chain-of-thought.

**Best practices**: specific and concise · give context and examples · structure with delimiters or XML tags · experiment and iterate · guardrails (rules in the prompt plus Bedrock Guardrails) · version it with Bedrock Prompt Management (store, test, version, roll back, deploy by ID; variables for templates; a tools configuration lets a prompt call an external API).

> Remember: Prompt engineering is the first and cheapest lever. Prompt Management makes changes governed and reversible.

| Risk | What happens | Defence |
|---|---|---|
| Prompt injection / hijacking | input overrides instructions ("ignore previous instructions"), even hidden in documents | Guardrails prompt attack filter; input validation; separate data from instructions |
| Jailbreaking | role play or hypotheticals bypass safety rules | Guardrails, safety-tuned models, monitoring |
| Exposure / leaking | model reveals its system prompt or sensitive data | no secrets in prompts; output filtering; PII masking |
| Poisoning | malicious data planted in training data or a knowledge base | curated sources, data validation, access control |

Named patterns (14.2): ignoring the prompt template ("disregard"), extracting the prompt template or chat history, fake completion, persona switches.

> Remember: Injection = hijack the instructions. Jailbreak = escape the rules. Poisoning = corrupt the data.

## Task 3.3 · Describe the training and fine-tuning process for FMs

🔥 Hot topics: 15.3 continued pre-training · 15.4 fine-tuning · 15.9 custom models on Bedrock

| Stage | Data | Purpose | Cost |
|---|---|---|---|
| Pre-training | massive, unlabelled | general capability (self-supervised) | highest |
| Continued pre-training | unlabelled domain text | deeper domain knowledge (legal, medical) | high |
| Fine-tuning | labelled prompt-response pairs | a specific task, style or format | medium |
| Distillation | a teacher model's outputs | a smaller, faster, cheaper student | medium |

> Remember: Unlabelled domain corpus = continued pre-training. Labelled pairs = fine-tuning.

**Fine-tuning methods**: Instruction tuning (prompt and response pairs teach instruction following) · Domain adaptation (tune on specialist data) · Transfer learning (reuse a pre-trained model for a new task; the idea, fine-tuning is the usual way) · Continued pre-training · Parameter-efficient fine-tuning (LoRA: update a small set of weights) · RLHF (humans rank outputs, a reward model guides reinforcement learning).

> Remember: Transfer learning is the idea; fine-tuning is the usual way to do it.

**Data preparation**: curation (clean, de-duplicate, strip PII and toxic content) · governance (rights, consent, licensing, lineage) · size (quality beats quantity) · labelling (accurate, consistent; Ground Truth helps) · representativeness (balanced, diverse) · Bedrock format: JSONL prompt-completion pairs in Amazon S3.

> Remember: Fine-tuning amplifies whatever is in the data, including errors and bias.

**RLHF**: 1 the model produces several answers → 2 humans rank them → 3 a reward model learns those preferences → 4 RL tunes the FM to maximise the reward.

> Remember: Bedrock customisation creates a private custom model; the base model never changes. Custom models are usually served with Provisioned Throughput.

## Task 3.4 · Describe methods to evaluate FM performance

🔥 Hot topics: 16.1 evaluation methods · 16.2 text metrics

| Method / metric | Measures | Use for |
|---|---|---|
| ROUGE | recall-oriented word overlap with a reference | summarisation |
| BLEU | precision-oriented word overlap | translation |
| BERTScore | semantic similarity via embeddings | paraphrase-tolerant scoring; default accuracy metric for summarisation in Bedrock automatic evaluation |
| Perplexity | how well the model predicts text (lower is better) | language modelling |
| Benchmark datasets | standard tests (MMLU, HELM, GLUE) | comparing models; least effort for bias and toxicity checks |
| Human evaluation | people rate tone and helpfulness | subjective quality; human-in-the-loop review |
| LLM-as-a-judge | a strong model scores outputs against criteria (correctness, completeness, helpfulness, faithfulness...) | human-like scoring at scale |

Real-world performance = A/B testing with users. Business fit = alignment with the specific use case, not benchmark scores.

> Remember: ROUGE: Recall, summaRies. BLEU: Bilingual, translation. Bedrock Model Evaluation runs automatic, human and LLM-as-a-judge.

| Evaluate | Measure |
|---|---|
| RAG retrieval | context relevance and coverage: were the right chunks fetched? |
| RAG generation | faithfulness (grounded), answer relevance, citation accuracy |
| Agents | task completion rate, tool selection, steps, latency, cost (AgentCore Evaluations) |
| Workflows | end-to-end success and error rates |
| Business fit | productivity, user engagement, task completion rate |
| Value | user satisfaction, cost per interaction, ROI |

> Remember: Evaluate the system, not just the model: a perfect model still fails on bad retrieval.

## Stem signal → Answer

| Stem says | Answer | Topic |
|---|---|---|
| 🔥 responses too random / inconsistent | Lower the temperature | 10.2 |
| 🔥 answers cut off | Raise max tokens | 10.2 |
| 🔥 respond within 30 seconds, pre-trained, no training | Model size (smaller = faster) | 10.1 |
| 🔥 one prompt for all Bedrock LLMs, which can differ | Maximum token count | 10.1 |
| images too random, not specific to the prompt | Raise CFG scale | 10.3 |
| image more detailed or more abstract | Generation steps | 10.3 |
| 🔥 up-to-date company documents; supplement the FM with private data | RAG (Bedrock Knowledge Bases) | 11.2 |
| 🔥 rapidly changing inventory data, no MCP in options | RAG | 11.2 |
| RAG steps that run offline | Embed the documents and build the search index | 11.3 |
| return only the relevant passages, developers write their own prompts | Retrieve API (RetrieveAndGenerate writes the answer) | 11.4 |
| 🔥 already running PostgreSQL | pgvector on Aurora / RDS for PostgreSQL | 11.5 |
| 🔥 graph-based ML, relationships, fraud investigation | Amazon Neptune | 11.5 |
| 🔥 already on a MongoDB-compatible database, add vector search | Amazon DocumentDB | 11.5 |
| 🔥 process requests and invoke the appropriate API calls, complete bookings | Bedrock Agents (Knowledge Bases only retrieve) | 12.2 |
| same steps in the same order / decide at runtime which API to call | Bedrock Flows / Bedrock Agents | 12.5 |
| 🔥 inconsistent output format | Few-shot prompting | 13.2 |
| 🔥 multi-step reasoning errors | Chain-of-thought | 13.2 |
| 🔥 breaks a complex task into subtasks sent sequentially | Prompt chaining (not tree of thoughts) | 13.2 |
| 🔥 MOST cost-effective / LEAST effort to improve responses | Prompt engineering | 13.5 |
| exclude certain characteristics from the generated image | Negative prompts (mask prompts are for editing) | 13.3 |
| use content from previous customer messages in the chat | Add the messages to the model prompt | 13.4 |
| 🔥 reuse a standard template with variables; version and roll back prompts | Bedrock Prompt Management | 13.7 |
| 🔥 reusable prompt must call an external API | Tools configuration (variables only fill blanks) | 13.7 |
| 🔥 Bedrock agent works, add examples to improve accuracy | Modify the agent's advanced prompts | 13.7 |
| 🔥 "ignore previous instructions" | Prompt injection | 14.1 |
| 🔥 get around the safety features | Jailbreak | 14.1 |
| 🔥 directly exposes the configured behaviour | Extracting the prompt template (ignoring = disregarding it) | 14.1 |
| 🔥 bad data planted in the knowledge base / model serves the attacker / private data in output | Poisoning / hijacking / exposure | 14.1 |
| prompting technique that helps defend against injection | Adversarial prompting | 14.3 |
| 🔥 change tone, style or format; 100 example conversations to match tone | Fine-tuning (Bedrock fine-tuning job) | 15.4 |
| 🔥 prompt attempts still fail on complex scientific terms | Domain adaptation fine-tuning | 15.4 |
| labelled prompt-completion pairs, JSON(L) in S3 | Fine-tuning dataset format | 15.8 |
| instruction-based fine-tuning data | Pairs of questions and answers (not one merged file) | 15.8 |
| 🔥 unlabelled domain corpus; only internal documents or papers | Continued pre-training | 15.3 |
| 🔥 benefit of ongoing pre-training | Improved model performance over time | 15.3 |
| smaller copy of a big model | Distillation | 15.7 |
| humans rank outputs | RLHF | 15.6 |
| 🔥 summarisation metric | ROUGE | 16.2 |
| 🔥 translation metric; quality of the summary translations | BLEU | 16.2 |
| 🔥 semantic similarity, paraphrase-tolerant; Bedrock automatic evaluation of summaries | BERTScore | 16.2 |
| 🔥 evaluate bias or toxicity, LEAST administrative effort | Benchmark datasets | 16.1 |
| 🔥 performance in real-world applications | A/B testing with users | 16.1 |
| effectively meets business objectives | Assess alignment with specific use cases | 16.5 |
| retrieved documents fit the question / answers stay true to documents | Context relevance / Faithfulness | 16.4 |
| address all parts of each question (LLM-as-a-judge) | Completeness | 16.3 |
| evaluate and monitor RAG accuracy and relevance | Human evaluation plus automated tools | 16.4 |

## Traps

- Cost ladder: prompt engineering → RAG → fine-tuning → continued pre-training → pre-training. "LEAST effort / MOST cost-effective" means start at the bottom rung that works; a stem saying prompts already failed rules out few-shot.
- Labelled prompt-completion pairs = fine-tuning; unlabelled documents = continued pre-training; if the goal is only to answer from documents, choose RAG.
- Knowledge problem = RAG; behaviour, tone, style problem = fine-tuning. RAG does not change tone.
- Few-shot examples in a prompt are in-context learning: no weights change. Only fine-tuning, continued pre-training and distillation do.
- Temperature is an inference parameter, not a training knob. Top K / Top P limit candidates; max tokens limits length; stop sequences decide where to end.
- ROUGE vs BLEU: read what is being scored. "Summary translations" are translations, so BLEU. BERTScore matches meaning when wording differs.
- Injection overrides the app's instructions; jailbreak bypasses the model's safety; extracting reveals the prompt; ignoring disregards it. Poisoning is corrupted data, not a prompt trick.
- Knowledge Bases retrieve; Agents act (call APIs, complete transactions). A stem needing both uses Agents + Knowledge Bases.
- Retrieve returns chunks only; RetrieveAndGenerate returns a cited answer. Embedding the user's query is always online.
- Distractors for vector stores: Athena, Redshift, EMR, DynamoDB and AI services such as Comprehend or Textract. DocumentDB only when the stem names MongoDB.
- Evaluate RAG in two stages (retrieval and generation); latency or token speed says nothing about answer quality.
- Fine-tuning a biased custom model: add diverse data and fine-tune again; pre-training anew is far costlier.
- An agent that must reach external services and context when it needs them → MCP, the standard protocol, not a custom API built for each agent.
