# AIF-C01 exam guide and study roadmap

Checked 2026-12-21 against the [official exam guide](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html) (currently **v1.2**, published 2026-10-29; v1.1 was 2026-04-30) and the [certification page](https://aws.amazon.com/certification/certified-ai-practitioner/). AWS says guide updates reach the live exam about a month after publication. If a long time has passed since the check date, tell learners to confirm on the AWS site.

## Exam format

| Item | Detail |
|---|---|
| Questions | 65 = 50 scored + 15 unscored (not identified) |
| Time | 90 minutes |
| Question types | Multiple choice (1 correct, 3 distractors) and multiple response (2 or more correct out of 5 or more options). The guide lists no ordering or matching questions |
| Scoring | Scaled 100-1000, **700 to pass**; compensatory, so you don't need to pass each domain |
| Guessing | No penalty for wrong answers, blanks count as wrong, so answer everything |
| Cost and delivery | USD 100; Pearson VUE test centre or online proctored |
| Validity | 3 years |
| Target candidate | Up to 6 months of exposure to AI/ML on AWS; uses AI/ML solutions but doesn't necessarily build them. Recommended background: EC2, S3, Lambda, Bedrock, SageMaker AI, the shared responsibility model, IAM, AWS pricing models |

**Out of scope**: coding models or algorithms, data and feature engineering, hyperparameter tuning and model optimisation, building ML pipelines, mathematical or statistical analysis, implementing security or compliance protocols, building governance frameworks. Questions ask which concept or service fits, not how to implement it.

## Domains, task statements and topics

| Domain | Weight | Task statements | Blueprint areas | Notes |
|---|---|---|---|---|
| 1 Fundamentals of AI and ML | 20% | 1.1 Explain basic AI concepts and terminologies · 1.2 Identify practical use cases for AI · 1.3 Describe the AI/ML development lifecycle | 01-06 | domain-1.md |
| 2 Fundamentals of GenAI | 24% | 2.1 Explain the basic concepts of generative AI · 2.2 Understand the capabilities and limitations of GenAI for solving business problems · 2.3 Describe AWS infrastructure and technologies for building GenAI applications | 07-09 | domain-2.md |
| 3 Applications of Foundation Models | 28% | 3.1 Describe design considerations for applications that use FMs · 3.2 Choose effective prompt engineering techniques · 3.3 Describe the training and fine-tuning process for FMs · 3.4 Describe methods to evaluate FM performance | 10-16 | domain-3.md |
| 4 Guidelines for Responsible AI | 14% | 4.1 Explain the development of AI systems that are responsible · 4.2 Recognize the importance of transparent and explainable models | 17-19 | domain-4.md |
| 5 Security, Compliance, and Governance for AI Solutions | 14% | 5.1 Explain methods to secure AI systems · 5.2 Recognize governance and compliance regulations for AI systems | 20-21 | domain-5.md |

blueprint.md lists all 137 topics in these areas. sample-questions.md holds 15 original questions, mostly on v1.1 objectives.

## What's new since v1.1

Most third-party practice material predates v1.1, so learners often haven't seen these. Give them their share of generated questions:

- **Agentic AI**: multi-agent patterns and communication, MCP (connecting agents to external systems), memory, tool use, workflow orchestration (2.1, 3.1)
- **Context engineering** (2.1); **token-based pricing** and its effect on cost and performance (2.1, 2.3); **prompt caching** as a selection factor (3.1); **model distillation** (3.1, 3.3)
- **Bedrock Prompt Management**: prompt versioning and management (3.2)
- **Bedrock AgentCore**, AgentCore Identity, Policy in AgentCore (2.3, 5.1); **Strands Agents**, **Kiro**, **Amazon Quick**, **AWS Transform** (1.3, 2.3)
- **Hallucination detection and grounding**: RAG grounding, output validation, confidence scoring (5.1); audit trails and logging for AI interactions (5.1)
- **Business metrics**: task completion rate, user satisfaction, cost per interaction (3.4); cost per user, ROI (1.3); conversion rate, ARPU, customer lifetime value (2.2)
- **Traditional ML vs FMs**: choose by regulatory concerns, explainability requirements, operational constraints (1.2)
- **Vector stores**: OpenSearch Service, Aurora, Neptune, RDS for PostgreSQL (3.1)

Name changes: QuickSight is now **Amazon Quick** (the BI part is Quick Sight). The current in-scope service list does **not** include Amazon Q (AWS calls the list non-exhaustive). Older practice questions about Amazon Q test the same need, which now maps to Amazon Quick or Kiro. AWS published no change notes for v1.2; the points above were checked against the v1.2 domain pages.

## 🔥 High-frequency topics

The exam scores 50 questions, and most test one recognisable pattern each: spot the pattern and the answer follows. So the goal is one solid question per high-frequency topic, not hundreds of questions.

- 52 of the 137 topics in blueprint.md are marked 🔥. They were chosen from the topics that came up most in a large third-party practice bank, the services and concepts the guide names explicitly, and the experience of someone who passed.
- **Confusion matrix and precision / recall / F1 (06.2, 06.3) are close to certain**: a scenario asks which metric to optimise (missing a positive is costly → recall; false alarms waste reviewers' time → precision).
- Diagnostics and mocks take one question per topic, 🔥 first, so a 50-question mock covers roughly every hot topic once.

## How far to trust generated questions

- Every practice question here is written by AI on the spot from these reference files. They are not real exam questions, and they can be wrong.
- Facts come from the references; anything about a service's features, limits or prices that the references don't settle is checked against current AWS documentation, or the question isn't written.
- If a learner thinks a question or answer is wrong, take it seriously: re-derive it from the exam guide and the service's actual purpose, and say plainly if the question was flawed.

## Study roadmap (default template, adjust per learner)

Ask two things first, and use the defaults if they don't say: any AWS background (Cloud Practitioner, Solutions Architect or similar)? How long until the exam, and how many hours a week?

| Stage | What to do | Exit bar |
|---|---|---|
| 0 Diagnose | 20 questions, one per 🔥 topic, weighted by domain, about 30 minutes | Per-domain accuracy and a weak-topic list |
| 1 AWS basics (no AWS background only) | IAM, S3, EC2, Lambda, shared responsibility, pricing models | Can say what each service is for |
| 2 Learn by domain | Weak domains first, time split by exam weight. For each area: the task in domain-N.md, then a few questions per topic | 80% or better per area |
| 3 Practise (topic by topic) | 3-5 questions per 🔥 topic. All right and confident: move on. Any miss or guess: reread the topic in domain-N.md and do 3 more | Log misses and lucky guesses |
| 4 Mock | 50 questions (one per topic, 🔥 first, weighted by domain), about 70 minutes, in one sitting. Only first answers count, and **lucky guesses count as wrong** | **85% or better: book the exam.** Below 85%: 20-30 questions on the missed topics, then a fresh mock on different topics where possible |
| 5 Last 1-2 days | Only confusables.md, each domain's "Stem signal → Answer" and "Traps", and sample-questions.md. Nothing new | |

- Why 85%: the pass mark is a scaled 700, but practice questions aren't the real exam, and 15 unscored questions can be odd. Leave a margin.
- Time guide (experience, not official): with an AWS certification already, 2-4 weeks at 8-10 hours a week is usually enough; with no AWS background, add about 2 weeks for the basics.
- Once mocks are steadily at 85% or better, sit the exam. Non-🔥 topics need recognition, not depth.

## The five ways marks leak

From 45 misses logged in one real preparation:

| Leak | Share | Fix in the exam |
|---|---|---|
| Look-alike services, unclear who does what | 17/45 | Circle the **verb + object** in the stem (label what, monitor what, review what), then pick the service; check confusables.md |
| Led off by the scenario background | 10/45 | Find **wants / needs / must** first; everything else is background |
| Similar terms mixed up | 8/45 | The "Traps" section of each domain file |
| Misread the stem | 6/45 | Strike out the background and read the core sentence; see the word list below |
| Didn't spot which stage was broken | 4/45 | Ask whether the problem is in the data, the training or the output, and **fix it at that stage** |

## Exam-day tactics

1. For multiple response, check the stem for **(Choose two.)**.
2. Find wants / needs / must first, then **MOST / LEAST** (cost-effective, LEAST operational overhead).
3. Strike out options with always, guarantee, eliminate, completely, exclusively or solely: in a 535-question practice bank, none of the 12 such options was correct. ("Only" doesn't count; correct answers use it too.)
4. If the question wants low cost or low effort and an option trains or retrains a new model, strike it out: none of the 8 such options in that bank was correct.
5. If you're stuck, eliminate, pick one, flag it and move on.
6. 15 questions are unscored, so don't panic at an odd one.
7. Pause for a few seconds around question 40; attention tends to fade late in the exam.

## Words that decide the answer

| Word | Meaning here | Points to |
|---|---|---|
| plausible / credible / convincing **but incorrect** | Sounds right, isn't | Hallucination |
| rationale | The reason behind an output | Explainability |
| suspicious / outlier | Out of the ordinary | Anomaly detection |
| redact / mask | Remove or hide | PII handling |
| supplement ... with private data; authoritative sources | Add the company's own data | RAG / Knowledge Bases |
| traverse | Pass through (a network) | PrivateLink |
| archived / not time sensitive | No rush | Batch |
| persistent endpoint | Always-on endpoint | Not wanted → Batch transform |
| upfront cost | Initial investment | Minimise it → prompt engineering |
| **retention** | How long data is kept, or whether users come back | Check whether it's about data or users |
| residency | Which country or Region data lives in | Data must not leave the country |
| **confidence** | The customer's trust, or the model's certainty | Trust → cite sources; low certainty → route to a human |
| **ground truth** | Lower case: the correct answer; SageMaker Ground Truth: the labelling service | Check which one |
| **bias** | Unfair to people, or high bias = underfitting | Check whether it's about people or model performance |
| interoperability | Systems working together; easily confused with interpretability | Common distractor |
| lower **barrier to entry** | Easy to start without ML expertise | A benefit of AWS GenAI services |
| cross-functional team | People from several departments | AI governance: form the team, then set policies |
