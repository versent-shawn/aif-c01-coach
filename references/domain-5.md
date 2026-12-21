# Domain 5 · Security, Compliance, and Governance for AI Solutions (14%)

Tests: the shared responsibility model, IAM / KMS / PrivateLink style controls, finding and protecting PII, securing agents, GenAI threats and controls, hallucination detection and grounding, data lineage, which governance service answers which question, the Generative AI Security Scoping Matrix, and AI governance process. Aligned to exam guide v1.2.

## Task 5.1 · Explain methods to secure AI systems

🔥 Hot topics: 20.2 IAM and least privilege · 20.4 network isolation and PrivateLink · 20.5 sensitive data discovery and PII · 21.2 logging, audit and monitoring

| Shared responsibility | |
|---|---|
| AWS: security OF the cloud | data centres, hardware, network; managed service software (patching Bedrock); the FM hosting environment in Bedrock; model providers get no access to your prompts or outputs |
| You: security IN the cloud | your data and its classification; IAM permissions; encryption choices and keys; network configuration; prompts, guardrail settings, application code; how outputs are used |

> Remember: The more managed the service (Bedrock vs EC2), the more AWS owns. IAM, encryption and guardrails are always yours.

| Control | What it does | Trigger phrase |
|---|---|---|
| IAM roles and policies | least privilege; services assume roles with temporary credentials; a service role is what Bedrock or SageMaker uses to reach S3 and KMS | "restrict which models a team can invoke" |
| AWS KMS | encryption at rest; customer managed keys you control and audit | "control who can use the key" |
| TLS | encryption in transit | "protect data in transit" |
| AWS Secrets Manager | store and rotate credentials and API keys | "no hard-coded keys" |
| AWS PrivateLink | VPC interface endpoints to Bedrock and SageMaker (the network path) | "no internet access from the VPC" |
| Amazon VPC isolation | run training and endpoints inside your network; SageMaker network isolation = no outbound network | "block outbound calls" |

SageMaker JumpStart can restrict which public FMs employees can discover. For external customers, expose models behind an authenticated API endpoint, never shared credentials.

> Remember: Least privilege everywhere: specific actions on specific resources, no root user, MFA on.

| PII tool | Use | When |
|---|---|---|
| Amazon Macie | discovers and classifies sensitive data in S3 using ML; run before training or RAG ingestion | data at rest |
| Amazon Comprehend | detects and redacts PII in text you send it | data in a pipeline |
| Bedrock Guardrails | blocks or masks PII in prompts and responses | run time, live conversations |

Privacy techniques: masking (only the PII fields), redaction before fine-tuning, anonymisation (irreversible), pseudonymisation (reversible with a key, still personal data), differential privacy, federated learning (data stays local).

> Remember: "Find PII across S3 buckets" = Macie. "Mask PII in chatbot replies" = Guardrails.

**Securing agents**: AgentCore Identity = who can invoke an agent (Cognito, Okta, Entra ID) plus secure tokens and keys to act on a user's behalf · Policy in AgentCore = limits which tools and actions an agent may use, enforced outside its code at the Gateway · Bedrock Guardrails filter what goes in and out · least-privilege tools, with human approval (user confirmation) for risky actions.

> Remember: Identity = who the agent is and whose access it uses. Policy = what it may do. Agents are non-deterministic; controls must not be.

| Threat | Control |
|---|---|
| Prompt injection | Guardrails prompt attack filter, input validation |
| Data leakage | PII filters, output filtering, least privilege, encryption |
| Training data poisoning | curated sources, integrity checks, access control |
| Toxic or unsafe output | Guardrails content filters, output validation |
| Vulnerable compute | Amazon Inspector scanning (it finds vulnerabilities; it does not patch) |
| No audit trail | CloudTrail for API calls; Bedrock model invocation logging for prompts and responses |

Invocation logging is off by default and writes to CloudWatch Logs or S3. Token usage alarms use CloudWatch metrics (InputTokenCount, OutputTokenCount).

> Remember: "Log every prompt and response" = Bedrock model invocation logging (to CloudWatch Logs or S3), not CloudTrail.

**Hallucination detection and grounding**: RAG grounding (trusted sources, require citations) · contextual grounding check (scores grounding and relevance, blocks below a threshold) · Automated Reasoning (verify claims against formal policy rules) · output validation (check format, rules and facts in code) · confidence scoring (route low-confidence answers to a human) · low temperature (more deterministic).

> Remember: "Make sure answers are supported by the retrieved documents" = contextual grounding check.

**Data lineage and secure data engineering**: data lineage (where data came from and how it changed) · cataloguing (Glue Data Catalog; SageMaker Catalog adds publish-and-approve access) · Model Cards (record training data and evaluation) · source citation · data quality (complete, accurate, consistent, timely) · privacy tech (anonymise, pseudonymise, mask, differential privacy) · access control (least privilege; fine-grained with Lake Formation) · data integrity (validation, checksums, versioning, S3 Object Lock).

> Remember: "Prove which data trained this model" = data lineage plus SageMaker Model Cards.

## Task 5.2 · Recognize governance and compliance regulations for AI systems

🔥 Hot topics: 21.2 logging, audit and monitoring · 21.3 Config, Inspector, Trusted Advisor · 21.4 Audit Manager and Artifact · 21.5 data governance strategies · 21.7 governance process and Scoping Matrix

| Service | Answers the question |
|---|---|
| AWS Config | Are my resources configured compliantly (against my rules), and how has that changed? |
| Amazon Inspector | What vulnerabilities exist in my EC2 instances, containers and Lambda functions? |
| AWS Artifact | Where is AWS's SOC, ISO or PCI report or agreement (also third-party ISV reports; Agreements = sign a BAA)? |
| AWS CloudTrail | Who called which API, and when? (no prompt or response content) |
| AWS Trusted Advisor | Am I following best practice on cost, security, performance, resilience and quotas (e.g. idle endpoints)? |
| Amazon CloudWatch | What are my metrics, logs and alarms? |
| AWS Audit Manager | Can I collect evidence from my accounts, mapped to a framework, for auditors? |

CloudTrail Lake (immutable, SQL-queryable) is closed to new customers (2026-05); older questions still expect it for "tamper-proof, SQL-queryable audit events".

> Remember: Artifact = audit artefacts (reports). CloudTrail = the trail of who did what. Config = configuration compliance.

| Data governance strategy | Governs | Example means |
|---|---|---|
| Lifecycle | the whole path: generated, used, shared, archived, deleted | S3 Lifecycle, Glacier archiving |
| Retention | how long data is kept | S3 Lifecycle expiration, Object Lock, log retention |
| Residency | where data is stored and processed | choose the Region; restrict other Regions; check cross-Region inference |
| Logging | who accessed or changed data | CloudTrail, S3 access logs, invocation logging |
| Monitoring / observability | data quality, drift, freshness, pipeline health | Glue Data Quality, Model Monitor, CloudWatch |

**Generative AI Security Scoping Matrix**: Scope 1 Consumer app (public GenAI service used as-is) · Scope 2 Enterprise app (SaaS with GenAI features) · Scope 3 Pre-trained models (your app on an FM via API, e.g. Bedrock) · Scope 4 Fine-tuned models (an FM customised with your data) · Scope 5 Self-trained models (trained from scratch). Your ownership of security rises from 1 to 5.

**Governance process**: define goals, risks and policies → form a cross-functional AI governance group → set up monitoring, then review on a cadence (risk-based plus event-triggered). Also: transparency standards, data lifecycle, retention, residency, and team training for everyone who uses AI tools. Regulations and standards (21.8): ISO/IEC 42001 certifies an organisation's AI management system; EU AI Act is risk-tiered (credit scoring is high risk); GDPR limits transfers and automated decisions; HIPAA needs eligible services and a BAA; SOC, ISO 27001 and PCI DSS reports come from Artifact.

> Remember: Your ownership rises from Scope 1 to 5. Governance also means policies, review cadence, data lifecycle, retention, residency and team training.

## Stem signal → Answer

| Stem says | Answer | Topic |
|---|---|---|
| 🔥 find PII in S3; scan before sharing with a partner, least development | Amazon Macie | 20.5 |
| 🔥 prevent the model's responses from including patient PII | Bedrock Guardrails sensitive information filter (Macie scans S3, not responses) | 20.5, 18.4 |
| 🔥 share a dataset, some fields contain PII | Mask only the fields that contain PII | 20.5 |
| fine-tune on customer data, must not reveal it | Remove PII before fine-tuning | 20.6 |
| train together, data stays private | Federated learning | 20.6 |
| names replaced with codes, can be traced back with a key | Pseudonymisation (irreversible = anonymisation) | 20.6 |
| 🔥 restrict which models a team or employee can invoke | IAM policy on the model | 20.2 |
| 🔥 control which publicly available FMs employees can discover | SageMaker JumpStart restrict discoverable FMs | 20.2 |
| 🔥 FM fails to access encrypted data in S3 | Give the Bedrock service role permission (S3 read, kms:Decrypt for SSE-KMS) | 20.2 |
| expose the model to external customers | Authenticated API endpoint, not shared credentials | 20.7 |
| control and audit encryption keys | Customer managed KMS key | 20.3 |
| no hard-coded keys | AWS Secrets Manager | 20.3 |
| 🔥 private access to Bedrock from a VPC; API calls must not travel across the public internet | AWS PrivateLink | 20.4 |
| 🔥 SageMaker training and inference isolated, no internet access | Network isolation | 20.4 |
| limit which tools an agent can call, enforced outside its code | Policy in AgentCore | 20.7 |
| agent updates tickets with each user's own permissions, no credentials in code | AgentCore Identity | 20.7 |
| 🔥 store the prompts and responses; log prompts and responses | Bedrock model invocation logging | 21.2 |
| 🔥 who deleted the endpoint; which API calls, by whom, when | AWS CloudTrail | 21.2 |
| 🔥 alert when token usage exceeds a threshold | CloudWatch alarm on InputTokenCount / OutputTokenCount | 21.2 |
| 🔥 continuously monitor endpoints comply with company policies; resource configuration compliance | AWS Config | 21.3 |
| 🔥 scan for software vulnerabilities | Amazon Inspector | 21.3 |
| 🔥 report on endpoints not used for 15 days | AWS Trusted Advisor (has a ready-made check for idle endpoints; CloudWatch would need hand-built alarms) | 21.3 |
| 🔥 download a SOC 2 report; be notified when an ISV's compliance report is available; review and accept a BAA | AWS Artifact | 21.4 |
| 🔥 collect evidence mapped to frameworks for auditors | AWS Audit Manager (Audit Manager + Config for continuous compliance) | 21.4 |
| 🔥 data must stay in Australia / not leave the country | Pick the Region; control cross-Region inference (residency) | 21.5 |
| 🔥 guidelines for data storage and deletion | Data retention | 21.5 |
| 🔥 monitor data from generation to scheduled deletion | Data lifecycle management | 21.5 |
| 🔥 archive old training data cheaply | S3 Glacier via S3 Lifecycle | 21.5 |
| use only approved data for training | SageMaker Catalog | 21.6 |
| document purpose, owners, limitations for audit | SageMaker Model Cards | 21.6 |
| prove which data trained this model | Data lineage plus SageMaker Model Cards | 21.6 |
| 🔥 app built on a Bedrock base model | Scoping Matrix Scope 3 | 21.7 |
| 🔥 MOST ownership of security responsibilities | Scope 5: build and train from scratch | 21.7 |
| 🔥 governance foundation before using GenAI | Cross-functional team and clear policies | 21.7 |
| company gets ISO accreditation to manage AI risks | The company's development framework (management system) is certified | 21.8 |
| AI credit scoring, expand to a new geographic area | Local algorithm accountability laws | 21.8 |
| review the generative AI workload against best practices by answering questions | AWS Well-Architected Tool (Trusted Advisor scans the account automatically) | 21.3 |

## Traps

- CloudTrail records API calls, not prompt or response content. Content = invocation logging; counts and latency = CloudWatch; who did what = CloudTrail.
- Config evaluates your resource configuration against your rules continuously; Trusted Advisor compares to AWS best practice; Audit Manager collects evidence and reports but does not judge or enforce. Inspector is vulnerabilities, not configuration compliance.
- Artifact holds AWS's (and ISVs') reports and agreements, the same for every customer; Audit Manager builds reports from your own accounts. A "generate a report" stem with only Artifact in options still picks Artifact.
- PrivateLink fixes the network path; encryption protects content on whichever path; IAM controls who. Network isolation removes outbound access for SageMaker jobs, IAM cannot.
- Macie scans S3 data at rest and finds PII; it does not mask and it does not inspect model responses. Guardrails acts live. Encryption is not masking.
- PII learned during training can be repeated later; encryption and after-the-fact masking do not undo it. Clean the data before training; Guardrails is a second line.
- Masking every field ruins the dataset; mask only the PII fields. Bedrock does not share prompts with model providers or train base models on them.
- Service cannot read S3: fix the service role (S3 read, plus kms:Decrypt for SSE-KMS). Do not make the bucket public or edit the prompt.
- Residency = where; retention = how long; lifecycle = the whole path; observability = health. Residency is not encryption or access control.
- Scoping Matrix: higher scope number means more of the security responsibility is yours; training from scratch is the most.
- ISO certification applies to the organisation's management framework, not to individuals. Model Cards document your models; AI Service Cards are AWS's; Registry versions; Catalog gates approved data.
- Options with "always, guarantee, unlimited, no audit trail", or that leave everything to the cloud provider, are wrong; governance means cross-functional, proactive and continuous.
- "Retention" can mean data retention or user retention; "residency" is location; "integrity" is data not being corrupted (not honesty).
- Provisioning Bedrock "within the company network" is a distractor: Bedrock is a managed service you reach via a VPC endpoint.
- Amazon Inspector scans workloads for vulnerabilities and reports them; it does not patch anything.
