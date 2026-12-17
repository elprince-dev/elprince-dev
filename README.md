<p align="center">
  <a href="https://elprince.net">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/header-dark.svg">
      <img alt="Mohammad El Prince, Agentic AI Software Engineer" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/header-light.svg" width="100%">
    </picture>
  </a>
</p>

<p align="center">
  I build production AI and serverless systems on AWS, at Amazon and on my own, and I own them end to end: architecture, infrastructure as code, tests and monitoring.
</p>

<p align="center">
  <a href="https://elprince.net"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-work-dark.svg"><img alt="View my work" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-work-light.svg" height="40"></picture></a>
  <a href="https://elprince.net/Resume%20-%20External.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-resume-dark.svg"><img alt="Resume" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-resume-light.svg" height="40"></picture></a>
  <a href="https://www.linkedin.com/in/elprince-dev/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-linkedin-dark.svg"><img alt="LinkedIn" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-linkedin-light.svg" height="40"></picture></a>
  <a href="mailto:mohammad-elprince@proton.me"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-email-dark.svg"><img alt="Email" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-email-light.svg" height="40"></picture></a>
</p>

## Selected work

### Noor AI

An Islamic Q&A assistant that answers from the Quran and hadith and cites the verse or hadith behind every answer. It is live at [nooraichat.com](https://nooraichat.com) with free questions and paid plans.

<p>
  <a href="https://nooraichat.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/noor-ai-dark.webp">
      <img alt="The Noor AI home page: Bring your questions. Noor brings the sources." src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/noor-ai-light.webp" width="100%">
    </picture>
  </a>
</p>

- **Citations come from the data.** Each verse and hadith is its own retrieval unit with its citation attached, so the model quotes references and cannot invent them. Amazon Bedrock Knowledge Base on S3 Vectors, Cohere multilingual embeddings for Arabic and English, Claude Haiku 4.5.
- **Serverless end to end.** Streaming FastAPI on Lambda behind CloudFront, a LangChain agent with DynamoDB memory, Cognito sign-in and Stripe billing with per-user cost limits, deployed as eight AWS CDK stacks.
- **Measured in production.** Per-request traces of latency, tokens and cost feed a CloudWatch dashboard and alarms. An offline harness scores a golden dataset with an LLM judge, and user feedback routes weak answers back into it. 1,900+ automated tests.

<sub>Python · FastAPI · LangChain · Amazon Bedrock · AWS CDK · DynamoDB · Next.js · Tailwind CSS</sub>

[Live site](https://nooraichat.com) · [Demo video](https://www.youtube.com/watch?v=Lj784Wq4Fnc)

### MatchLayer

An ATS simulator that shows candidates how their resume scores against a job description, and why. In progress as a seven-phase build from MVP to SaaS.

- Match scores combine sentence-embedding similarity in pgvector with keyword coverage, plus a skill-gap breakdown and suggestions.
- Streamed AI coaching for resume feedback, bullet rewrites and interview questions, now growing into LangGraph agent workflows.
- A Next.js and FastAPI monorepo on PostgreSQL and Redis, with TypeScript types and Zod schemas generated from the API's OpenAPI spec.

<sub>Python · FastAPI · sentence-transformers · pgvector · LangGraph · Next.js · TypeScript · Docker</sub>

[Repository](https://github.com/elprince-dev/MatchLayer)

### YasMade

An online shop and workshop-booking site for a handmade embroidery business, used by real customers.

- React (Vite) storefront with cart, orders, workshop booking, a blog and an admin dashboard, on Supabase with Zustand state.
- Moved from Netlify and Vercel to AWS: S3 and CloudFront hosting, SES email through Lambda, and a self-mutating CDK pipeline.

<sub>React · Vite · Tailwind CSS · Supabase · Zustand · AWS CDK · CloudFront · SES</sub>

[Live site](https://dev.yasmade.net) · [Demo video](https://www.youtube.com/watch?v=v2QkcMPeY3w) · [AWS repository](https://github.com/elprince-dev/YasMadeAWS)

## At Amazon

I build serverless tools and platform features for Amazon's fulfillment network in Ontario.

- 20+ serverless automations and services (Python, TypeScript, Lambda, EventBridge, CDK) that turn operational data into real-time alerts for managers through Slack, SES and SNS.
- Backend and data features for a quality management platform in daily production use: tRPC endpoints, DynamoDB models with GSI-backed queries and defect analytics, shipped at 100% test coverage.
- An LLM-powered Slack bot on Amazon Bedrock that answers operational questions from S3 data.

Before this I spent almost four years in fulfillment operations leading teams of 50+, and that work decides which problems my tools solve. Before Amazon I did mechanical engineering research: an MSc and an MEng, fluid-flow work with Saudi Aramco, and three peer-reviewed papers.

## Stack

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py%2Cts%2Cfastapi%2Cnodejs%2Creact%2Cnextjs%2Ctailwind%2Caws%2Cdynamodb%2Cpostgres%2Credis%2Csupabase%2Cdocker%2Cgithubactions%2Clinux%2Cgit&perline=8&theme=dark">
    <img alt="Python, TypeScript, FastAPI, Node.js, React, Next.js, Tailwind CSS, AWS, DynamoDB, PostgreSQL, Redis, Supabase, Docker, GitHub Actions, Linux and Git" src="https://skillicons.dev/icons?i=py%2Cts%2Cfastapi%2Cnodejs%2Creact%2Cnextjs%2Ctailwind%2Caws%2Cdynamodb%2Cpostgres%2Credis%2Csupabase%2Cdocker%2Cgithubactions%2Clinux%2Cgit&perline=8&theme=light">
  </picture>
</p>

| Area | Tools |
| :--- | :--- |
| AI | Amazon Bedrock (Claude, Knowledge Bases), LangChain, LangGraph, RAG, embeddings, S3 Vectors, pgvector, LLM evaluation |
| AWS | CDK, Lambda, API Gateway, DynamoDB, S3, EventBridge, CloudFront, Lambda@Edge, Cognito, SES, SNS, IAM, VPC, Route 53, CloudWatch |
| Backend | Python, FastAPI, Node.js, tRPC, PostgreSQL, Redis, Supabase, SQL |
| Frontend | TypeScript, React 19, Next.js, Vite, Tailwind CSS, Zustand |
| Quality | pytest, Vitest, property-based testing (Hypothesis, fast-check), Storybook, CI/CD, WCAG 2.1 AA |

## Certifications

- AWS Certified Solutions Architect – Associate
- AWS Certified Cloud Practitioner
- IBM Machine Learning with Python and Deep Learning with Keras (Coursera)

## Ready to connect?

I'm open to AI engineering, backend and cloud roles, and lately I'm going deeper into multi-agent systems and the Model Context Protocol. Reach me by [email](mailto:mohammad-elprince@proton.me) or on [LinkedIn](https://www.linkedin.com/in/elprince-dev/).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/output/github-contribution-grid-snake-dark.svg">
  <img alt="A snake eating my GitHub contribution graph" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/output/github-contribution-grid-snake.svg" width="100%">
</picture>

<p align="center">
  <sub><i>“Verily, Allah loves that when any one of you does a job, he perfects it.”</i> Prophet Muhammad ﷺ</sub>
</p>
