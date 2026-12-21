# Commonly confused pairs (all domains)

Find the verb and object in the stem (label what? monitor what? review what?), then pick. Use these rows to explain a wrong answer or to build distractors.

## SageMaker family

| A | B | How to tell (stem signal) |
|---|---|---|
| Canvas | Data Wrangler | "no code, forecast" = Canvas; Wrangler only prepares data |
| JumpStart | Studio | "pre-trained models, templates, notebooks" = JumpStart; Studio is the IDE |
| Studio | Model Dashboard | prepare, train, deploy vs only view models and alerts |
| Ground Truth | A2I | labels training data vs humans review live predictions; no workforce to manage = Plus |
| Clarify | Model Monitor | bias and SHAP before deployment vs drift (incl. bias drift) in production |
| Model Cards | AI Service Cards | your own model vs AWS's service; you cannot write a service card |
| Model Cards | Registry / Catalog | documentation vs model versions and approval vs "only approved data" |
| Asynchronous | Batch transform | queued, 1 GB / 1 hour, near real-time vs whole dataset offline, no endpoint |

## Bedrock customisation and hosting

| A | B | How to tell (stem signal) |
|---|---|---|
| RAG | Fine-tuning | missing or changing knowledge, citations vs tone, style, format |
| Fine-tuning | Continued pre-training | labelled prompt-completion pairs vs unlabelled domain documents |
| Fine-tuning | Distillation | better at one task vs smaller, faster, cheaper student |
| In-context learning | Fine-tuning | examples in the prompt, no weights change vs a new custom model |
| Prompt engineering | Context engineering | wording of the instruction vs curating everything in the context window |
| Provisioned Throughput | On-demand | steady volume or custom model vs spiky, no commitment |
| Provisioned Throughput | Custom Model Import | model customised in Bedrock needs PT; imported weights do not |
| Prompt caching | Cross-Region inference | repeated long prefix, cost vs throttling at spikes, availability |
| Bedrock | JumpStart | managed API, nothing to run vs a specific open model on your endpoint |
| Retrieve | RetrieveAndGenerate | chunks only vs a cited generated answer |
| OpenSearch / pgvector | Neptune / DocumentDB | default or "already on PostgreSQL" vs entity relationships or "MongoDB-compatible" |
| Guardrails | Model Evaluation | run-time filtering vs pre-launch scoring |
| Content filters | Denied topics | AWS predefined harmful categories vs subjects you define |
| Contextual grounding check | Automated Reasoning | "not supported by the source" vs "formal logical policy rules" |

## Agents

| A | B | How to tell (stem signal) |
|---|---|---|
| Bedrock Agents | AgentCore | configure instructions and action groups vs host any framework or model at scale |
| Strands Agents | AgentCore Runtime | write the agent (open-source SDK) vs run it in production |
| Bedrock Agents | Knowledge Bases | act, call APIs, complete bookings vs only retrieve documents |
| Bedrock Flows | Bedrock Agents | same steps in the same order vs decide at runtime which API to call |
| MCP | A2A | agent to tools and data vs agent to agent |
| MCP | RAG | live data from an external system vs pre-indexed documents |
| MCP host | client / server | host embeds the assistant; client manages connections; server exposes tools |
| Supervisor | Swarm / Sequential | one orchestrator delegates vs peers hand off directly vs fixed pipeline |
| AgentCore Observability | Evaluations | traces and dashboards vs automated quality scores |
| AgentCore Identity | Policy | who the agent is and whose access it uses vs which tools and actions it may use |
| Injection | Jailbreak | "ignore previous instructions" vs "get around the safety features" |
| Extracting | Ignoring the template | "reveal the configured behaviour" vs "disregard the instructions" |

## Security and governance

| A | B | How to tell (stem signal) |
|---|---|---|
| CloudTrail | Invocation logging | who called which API vs prompt and response content |
| CloudTrail | CloudWatch | who did what vs metrics, alarms, token usage |
| Config | Trusted Advisor | your company's rules, continuous vs AWS best practice, idle resources |
| Config | Audit Manager | judges configuration compliance vs collects evidence for audit reports |
| Config | Inspector | configuration compliance vs software vulnerabilities (CVEs) |
| Artifact | Audit Manager | AWS's and ISV reports, BAA vs evidence from your own accounts |
| Macie | Guardrails PII filter | PII at rest in S3 vs PII in live prompts and responses |
| PrivateLink | KMS / TLS / IAM | network path, not the public internet vs encryption vs who can call |
| Network isolation | IAM | no outbound network for SageMaker jobs vs permissions |
| Pseudonymisation | Anonymisation | reversible with a key, still personal data vs irreversible |
| Retention | Residency / Lifecycle | how long vs which Region or country vs the whole path |
| Scope 3 | Scope 4 / 5 | app on a Bedrock base model vs fine-tuned vs self-trained (most responsibility) |
| Safety | Controllability / Veracity | prevent harm vs monitor and steer vs correct on odd inputs |
| Explainability | Transparency | why this prediction vs how it was built and its limits |

## Managed AI and GenAI services

| A | B | How to tell (stem signal) |
|---|---|---|
| Textract | Rekognition | documents, forms, tables vs scenes, faces, objects |
| Transcribe | Polly / Translate / Lex | speech to text vs text to speech vs language to language vs chatbot |
| Personalize | Kendra | per-user recommendations vs enterprise document search |
| Comprehend | Comprehend Medical / HealthScribe | general text vs medical entities vs dictation to clinical notes |
| Rekognition moderation | Comprehend toxicity | images and video vs text comments |
| AWS Transform | Translate / Transcribe | agentic migration of .NET, mainframe, VMware vs language and speech |
| Kiro | Q Developer / CodeGuru | spec-driven agentic IDE vs inline suggestions vs code review |
| Amazon Quick | Q Business / QuickSight | business-user workspace and BI; Q is not on the v1.2 in-scope list |
| Nova Micro | Lite / Reel / Canvas / Sonic | text-only cheapest vs multimodal vs video vs image vs speech |
| Trainium | Inferentia | training vs low-cost inference |

## Metrics and concepts

| A | B | How to tell (stem signal) |
|---|---|---|
| Precision | Recall | avoid false positives ("don't cry wolf") vs avoid false negatives ("don't miss any") |
| Accuracy | F1 | balanced classes vs imbalanced; 95% accuracy can hide zero hits |
| Confusion matrix | Correlation matrix | classifier TP / FP / TN / FN vs feature relationships |
| ROUGE | BLEU / BERTScore | summaries (recall) vs translation (precision) vs meaning |
| Context relevance | Faithfulness | right chunks retrieved vs answer stays true to them |
| Cost per conversation | AHT / CTR / ARPU / CLV | money vs time and effort vs clicks vs revenue per user vs lifetime revenue |
| SHAP | PDP | one prediction vs how a feature moves predictions overall |
| k-NN | k-means | supervised classification vs unsupervised clustering |
| Bias (unfair) | High bias (underfitting) | stem about people or groups vs model performance |
| Historical | Sampling / Label / Automation bias | past decisions vs unrepresentative data vs annotators vs over-trusting output |
| Nondeterminism | Hallucination | different each run vs wrong content |
