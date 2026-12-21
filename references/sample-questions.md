# Sample questions (original)

15 original questions written for this skill, mainly on objectives added in exam guide v1.1 (AgentCore components, Strands / MCP, Trainium vs Inferentia, cross-Region inference, context engineering, agent business metrics, open source licensing, AWS Transform, Aurora pgvector, Kiro). They are not real exam questions.

Use them two ways: as the style and difficulty bar for every question you write, and as a ready-made set when a learner wants v1.1 practice. Each answer block names the blueprint topic it tests.

## S01 · Domain 3
A company has a set of existing internal REST APIs and AWS Lambda functions. The company is building an AI agent and wants the agent to discover and call these existing services as tools by using the Model Context Protocol (MCP), with the LEAST development effort.

Which Amazon Bedrock AgentCore component meets these requirements?

- A. AgentCore Memory
- B. AgentCore Gateway
- C. AgentCore Code Interpreter
- D. AgentCore Observability

> [!success]- Answer and explanation
> Blueprint topic: 12.4 AgentCore
>
> **Answer: B**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | existing REST APIs and Lambda functions | ready-made services that must become agent tools |
> | discover and call ... as tools by using MCP | the services become MCP tools that the agent can discover and call |
>
> **Options**
> - ❌ A. Memory: stores conversation context (short-term and long-term), has nothing to do with tools
> - ✅ B. Gateway: converts APIs, Lambda functions and existing services into **MCP-compatible tools** that the agent can discover and call
> - ❌ C. Code Interpreter: runs code securely in a sandbox
> - ❌ D. Observability: traces, logs and dashboards that show what the agent did
>
> 💡 **Takeaway**: existing API → agent tool (MCP) → **Gateway**. Think of Gateway as an adapter plug that converts an old socket into an interface the agent can use.

## S02 · Domain 3
A company's AI agent must read and update a user's tickets in a third-party project management tool. The agent must act with that specific user's permissions, and user credentials must not be hardcoded in the agent code.

Which Amazon Bedrock AgentCore component should the company use?

- A. AgentCore Identity
- B. AgentCore Runtime
- C. AgentCore Browser tool
- D. AgentCore Memory

> [!success]- Answer and explanation
> Blueprint topic: 12.4, 12.6 agent security
>
> **Answer: A**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | act with that specific user's permissions | the agent acts as this user, with this user's rights |
> | credentials must not be hardcoded | no credentials written into the code |
>
> **Options**
> - ✅ A. Identity: manages agent identity and access: who may call the agent (inbound), and which credentials the agent uses **on behalf of the user** to reach third-party services or AWS (outbound)
> - ❌ B. Runtime: hosts and runs the agent, does not decide "acting as whom"
> - ❌ C. Browser tool: lets the agent operate web pages, unrelated to permissions
> - ❌ D. Memory: remembers context
>
> 💡 **Takeaway**: "on behalf of the user" / "act with that user's permissions" / "no hardcoded credentials" → **Identity**.

## S03 · Domain 3
A travel company is building an AI agent. Users expect the agent to remember their seat and meal preferences in future conversations, even after a session ends.

Which solution meets this requirement with the LEAST operational overhead?

- A. Increase the maximum token count of the model.
- B. Store the conversation history in model invocation logs.
- C. Use Amazon Bedrock AgentCore Memory.
- D. Fine-tune the model on each user's past conversations.

> [!success]- Answer and explanation
> Blueprint topic: 12.4, 13.4 context engineering
>
> **Answer: C**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | remember ... in future conversations, even after a session ends | long-term memory that persists across sessions |
> | LEAST operational overhead | a managed service, the least effort |
>
> **Options**
> - ❌ A. Increase max tokens: only lets a single answer run longer. The model itself is stateless, so it still will not remember anything in the next conversation
> - ❌ B. invocation logging: audit retention only, the logs are never fed back to the model
> - ✅ C. AgentCore Memory: managed **short-term and long-term** memory that keeps context across turns and across sessions
> - ❌ D. per-user fine-tuning: expensive, slow, and one model per user is not realistic
>
> 💡 **Takeaway**: an FM is stateless. "Remember the user across sessions" → **AgentCore Memory** (or Bedrock Agents memory), not logging and not fine-tuning.

## S04 · Domain 3
A development team wants to write an AI agent in Python code. The team wants an open source SDK in which the developer provides a prompt and a list of tools, and the model plans and calls the tools by itself. The team will decide later where to deploy the agent.

Which option meets these requirements?

- A. Amazon Bedrock Flows
- B. Amazon Bedrock Marketplace
- C. Strands Agents
- D. Amazon Bedrock AgentCore Runtime

> [!success]- Answer and explanation
> Blueprint topic: 12.5
>
> **Answer: C**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | write an AI agent in Python code, open source SDK | a code-first, open source toolkit for building agents |
> | the model plans and calls the tools by itself | model-driven: the model does the planning |
> | decide later where to deploy | the deployment platform is a separate decision |
>
> **Options**
> - ❌ A. Flows: visually connects **fixed steps** into a workflow, the model does not plan by itself
> - ❌ B. Marketplace: a catalogue of niche models
> - ✅ C. Strands Agents: AWS open source agent SDK, model-driven, native MCP support. Once written, the agent can be deployed to AgentCore Runtime, Lambda, EKS and so on
> - ❌ D. AgentCore Runtime: the platform that **runs** agents, not an SDK for writing them
>
> 💡 **Takeaway**: Strands **writes** → AgentCore **runs** → Bedrock Agents **configures**.

## S05 · Domain 3
A company processes incoming support emails in the same fixed order every time: summarize the email, classify it into one of five categories, and then route it to a team. The company wants a visual, predefined workflow on Amazon Bedrock where the steps do not change at runtime.

Which solution meets these requirements?

- A. Amazon Bedrock Agents with action groups
- B. Amazon Bedrock Flows
- C. Amazon Bedrock AgentCore Memory
- D. Amazon Bedrock Knowledge Bases

> [!success]- Answer and explanation
> Blueprint topic: 12.5
>
> **Answer: B**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | same fixed order every time | the steps are fixed |
> | visual, predefined workflow ... do not change at runtime | visual, defined in advance, unchanged at runtime |
>
> **Options**
> - ❌ A. Bedrock Agents: the FM **decides for itself** which tool to call at runtime, suited to tasks whose steps are not fixed
> - ✅ B. Flows: connects prompts, FMs, KBs, Lambda functions and conditional branches into a **predefined** workflow with a deterministic path
> - ❌ C. AgentCore Memory: memory, does not orchestrate workflows
> - ❌ D. Knowledge Bases: RAG retrieval, does not orchestrate workflows
>
> 💡 **Takeaway**: fixed path → **Flows** (a pipeline). The next step depends on reasoning → **Agents**.

## S06 · Domain 3
A company has built several AI agents with different frameworks. Each agent currently needs custom integration code for every external data source and tool. The company wants a single open standard so that any agent can connect to tools and data sources in a consistent way.

Which option meets this requirement?

- A. Model Context Protocol (MCP)
- B. Retrieval Augmented Generation (RAG)
- C. Chain-of-thought prompting
- D. Amazon Bedrock Guardrails

> [!success]- Answer and explanation
> Blueprint topic: 12.3 MCP
>
> **Answer: A**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | custom integration code for every ... tool | every tool needs its own one-off integration |
> | single open standard ... consistent way | one shared, open standard |
>
> **Options**
> - ✅ A. MCP: an **open standard protocol** that connects agents / LLM applications to external tools and data sources. Write an MCP server once and any MCP-capable agent can use it
> - ❌ B. RAG: retrieves documents to add context, it is an approach and not a standard for connecting tools
> - ❌ C. CoT: a prompting technique
> - ❌ D. Guardrails: safety filtering
>
> 💡 **Takeaway**: MCP is the **USB-C** of the AI world: one standard interface that any tool can plug into.

## S07 · Domain 3
A company uses an Amazon Bedrock agent that can issue customer refunds through an action group. Company policy requires that a human employee approves every refund before the agent runs the action.

Which solution meets this requirement?

- A. Increase the temperature of the agent's model.
- B. Enable user confirmation for the refund action in the action group.
- C. Add the refund policy document to a knowledge base.
- D. Turn on model invocation logging.

> [!success]- Answer and explanation
> Blueprint topic: 12.6 agent security and governance
>
> **Answer: B**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | a human employee approves every refund before the agent runs the action | human approval is required before execution |
>
> **Options**
> - ❌ A. Raise temperature: only changes randomness, adds no approval step
> - ✅ B. user confirmation (a form of return of control): once the agent has prepared the call parameters it **stops first** and waits for the application or a person to confirm before executing
> - ❌ C. Add to a knowledge base: the agent can "know" the policy but is not forced to wait for human approval
> - ❌ D. invocation logging: after-the-fact audit, cannot block anything beforehand
>
> 💡 **Takeaway**: high-risk actions (refunds, deletions, payments) need a human to approve first → **user confirmation / return of control**. To limit what an agent can do → IAM least privilege, AgentCore Policy.

## S08 · Domain 2
A company plans to train a large foundation model from scratch on Amazon EC2 and later serve it for high-volume inference. The company wants AWS purpose-built chips that give better price performance than comparable GPU instances.

Which combination meets these requirements?

- A. AWS Inferentia for training and AWS Trainium for inference
- B. AWS Trainium for training and AWS Inferentia for inference
- C. AWS Graviton for training and AWS Inferentia for inference
- D. AWS Nitro for training and AWS Trainium for inference

> [!success]- Answer and explanation
> Blueprint topic: 09.6 custom silicon (Trainium vs Inferentia)
>
> **Answer: B**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | train ... from scratch | training |
> | serve it for high-volume inference | inference |
> | purpose-built chips, better price performance | AWS-designed accelerator chips, price performance |
>
> **Options**
> - ❌ A. The roles are reversed
> - ✅ B. **Trainium** is designed for training (Trn1 / Trn2) and **Inferentia** is designed for inference (Inf1 / Inf2). Both are used through the AWS Neuron SDK
> - ❌ C. Graviton is a general-purpose ARM CPU, not an ML training accelerator
> - ❌ D. Nitro is the virtualisation and security foundation of EC2, not an ML chip
>
> 💡 **Takeaway**: go by the names: **Train**ium = training, **Infer**entia = inference. With Bedrock you do not need to think about the underlying chips.

## S09 · Domain 2
A company runs a generative AI application on an Amazon Bedrock on-demand model in one AWS Region. During traffic spikes, some requests are throttled. The company wants to improve availability during bursts without managing infrastructure or purchasing reserved capacity.

Which solution meets these requirements?

- A. Use cross-Region inference.
- B. Use a prompt router.
- C. Use Batch inference.
- D. Fine-tune a smaller model.

> [!success]- Answer and explanation
> Blueprint topic: 09.6 cost trade-offs
>
> **Answer: A**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | throttled during traffic spikes | burst traffic is being rate-limited |
> | without ... purchasing reserved capacity | no Provisioned Throughput |
>
> **Options**
> - ✅ A. cross-Region inference: spreads requests for the **same model** across several Regions, absorbing bursts and improving availability
> - ❌ B. prompt router: routes between **different models** by request difficulty, aimed at saving money and not at absorbing bursts
> - ❌ C. Batch: asynchronous and offline, a real-time application cannot wait
> - ❌ D. fine-tune a smaller model: slow and expensive, and does not fix throttling
>
> 💡 **Takeaway**: do not mix up the two "routers": **cross-Region** = same model, many Regions (availability). **prompt router** = many models, same Region (cost).

## S10 · Domain 2
An AI assistant gives poor answers in long conversations. Investigation shows that each request sends the full chat history, entire policy documents, and all tool definitions, so the most relevant facts are buried and the context window is nearly full.

Which approach BEST addresses the root cause?

- A. Increase the temperature so the model explores more options.
- B. Use context engineering to select, summarize, and structure only the information the model needs for each step.
- C. Switch to a model with more parameters.
- D. Fine-tune the model on the policy documents.

> [!success]- Answer and explanation
> Blueprint topic: 13.4, 07.8 context engineering
>
> **Answer: B**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | most relevant facts are buried | the key information is drowned out |
> | context window is nearly full | the context window is almost full |
>
> **Options**
> - ❌ A. Raise temperature: more random, more likely to drift off topic
> - ✅ B. **context engineering**: deliberately decide "what goes into the context window, how it is organised and when": summarise old conversation, retrieve only relevant passages, supply only the tools needed for this step
> - ❌ C. Use a larger model: expensive, and does not fix "too much irrelevant content stuffed in"
> - ❌ D. Fine-tuning: changes the weights, not what each request carries, and a policy change means retraining again
>
> 💡 **Takeaway**: prompt engineering = how the instructions are written. **context engineering** = how the whole input (instructions + examples + retrieved content + history + tools) is selected and arranged.

## S11 · Domain 2
A retailer deploys an AI agent that handles product return requests end to end: it checks the order, creates the return label, and issues the refund. The company wants a metric that shows whether the agent delivers business value.

Which metric is MOST appropriate?

- A. Perplexity of the model's responses
- B. Average number of tokens per response
- C. Task completion rate without human handoff
- D. BLEU score against reference responses

> [!success]- Answer and explanation
> Blueprint topic: 08.4, 16.6 agent evaluation
>
> **Answer: C**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | handles ... end to end | the agent completes the whole job independently |
> | delivers business value | a business metric, not a model technical metric |
>
> **Options**
> - ❌ A. Perplexity: a technical metric for language models, unrelated to the business outcome
> - ❌ B. average token count: reflects only length and cost
> - ✅ C. **task completion rate**: the share of tasks the agent finishes on its own without handing off to a human, which maps directly to "does it get the job done for the company"
> - ❌ D. BLEU: a text similarity metric for translation
>
> 💡 **Takeaway**: business metric for an agent → **task completion rate**, supplemented by whether tool calls were correct, the number of steps and the cost. Circle the words "business value" in the stem first.

## S12 · Domain 4
A company wants to download an open-weight model from a public model hub, fine-tune it, and include it in a commercial product that it sells to customers.

What should the company verify FIRST?

- A. That the model ranks first on a public leaderboard
- B. That the model license permits commercial use and derivative models
- C. That the model has more than 70 billion parameters
- D. That the model's outputs are automatically free of bias

> [!success]- Answer and explanation
> Blueprint topic: 19.4 open source models and licensing
>
> **Answer: B**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | include it in a commercial product | commercial use |
> | fine-tune it | produces a derivative model |
> | verify FIRST | the first check to make |
>
> **Options**
> - ❌ A. first on the leaderboard: good performance does not mean it can be legally used commercially
> - ✅ B. **license**: some open source models restrict commercial use, limit the number of users, or set terms for derivative models. If the licence is not compliant, nothing built afterwards can be sold
> - ❌ C. parameter count: irrelevant to whether the model can be used
> - ❌ D. Open does not mean unbiased: published weights still need to be tested for bias
>
> 💡 **Takeaway**: commercial use of an open source model → check the **license** first. "Open weights" also does not mean the training data and code are public.

## S13 · Domain 1
A company wants to modernize legacy .NET applications and migrate VMware workloads to AWS. The company wants an AWS service that uses agentic AI to automate the assessment and transformation work.

Which AWS service meets these requirements?

- A. Amazon Translate
- B. Amazon Transcribe
- C. AWS Transform
- D. Amazon Textract

> [!success]- Answer and explanation
> Blueprint topic: 03.9 new v1.1 services
>
> **Answer: C**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | modernize legacy .NET applications, migrate VMware workloads | legacy modernisation and migration |
> | agentic AI to automate | an agent does the work automatically |
>
> **Options**
> - ❌ A. Translate: text translation
> - ❌ B. Transcribe: speech to text
> - ✅ C. **AWS Transform**: agentic AI migration and modernisation service (.NET, mainframe, VMware and so on)
> - ❌ D. Textract: extracts text and tables from documents
>
> 💡 **Takeaway**: do not mix up the four "Tra / Tex" names: Trans**late** = translation, Trans**cribe** = dictation, Trans**form** = migration and modernisation, Tex**tract** = document extraction.

## S14 · Domain 3
A company's engineering team already runs Amazon Aurora PostgreSQL and has strong SQL skills. The company wants to build a RAG application on Amazon Bedrock Knowledge Bases and store the vector embeddings in a database the team already knows.

Which vector store meets these requirements?

- A. Amazon Aurora PostgreSQL with the pgvector extension
- B. Amazon DynamoDB with global tables
- C. Amazon S3 Glacier
- D. Amazon Redshift with materialized views

> [!success]- Answer and explanation
> Blueprint topic: 11.5 vector databases (Aurora added in v1.1)
>
> **Answer: A**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | already runs Aurora PostgreSQL, strong SQL skills | the team already knows PostgreSQL |
> | store the vector embeddings | a vector store is needed |
>
> **Options**
> - ✅ A. Aurora PostgreSQL + **pgvector**: stores vectors and runs similarity search inside the familiar PostgreSQL, and can serve as the vector store for Bedrock Knowledge Bases
> - ❌ B. DynamoDB global tables: a multi-Region replicated key-value store, not a vector store option here
> - ❌ C. S3 Glacier: archive storage with slow retrieval, cannot do real-time retrieval
> - ❌ D. Redshift materialized views: precomputed views in a data warehouse, not vector search
>
> 💡 **Takeaway**: "already on PostgreSQL / SQL skills + vectors" → **Aurora PostgreSQL (pgvector)**. Other common vector stores: OpenSearch Serverless, Neptune Analytics, S3 Vectors and so on, check the current documentation.

## S15 · Domain 2
A software team wants an AI-powered IDE from AWS that turns a natural-language feature request into written requirements, a design, and a task list before it generates code, so that the AI-generated work is structured and reviewable.

Which AWS offering meets these requirements?

- A. Amazon Q in QuickSight
- B. Kiro
- C. Amazon CodeGuru Reviewer
- D. PartyRock

> [!success]- Answer and explanation
> Blueprint topic: 09.3 the Q family and Kiro
>
> **Answer: B**
>
> **Key phrases**
>
> | Phrase | What it signals |
> |---|---|
> | AI-powered IDE | an AI coding environment |
> | requirements, a design, and a task list before it generates code | spec first, then code |
>
> **Options**
> - ❌ A. Q in QuickSight: BI reports and charts
> - ✅ B. **Kiro**: AWS agentic AI IDE built around **spec-driven development**: requirements are first organised into requirements / design / tasks, then code is generated task by task
> - ❌ C. CodeGuru Reviewer: reviews existing code for problems, not an IDE and does not generate code
> - ❌ D. PartyRock: a no-code playground for small GenAI apps, used for learning and experimenting
>
> 💡 **Takeaway**: AI IDE + spec (requirements → design → tasks) → **Kiro**. A coding assistant inside an IDE → Amazon Q Developer.
