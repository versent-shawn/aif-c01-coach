# AIF-C01 exam topic blueprint

Every exam topic, grouped by domain and knowledge area. 🔥 marks a high-frequency topic. Diagnostics and mocks pick topics from here, 🔥 first, one question per topic. The IDs (e.g. `06.3`) are what domain-N.md refers to.

## Domain 1 · Fundamentals of AI and ML (20%)

### 01 · AI/ML fundamentals and learning types (task 1.1)

| ID | Topic | Hot |
|---|---|---|
| 01.1 | The AI terminology map: AI ⊃ ML ⊃ DL ⊃ GenAI, and agentic AI |  |
| 01.2 | Other basic terms: algorithm, model, neural network, bias, fairness, fit |  |
| 01.3 | Learning paradigms: supervised / unsupervised / reinforcement (plus semi-supervised and self-supervised) | 🔥 |
| 01.4 | Data types: labeled / unlabeled, structured / unstructured, tabular, time series, image, text |  |
| 01.5 | Application areas: computer vision, NLP and others |  |
| 01.6 | Training vs inference |  |

### 02 · ML technique selection and AI use cases (task 1.2)

| ID | Topic | Hot |
|---|---|---|
| 02.1 | Ask first: should you use AI/ML at all (suitable and unsuitable scenarios) |  |
| 02.2 | Problem type → technique: regression / classification / clustering / anomaly detection / forecasting | 🔥 |
| 02.3 | Quick reference of common algorithms |  |
| 02.4 | Real applications → technique (CV, NLP, speech, recommendation, fraud, forecasting, IDP, knowledge base, agentic AI) |  |
| 02.5 | Traditional ML vs foundation models (FM) vs managed AI services 🆕 v1.1 |  |

### 03 · AWS managed AI services: choosing the right one (task 1.2)

| ID | Topic | Hot |
|---|---|---|
| 03.1 | Overview: look at the input form first, then pick the service |  |
| 03.2 | Speech and language: Transcribe / Polly / Translate / Lex | 🔥 |
| 03.3 | Text analysis and enterprise search: Comprehend / Kendra |  |
| 03.4 | Vision and documents: Rekognition / Textract |  |
| 03.5 | Recommendations, forecasting and fraud: Personalize / Forecast / Fraud Detector |  |
| 03.6 | Human review: Amazon Augmented AI (A2I) |  |
| 03.7 | Healthcare: Comprehend Medical / Transcribe Medical / HealthScribe |  |
| 03.8 | Purpose-built AI services vs Bedrock vs SageMaker AI |  |
| 03.9 | 🆕 v1.1 and retired services |  |

### 04 · ML lifecycle, training and the SageMaker toolchain (task 1.3)

| ID | Topic | Hot |
|---|---|---|
| 04.1 | ML lifecycle overview: stages, order, output of each stage | 🔥 |
| 04.2 | Data preparation: labelling, features, feature store |  |
| 04.3 | Training concepts: epochs, generalisation, overfitting and underfitting | 🔥 |
| 04.4 | The SageMaker AI toolchain: pick the tool by need | 🔥 |
| 04.5 | After deployment: monitoring, drift and retraining | 🔥 |
| 04.6 | MLOps basics |  |
| 04.7 | Model source: pre-trained vs self-trained |  |

### 05 · Inference modes and model deployment (task 1.1, 1.3)

| ID | Topic | Hot |
|---|---|---|
| 05.1 | The four inference modes and edge: overview |  |
| 05.2 | Choosing a mode: extract four signals from the stem | 🔥 |
| 05.3 | Managed API vs self-hosted API: how to use a model in production |  |
| 05.4 | Edge inference: running on the device |  |
| 05.5 | Cost trade-offs: when to use which |  |

### 06 · Traditional ML evaluation metrics (task 1.3)

| ID | Topic | Hot |
|---|---|---|
| 06.1 | Pick the right metric family first: classification vs regression vs operational metrics |  |
| 06.2 | Confusion matrix: the source of every classification metric | 🔥 |
| 06.3 | Classification metrics: accuracy / precision / recall / F1 / specificity | 🔥 |
| 06.4 | AUC-ROC and regression metrics |  |
| 06.5 | Class imbalance: why accuracy can mislead |  |
| 06.6 | Business metrics and runtime-efficiency metrics 🆕 v1.1 |  |

## Domain 2 · Fundamentals of GenAI (24%)

### 07 · GenAI core concepts and model types (task 2.1)

| ID | Topic | Hot |
|---|---|---|
| 07.1 | Token, Tokenization and Context Window |  |
| 07.2 | Embedding, Vector and Chunking | 🔥 |
| 07.3 | Transformer, LLM and FM |  |
| 07.4 | Generative model types: LLM / Diffusion / GAN / VAE | 🔥 |
| 07.5 | Multimodal models |  |
| 07.6 | GenAI use cases: what counts as GenAI | 🔥 |
| 07.7 | FM lifecycle |  |
| 07.8 | Prompt engineering and 🆕 v1.1 Context engineering |  |

### 08 · GenAI capabilities, limitations and business value (task 2.2)

| ID | Topic | Hot |
|---|---|---|
| 08.1 | Advantages of GenAI (Task 2.2: advantages) |  |
| 08.2 | Disadvantages of GenAI (Task 2.2: disadvantages) | 🔥 |
| 08.3 | Confusable terms compared |  |
| 08.4 | Business value and metrics (Task 2.2: business value and metrics) | 🔥 |
| 08.5 | Putting it into practice: set the goal first, then choose the approach |  |

### 09 · AWS GenAI Services Landscape and Cost (task 2.3, 2.1)

| ID | Topic | Hot |
|---|---|---|
| 09.1 | What Amazon Bedrock is and its common features | 🔥 |
| 09.2 | Choosing between Bedrock, SageMaker JumpStart, SageMaker AI and PartyRock | 🔥 |
| 09.3 | The Amazon Q family, Amazon Quick and Kiro | 🔥 |
| 09.4 | The Amazon Nova and Titan model families | 🔥 |
| 09.5 | Pricing models and token billing 🆕 v1.1 | 🔥 |
| 09.6 | Cost trade-offs, AWS infrastructure advantages and custom silicon |  |

## Domain 3 · Applications of Foundation Models (28%)

### 10 · FM Selection and Inference Parameters (task 3.1, 2.2)

| ID | Topic | Hot |
|---|---|---|
| 10.1 | FM selection criteria (Task 3.1 / 2.2) | 🔥 |
| 10.2 | Inference parameters for text models | 🔥 |
| 10.3 | Image model parameters (Stable Diffusion and others) |  |
| 10.4 | Parameters or other means: consistency, creativity, hallucination |  |
| 10.5 | Cost and latency optimisation: model size and prompt caching 🆕 v1.1 |  |

### 11 · RAG and Vector Databases (task 3.1, 5.1)

| ID | Topic | Hot |
|---|---|---|
| 11.1 | What RAG is and what problem it solves |  |
| 11.2 | When to choose RAG: versus prompt engineering, fine-tuning, continued pre-training | 🔥 |
| 11.3 | RAG pipeline: ingestion (offline) and query (online) |  |
| 11.4 | Amazon Bedrock Knowledge Bases (managed RAG) |  |
| 11.5 | Vector databases: AWS services that store embeddings | 🔥 |
| 11.6 | Grounding and hallucination mitigation |  |

### 12 · AI agents, MCP and AgentCore (task 2.1, 3.1, 5.1)

| ID | Topic | Hot |
|---|---|---|
| 12.1 | The AI agent concept and business applications |  |
| 12.2 | Amazon Bedrock Agents | 🔥 |
| 12.3 | Model Context Protocol (MCP) 🆕 v1.1 | 🔥 |
| 12.4 | Amazon Bedrock AgentCore 🆕 v1.1 | 🔥 |
| 12.5 | Strands Agents, Bedrock Flows and workflow orchestration 🆕 v1.1 |  |
| 12.6 | Agent security and governance 🆕 v1.1 |  |

### 13 · Prompt Engineering Techniques (task 3.2)

| ID | Topic | Hot |
|---|---|---|
| 13.1 | Prompt basics and components |  |
| 13.2 | Prompting techniques: zero-shot / few-shot / CoT / ReAct / chaining | 🔥 |
| 13.3 | Negative prompts and image models |  |
| 13.4 | Multi-turn conversation and context engineering 🆕 v1.1 |  |
| 13.5 | Cheapest customisation: prompt engineering first | 🔥 |
| 13.6 | Best practices and benefits |  |
| 13.7 | Amazon Bedrock Prompt Management 🆕 v1.1 and Agents advanced prompts | 🔥 |

### 14 · Prompt attacks and defences (task 3.2, 5.1)

| ID | Topic | Hot |
|---|---|---|
| 14.1 | Prompt risk landscape: exposure / poisoning / hijacking / jailbreaking / injection | 🔥 |
| 14.2 | Named prompt injection attack patterns (the AWS documentation taxonomy) |  |
| 14.3 | Mitigations: layered defence |  |
| 14.4 | 🆕 v1.1 Task 5.1: AI system security considerations (the parts relevant to this topic) |  |

### 15 · FM customisation: pre-training, fine-tuning and distillation (task 3.3, 3.1)

| ID | Topic | Hot |
|---|---|---|
| 15.1 | Customisation methods overview: the cost ladder and how to choose |  |
| 15.2 | Pre-training |  |
| 15.3 | Continued pre-training | 🔥 |
| 15.4 | Fine-tuning | 🔥 |
| 15.5 | Transfer learning |  |
| 15.6 | RLHF and reinforcement fine-tuning |  |
| 15.7 | Distillation |  |
| 15.8 | Preparing data for fine-tuning |  |
| 15.9 | Custom models on Amazon Bedrock | 🔥 |

### 16 · FM evaluation methods and metrics (task 3.4)

| ID | Topic | Hot |
|---|---|---|
| 16.1 | Evaluation approaches: Automatic / Human / Judge model / Benchmark / A/B | 🔥 |
| 16.2 | Text generation metrics: ROUGE / BLEU / BERTScore / F1 / Perplexity | 🔥 |
| 16.3 | LLM-as-a-judge and built-in metrics |  |
| 16.4 | Evaluating RAG and agent applications |  |
| 16.5 | Does the FM meet business goals: business alignment metrics |  |
| 16.6 | 🆕 v1.1 additions: transparency tools and agent / workflow evaluation |  |

## Domain 4 · Guidelines for Responsible AI (14%)

### 17 · Responsible AI: Bias, Fairness and Risk (task 4.1)

| ID | Topic | Hot |
|---|---|---|
| 17.1 | Core dimensions of Responsible AI (AWS 8 dimensions) | 🔥 |
| 17.2 | Types and sources of bias, and the impact on groups |  |
| 17.3 | Dataset characteristics and data-level mitigation | 🔥 |
| 17.4 | Bias detection and monitoring tools | 🔥 |
| 17.5 | When to mitigate, human oversight and responsible practice | 🔥 |
| 17.6 | GenAI challenges and legal risk |  |
| 17.7 | Responsible model selection: environment and sustainability |  |

### 18 · Amazon Bedrock Guardrails (task 4.1, 5.1)

| ID | Topic | Hot |
|---|---|---|
| 18.1 | Guardrails overview: purpose, the six policy types, request flow | 🔥 |
| 18.2 | Content filters and Prompt Attack (including images) | 🔥 |
| 18.3 | Denied topics and Word filters |  |
| 18.4 | Sensitive information filters (PII) |  |
| 18.5 | Contextual grounding check (hallucination detection) |  |
| 18.6 | Automated Reasoning checks |  |
| 18.7 | Integration: ApplyGuardrail, enforcement, monitoring and billing |  |
| 18.8 | Choosing: Guardrails or something else |  |

### 19 · Explainability and Transparency (task 4.2)

| ID | Topic | Hot |
|---|---|---|
| 19.1 | Three core concepts: Transparency, Explainability, Interpretability |  |
| 19.2 | White-box vs black-box and the interpretability-performance trade-off | 🔥 |
| 19.3 | Tools: making a model "explainable / transparent" | 🔥 |
| 19.4 | Open-source models, data and licences 🆕 v1.1 |  |
| 19.5 | Benefits and trade-offs of transparency |  |
| 19.6 | Human-centered design for explainable AI 🆕 v1.1 |  |

## Domain 5 · Security, Compliance, and Governance for AI Solutions (14%)

### 20 · AI System Security and Privacy (task 5.1)

| ID | Topic | Hot |
|---|---|---|
| 20.1 | Shared responsibility model and Bedrock data privacy |  |
| 20.2 | IAM: identity, permissions and least privilege | 🔥 |
| 20.3 | Encryption: KMS (at rest) and TLS (in transit) |  |
| 20.4 | Network isolation: VPC endpoint / PrivateLink / network isolation | 🔥 |
| 20.5 | Sensitive data discovery and protection: Macie / masking / PII handling | 🔥 |
| 20.6 | Secure data engineering and privacy-enhancing technologies (PETs) |  |
| 20.7 | Security surfaces specific to AI systems: agents, MCP, API exposure |  |
| 20.8 | Threat detection, vulnerability management and output trustworthiness |  |

### 21 · Governance, Compliance and Audit (task 5.2, 5.1)

| ID | Topic | Hot |
|---|---|---|
| 21.1 | Service quick pick: the 8 governance, audit and compliance services |  |
| 21.2 | Logging, auditing and monitoring: CloudTrail / CloudTrail Lake / invocation logging / CloudWatch | 🔥 |
| 21.3 | Configuration compliance, vulnerability scanning and best-practice checks: Config / Inspector / Trusted Advisor | 🔥 |
| 21.4 | Compliance evidence and reports: Audit Manager / Artifact | 🔥 |
| 21.5 | Data governance policies: lifecycle / retention / residency / logging / monitoring | 🔥 |
| 21.6 | Lineage, catalog and model documentation: lineage / catalog / Model Cards / source citation |  |
| 21.7 | Governance processes and frameworks: policies / review / training / Scoping Matrix | 🔥 |
| 21.8 | Regulations and standards: ISO/IEC 42001 / EU AI Act / GDPR / HIPAA / SOC |  |
