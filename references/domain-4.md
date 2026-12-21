# Domain 4 · Guidelines for Responsible AI (14%)

Tests: the AWS dimensions of responsible AI, Bedrock Guardrails policies, bias types and datasets, tools to detect and monitor bias, legal and sustainability considerations, and interpretable vs explainable vs transparent models. Aligned to exam guide v1.2.

## Task 4.1 · Explain the development of AI systems that are responsible

🔥 Hot topics: 17.1 responsible AI dimensions · 17.3 dataset characteristics · 17.4 bias detection tools · 17.5 mitigation timing and human oversight · 18.1 Guardrails overview · 18.2 content filters and prompt attack

| AWS dimension | Meaning |
|---|---|
| Fairness | no group unfairly disadvantaged (also covers inclusivity, impartial treatment) |
| Explainability | outputs can be understood and evaluated |
| Privacy and security | data protected and used appropriately |
| Safety | prevent harmful output and misuse |
| Controllability | monitor and steer system behaviour |
| Veracity and robustness | correct, even with unusual or adversarial inputs |
| Governance | processes that define and enforce responsible practice |
| Transparency | stakeholders can make informed choices |

> Remember: The guide also names bias and inclusivity. "Works reliably on unexpected inputs" = robustness.

| Bedrock Guardrails policy | What it does |
|---|---|
| Content filters | block hate, insults, sexual, violence, misconduct (predefined); adjustable strength |
| Prompt attack filter | detect injection and jailbreak attempts (input only) |
| Denied topics | block subjects you define (investment advice, politics) |
| Word filters | profanity and custom word lists |
| Sensitive information filters | block or mask PII; custom regex |
| Contextual grounding check | score grounding and relevance to catch hallucinations |
| Automated Reasoning checks | verify answers against formal policy rules |

Guardrails sit outside the model, work on inputs and outputs, are not 100% guaranteed, and are not an evaluation tool (that is Model Evaluation).

> Remember: Applies to inputs and outputs, with any model, even outside Bedrock via the ApplyGuardrail API.

| Types of bias | Meaning |
|---|---|
| Sampling | data doesn't represent the population |
| Historical | past unfair decisions baked in |
| Measurement | inconsistent collection across groups |
| Label | annotators' assumptions skew the labels |
| Automation | people over-trust model output |

A responsible dataset is inclusive and diverse, balanced across classes and groups, curated from trusted documented sources, accurately labelled and current, and privacy-respecting.

> Remember: Model trained on past hiring favours one gender = historical bias. Fails for one group = unrepresentative data.

**Bias, variance and fairness**: high bias = underfitting, systematically wrong, can consistently fail under-represented groups; high variance = overfitting, learns noise and spurious correlations, unpredictable for new or minority groups. Mitigate with balanced representative data, regularisation, accuracy per subgroup, monitoring for drift.

> Remember: Overall accuracy can hide unequal error rates between groups. Always check per subgroup.

| Tool or practice | Use it for |
|---|---|
| SageMaker Clarify | pre-training and post-training bias metrics; SHAP feature importance |
| SageMaker Model Monitor | bias drift and data quality in production |
| Amazon Augmented AI (A2I) | send low-confidence or sampled predictions to human reviewers |
| SageMaker Ground Truth | human labelling and preference data for training |
| Human audits, subgroup analysis | test outcomes per demographic group; check label quality (trustworthiness) |
| Bedrock Model Evaluation | assess FMs for accuracy, robustness, toxicity |

Truthfulness (v1.2 objective): check facts against ground truth or cited sources, RAG with citations, contextual grounding check, human and judge-model evaluation (17.4). Clarify (since 2026-07) and A2I are closed to new customers; the exam still answers by function.

Mitigation timing (17.5): fix data problems in the data (augmentation, diverse data); post-processing = human-in-the-loop review; adversarial training is in-processing.

> Remember: Before deployment = Clarify. After deployment = Model Monitor. Live human review = A2I. Training labels = Ground Truth.

| Legal risks of GenAI | Responsible model selection |
|---|---|
| intellectual property infringement claims | smallest model that does the job |
| biased outputs and discrimination | reuse pre-trained models |
| hallucinations: defamation, bad advice | efficient chips: Trainium, Inferentia, Graviton |
| loss of customer trust | review licences and model documentation |
| end-user harm and privacy breaches | test for bias, toxicity and accuracy |

> Remember: Sustainability answer = a smaller or pre-trained model on efficient hardware.

## Task 4.2 · Recognize the importance of transparent and explainable models

🔥 Hot topics: 19.2 white-box vs black-box · 19.3 tools for explainability and transparency

| Term | Meaning |
|---|---|
| Interpretable | you can follow the model's internal logic directly: linear regression, logistic regression, decision trees |
| Explainable | you can explain a specific output after the fact: SHAP (single prediction), partial dependence plots (how one feature moves predictions, good for stakeholder reports) |
| Transparent | openness about data, design, intended use and limitations |
| Black box | deep neural networks and FMs: high performance, low interpretability |

> Remember: Interpretable = see inside. Explainable = explain the outcome. Transparent = disclose how it was built.

| Transparency tool | Who makes it | What it gives you |
|---|---|---|
| SageMaker Model Cards | you, for your models | intended use, risk rating, training details, evaluation results |
| AWS AI Service Cards | AWS, for its AI services | intended uses, limitations, responsible design choices |
| SageMaker Clarify | you run it | feature attributions explaining individual predictions |
| Bedrock Model Evaluations | you run it | comparable FM evaluation results |
| Open source models, data, licences | model publishers | inspectable weights and code; data sources; usage rights |

> Remember: Your model = Model Card. AWS's service = AI Service Card. "Why this prediction?" = Clarify.

**Trade-offs**: interpretability vs performance (simple models explain well but may be less accurate) · safety vs transparency (disclosing weights, data or guardrail rules can enable misuse) · safety vs helpfulness (strict filters block legitimate requests). **Human-centred explainable AI**: disclose that users are dealing with AI, show reasoning, confidence and sources, collect feedback (thumbs up or down, corrections), keep human oversight and the right to contest, AI amplifies rather than replaces judgement.

> Remember: The exam wants you to name the trade-off, not pretend it doesn't exist.

## Stem signal → Answer

| Stem says | Answer | Topic |
|---|---|---|
| 🔥 detect bias before training / in the data | SageMaker Clarify | 17.4 |
| 🔥 bias creeping in after deployment | SageMaker Model Monitor | 17.4 |
| 🔥 some predictions reviewed by human analysts before acting; low-confidence predictions to humans | Amazon A2I (Ground Truth labels training data) | 17.4 |
| 🔥 92% accurate overall, suspected worse for one age group | Subgroup analysis | 17.4 |
| 🔥 works reliably on unusual or adversarial inputs | Veracity and robustness | 17.1 |
| 🔥 impartial to all demographic groups | Fairness (add Explainability for hiring) | 17.1 |
| 🔥 AI for hiring, responsible AI | Test that it does not discriminate against protected groups | 17.5 |
| 🔥 post-processing: reduce bias and toxicity | Human-in-the-loop (adversarial training is in-processing) | 17.5 |
| 🔥 input data is biased | Data augmentation for imbalanced classes | 17.3 |
| 🔥 fine-tuned model biased, MOST cost-effective | Add diverse data and fine-tune again (not pre-train anew) | 17.5 |
| 🔥 very little credit history flagged high risk regardless of income | Training data covered only customers with long credit history | 17.3 |
| past decisions baked into data | Historical bias | 17.2 |
| annotators' assumptions skew the labels | Label bias | 17.2 |
| people over-trust the model and stop checking | Automation bias | 17.2 |
| potential legal risk of using FMs | Incorrect analysis (hallucination); protections are not risks | 17.6 |
| most sustainable choice | Smaller pre-trained model | 17.7 |
| train an LLM, LEAST environmental effect | EC2 Trn series (Trainium) | 17.7 |
| 🔥 block a subject such as medical advice; investment or legal advice | Guardrails denied topics | 18.1 |
| 🔥 hate, insults, violence, misconduct | Guardrails content filters (predefined categories) | 18.1 |
| mask PII in responses | Guardrails sensitive information filter (S3 at rest = Macie) | 18.4 |
| catch hallucinations in RAG answers; not grounded in the source | Contextual grounding check | 18.5 |
| verify answers against formal logical rules | Automated Reasoning checks | 18.6 |
| use Guardrails with a model outside Bedrock | ApplyGuardrail API | 18.7 |
| 🔥 must not return unwanted images | Moderation (image content filters) | 18.2 |
| 🔥 view and adjust the weights; interpretable | Logistic regression | 19.2 |
| 🔥 20 categories, document the inner mechanism | Decision tree | 19.2 |
| 🔥 MOST explainability | Linear regression | 19.2 |
| 🔥 neural network more accurate but harder to explain | Interpretability vs performance trade-off | 19.2 |
| 🔥 explain a single prediction; show how input features influence predictions | SHAP via SageMaker Clarify | 19.3 |
| 🔥 report to stakeholders explaining the model | Partial dependence plots (PDP) | 19.3 |
| 🔥 document purpose, owners, limitations of your model | SageMaker Model Cards | 19.3 |
| 🔥 AWS documents its AI service limits | AWS AI Service Cards | 19.3 |
| 🔥 transparency when selecting an FM (choose two) | Model evaluation + AI Service Cards | 19.3 |
| disclosing weights or guardrail rules enables misuse | Safety vs transparency | 19.5 |
| make decisions more transparent to customers | Show which factors influenced the decision | 19.6 |
| user can challenge an AI decision and get human review | Right to contest | 19.6 |
| improve customers' confidence in the answers | Include links to the referenced manuals | 21.6 |

## Traps

- Safety = prevent harmful output; Controllability = monitor and steer; Veracity and robustness = correct, even on odd inputs. Explainability = why this output; Transparency = what the system is and how it was built.
- Content filters = AWS predefined harmful categories (plus prompt attack); Denied topics = subjects you define (politics, investment advice). Word filters match exact terms.
- Prompt attack filtering covers input only; contextual grounding check covers output and needs a source.
- Guardrails block at run time; they do not measure bias (Clarify) or evaluate models (Model Evaluation).
- Clarify = before deployment (and SHAP); Model Monitor = after deployment (drift, bias drift); A2I = humans review live predictions; Ground Truth = labels for training.
- Model Cards are yours; AI Service Cards are AWS's and you cannot create one for your own model. Model Cards only document, they don't explain predictions.
- "Interoperability" is a distractor for "interpretability". Neural networks and FMs are black boxes.
- Overall accuracy hides group differences; use subgroup analysis, label quality checks and human audits.
- Biased input data is fixed in the data (augmentation, diverse data); model monitoring only observes, and pre-training anew is the costly distractor.
- A group missing from the training data gets errors on that group (short credit history). With no hint about annotators, measurement or past decisions, "data doesn't represent the population" = sampling bias.
- "Confidence" in a customer-trust stem means trust: show sources. A model's self-reported confidence figure misleads.
- "Bias" can mean unfairness to people or high bias = underfitting; check what the stem describes.
- Sustainability stems: smaller model, reuse pre-trained, efficient chips (Trainium for training, Inferentia for inference), not bigger GPUs.
