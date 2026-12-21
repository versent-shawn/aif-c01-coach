# Domain 1 · Fundamentals of AI and ML (20%)

Tests: AI/ML terms, learning paradigms, data types, when ML is (not) appropriate, matching AWS AI services and SageMaker AI features to a job, the ML lifecycle, inference types, evaluation metrics. Aligned to exam guide v1.2.

## Task 1.1 · Explain basic AI concepts and terminologies

🔥 Hot topics: 01.3 learning paradigms · 05.2 choosing an inference type

**Family tree** (nested): AI (machines doing tasks that need human-like intelligence) ⊃ ML (learns patterns from data, not hand-written rules) ⊃ deep learning (many-layer neural networks, strong on images, audio, text) ⊃ GenAI (deep learning foundation models that create new content). Agentic AI = FMs that plan and take actions with tools towards a goal.

> Remember: AI contains ML, which contains deep learning, which contains GenAI. Agentic AI is GenAI that acts.

**Core terms**: Algorithm = the learning procedure (linear regression, XGBoost, k-means) · Model = output of training, learned weights · Training = adjusting weights from data, compute-heavy, done periodically · Inference = using the trained model on new data, every request, cost scales with use · Neural network = layers of connected nodes, weights tuned by backpropagation · Bias, fairness, fit = systematic error, equal treatment of groups, how well a model generalises.

> Remember: Algorithm + data, through training, gives a model. Model + new data, through inference, gives a prediction.

| Paradigm | Data and approach | Example |
|---|---|---|
| Supervised | labelled; classification (category) or regression (number) | spam filter |
| Unsupervised | unlabelled; clustering, anomaly detection, dimensionality reduction | customer segments |
| Reinforcement | an agent acts, gets rewards or penalties, learns by trial and error | robotics, games, DeepRacer |
| Self-supervised | model creates its own labels from raw data (predict the next word) | FM pre-training |

Semi-supervised = a little labelled data plus a lot of unlabelled (01.3).

> Remember: Labels = supervised. No labels = unsupervised. Rewards = reinforcement. Next token = self-supervised.

**Data types**: Labelled (needed for supervised) · Unlabelled (cheap, plentiful) · Structured / tabular (CSV, relational DB, fixed schema) · Unstructured (text, image, audio, video; most enterprise data) · Semi-structured (JSON, XML, logs) · Time-series (ordered by time, used for forecasting).

> Remember: Need humans to label data at scale? SageMaker Ground Truth.

| SageMaker AI inference | Use when | Key facts |
|---|---|---|
| Real-time | interactive apps, steady traffic | always-on endpoint, millisecond latency (25 MB payload / 60 s, 05) |
| Serverless | intermittent or unpredictable traffic | no instances to manage, scales to zero, cold starts (4 MB / 60 s) |
| Asynchronous | large payload or long processing, near real-time | queued; up to 1 GB and 1 hour; scales to zero; results to S3 |
| Batch transform | a whole dataset, no instant answer | offline over S3 data; no persistent endpoint |

> Remember: Real-time = right now. Serverless = sporadic. Asynchronous = big and slow. Batch = bulk overnight.

| Fit | Underfitting | Good fit | Overfitting |
|---|---|---|---|
| Also called | high bias | balanced | high variance |
| Train / Test score | poor / poor | good / good | excellent / poor |
| Cause | model too simple, too few features | right complexity, enough data | memorised noise; too complex or too little data |
| Fix | more features, more complex model, train longer | keep monitoring | more or augmented data, regularisation, early stopping, simpler model |

> Remember: Great on training, bad on test = overfitting. Bad on both = underfitting.

## Task 1.2 · Identify practical use cases for AI

🔥 Hot topics: 02.2 problem type to technique · 03.2 speech and language services · 04.4 SageMaker AI toolchain

**Pick a technique, or none**: Regression (a number: house price, demand) · Classification (a category: fraud or not) · Clustering (group similar items, no labels) · Forecasting (future values from time-series) · Anomaly detection (fraud, faulty sensors, intrusions) · **Don't use ML** when an exact answer or a specific outcome is needed (not a prediction), rules are already known, cost outweighs benefit, or data is poor.

> Remember: ML adds value by assisting decisions, scaling and automating. It gives a probability, never a guarantee.

| AWS AI service | Job | Remember |
|---|---|---|
| Amazon Transcribe | speech to text | Call Analytics, subtitles, PII redaction |
| Amazon Polly | text to speech | SSML controls delivery |
| Amazon Translate | translation | real-time or batch, custom terminology |
| Amazon Comprehend | insights from text | sentiment, entities, key phrases, PII, topics, toxicity |
| Amazon Lex | chatbots (voice and text) | intents and slots, Alexa technology |
| Amazon Rekognition | image and video analysis | faces, objects, moderation, text in scenes |
| Amazon Textract | document extraction | text, forms (key-value pairs), tables |
| Amazon Personalize | recommendations | real-time, no ML expertise needed |

Also: Comprehend Medical (medical text) · AWS HealthScribe (doctor-patient conversation to transcript plus GenAI clinical notes) · Amazon Kendra (enterprise document search) · AWS Transform (v1.1, agentic AI to migrate and modernise .NET, mainframe, VMware). Real-world examples named in v1.2: knowledge bases (Kendra, Bedrock Knowledge Bases) and agentic AI (Bedrock Agents, AgentCore, Strands Agents) (v1.2 objective). Forecast, Fraud Detector, Lookout and Panorama are retired or closed to new customers; recognise the names only (03.9).

> Remember: Transcribe hears, Polly speaks, Translate converts, Comprehend understands, Lex chats, Rekognition sees, Textract reads documents.

| SageMaker AI feature | What it does | Feature | What it does |
|---|---|---|---|
| Canvas | no-code ML for business analysts | Clarify | detect bias; explain predictions (SHAP) |
| Studio | web IDE for data scientists | Model Monitor | drift and quality in production |
| Data Wrangler | prepare and transform data | Pipelines | automate ML workflows (MLOps) |
| Ground Truth | human labelling of training data | Model Registry | version and approve models |
| Feature Store | store, share, reuse features | Model Cards | document intended use and risk |
| JumpStart | pre-trained models and solution templates | Automatic model tuning | finds best hyperparameters |

Unified Studio = one environment for data and AI. Ground Truth Plus = fully managed labelling, no workforce to manage. Clarify (since 2026-07) and A2I are closed to new customers (17.4); the exam still answers by function.

> Remember: Bias or explain = Clarify. Drift = Model Monitor. Labels = Ground Truth. No-code = Canvas.

| | Traditional ML | Foundation model |
|---|---|---|
| Scope / data | one narrow task / usually tabular | many tasks / unstructured |
| Explainability | easier to explain and audit | black box, nondeterministic |
| Cost and speed | small, cheap, fast | larger, costlier per call |
| Pick when | regulators need explanations; tight latency or cost | language, content generation, little training data |
| Get and run | train your own, host on SageMaker | Bedrock API (managed) or JumpStart / self-hosted |

Decide on regulatory concerns, explainability requirements and operational constraints.

> Remember: Least operational overhead = managed API (Bedrock). Most control = self-hosted on SageMaker, EC2 or EKS.

## Task 1.3 · Describe the AI/ML development lifecycle

🔥 Hot topics: 04.1 lifecycle overview · 04.3 training concepts · 04.5 monitoring after deployment · 06.2 confusion matrix · 06.3 classification metrics

🔥 **The confusion matrix and accuracy / precision / recall / F1 are near-certain on the exam, usually one question per type. Practise them first (06.2, 06.3).**

1 Frame (business goal into an ML problem; compliance requirements are set here) → 2 Collect (S3, Glue, Data Exchange) → 3 Prepare (Glue DataBrew is no-code and outside SageMaker, Data Wrangler, Ground Truth, Feature Store) → 4 Train and tune (training jobs, automatic model tuning) → 5 Evaluate (metrics; Clarify for bias) → 6 Deploy (endpoints; Bedrock for FMs) → 7 Monitor (Model Monitor, CloudWatch; retrain on drift). v1.2 lists Amazon Bedrock, Amazon Quick, Kiro and SageMaker AI as services across the pipeline stages (v1.2 objective). Managed API (Bedrock) vs self-hosted API (SageMaker, EC2, EKS): 05.3.

> Remember: MLOps = repeatable, automated, versioned, monitored. Drift, then Model Monitor detects, Pipelines retrains, Model Registry versions.

**Confusion matrix** (source of every classification metric): TP, FP, TN, FN.

| Metric | Meaning | Use when |
|---|---|---|
| Accuracy | correct / total = (TP + TN) / all | classes are balanced |
| Precision | TP / (TP + FP): flagged items that were right | false positives are costly |
| Recall | TP / (TP + FN): real cases you caught | false negatives are costly (cancer, fraud) |
| F1 score | harmonic mean of precision and recall | classes are imbalanced |
| AUC-ROC | class separation across thresholds (0.5 random, 1 perfect) | comparing classifiers |
| MAE, RMSE, R² | size of errors (RMSE punishes big misses); variance explained | regression models |
| Business | ROI, cost per user, development cost, customer feedback | proving value |

> Remember: Recall = "don't miss any". Precision = "don't cry wolf".

## Stem signal → Answer

| Stem says | Answer | Topic |
|---|---|---|
| 🔥 evaluate a classifier's TP, FP, TN, FN; classify material types in images | Confusion matrix (not a correlation matrix, R², MSE) | 06.2 |
| 🔥 missing a positive is dangerous | Optimise recall | 06.3 |
| 🔥 review fewer cases that are not actually fraudulent | Precision | 06.3 |
| 🔥 how many images the model classified correctly; correct ÷ total | Accuracy | 06.3 |
| 95% accuracy but rarely finds actual buyers (imbalanced) | F1 / recall, not accuracy | 06.5 |
| 🔥 labelled data, predict a category | Supervised classification | 02.2 |
| 🔥 group customers, no labels | Unsupervised clustering (K-means) | 02.2 |
| 🔥 rewards and penalties; improves from feedback | Reinforcement learning | 01.3 |
| 🔥 abnormal patterns in sensor data, no labelled data | Autoencoder / Random Cut Forest | 02.2 |
| 🔥 neutral, positive or negative sentiment | Classification | 02.2 |
| exact, rule-based outcome; fixed formula (transpose, rotate images) | Don't use ML: write code / Lambda | 02.1 |
| suggest words for missing text (complete the sentence = LLM) | BERT (masked language model) | 02.3 |
| hear what users say and give voice responses | Transcribe (listen) + Polly (speak) | 02.4 |
| regulators require an explanation, tabular data | Traditional ML, not an FM | 02.5 |
| images plus text descriptions, LEAST operational overhead | Bedrock multimodal FM + prompt | 02.5 |
| 🔥 audio of customer calls; subtitles | Transcribe (first stop for audio) | 03.2 |
| tables and forms from scanned documents; IDP | Amazon Textract | 02.4 |
| customise search results for each user | Personalize (not Kendra) | 03.5 |
| doctors dictate clinical notes, generative AI | AWS HealthScribe | 03.7 |
| harmful comments, will not use labelled data | Comprehend toxicity detection | 03.3 |
| modernize legacy .NET, migrate VMware with agentic AI | AWS Transform (not Translate) | 03.9 |
| 🔥 detect bias or explain a prediction | SageMaker Clarify | 17.4 |
| 🔥 no coding experience, forecast demand | SageMaker Canvas (Data Wrangler only prepares data) | 04.4 |
| humans label training data | Ground Truth (no workforce to manage = Ground Truth Plus) | 04.2 |
| share variables (features) across teams | Feature Store | 04.2 |
| no-code visual data cleaning, outside SageMaker | AWS Glue DataBrew | 04.2 |
| 🔥 correlation matrix, statistics, visualising data | EDA (looks only); preprocessing changes data | 04.1 |
| 🔥 filtering recordings by duration and language | Data preprocessing | 04.1 |
| categorises each record as personal or business | Data labeling | 04.2 |
| advantage of a pre-trained model | Faster time to deployment | 04.7 |
| 🔥 good on training data, poor on new data | Overfitting: more data or more regularisation | 04.3 |
| 🔥 still training, accuracy not high enough yet | Increase epochs | 04.3 |
| 🔥 accuracy drops in production; data drift beyond threshold | Model Monitor detects; retrain with fresh data | 04.5 |
| repeatable, automated, retrain on drift | MLOps: Pipelines + Model Registry + Model Monitor | 04.6 |
| 🔥 which phase determines compliance requirements | Business goal identification | 04.1 |
| 🔥 up to 1 GB, up to 1 hour, near real-time | Asynchronous inference | 05.2 |
| 🔥 score a whole dataset overnight; monthly, no persistent endpoint | Batch transform | 05.2 |
| 🔥 intermittent traffic, no instances to manage | Serverless inference | 05.2 |
| edge devices, lowest latency | Optimised small language model on the device | 05.4 |
| speed varies through the day, data stored in RDS | Time series (storage location is irrelevant) | 01.4 |

## Traps

- "Classify customers into tiers" with unlabelled data is clustering, not supervised. Check for labels, not the verb.
- k-NN looks like k-means but is supervised classification and needs labels; logistic regression classifies, linear regression outputs numbers.
- "Near real-time" tempts Real-time, but only Asynchronous fits 1 GB / 1 hour; Serverless is also too small.
- Async and Batch both handle big data: queued per-request with an endpoint = Async; "monthly, not time sensitive, no persistent endpoint" = Batch.
- Clarify detects bias; Model Monitor detects drift (including bias drift) in production. Ground Truth labels training data; A2I reviews live predictions.
- Data Wrangler only prepares data, it cannot build models or forecast. Studio is hands-on; Model Dashboard only views.
- For overfitting, more epochs or features make it worse; the fix is more data and stronger regularisation.
- Accuracy misleads on imbalanced classes. RMSE, MSE and R² are regression metrics, so they are wrong for classification stems.
- A pre-trained model's advantage is faster deployment, not higher accuracy or more control.
- "Bias" has two meanings: unfair to people (Domain 4) vs high bias = underfitting. Check whether the stem is about people or model performance.
- When the outcome must be exact, neural networks and LLMs (high temperature is more random) are wrong; if rules can be written, skip ML.
- Harmful text comments with no labelled data → Amazon Comprehend toxicity detection (pre-trained), not a model you train in SageMaker.
- "Bias and drift on a deployed model" → SageMaker Model Monitor, not a one-off Clarify report.
