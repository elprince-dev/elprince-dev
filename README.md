<p align="center">
  <a href="https://elprince.net">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/header-dark.svg">
      <img alt="Mohammad El Prince, Agentic AI Software Engineer" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/header-light.svg" width="100%">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://elprince.net">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=Philosopher&weight=700&size=24&duration=3200&pause=900&color=00D294&center=true&vCenter=true&width=640&height=44&lines=Building+production+AI+applications+on+AWS;RAG+%C2%B7+Agents+%C2%B7+LLM+evaluation;Serverless+systems+with+CDK%2C+Lambda+and+DynamoDB;Python+%C2%B7+TypeScript+%C2%B7+FastAPI+%C2%B7+React+%C2%B7+Next.js">
      <img alt="Building production AI applications on AWS" src="https://readme-typing-svg.demolab.com?font=Philosopher&weight=700&size=24&duration=3200&pause=900&color=00875A&center=true&vCenter=true&width=640&height=44&lines=Building+production+AI+applications+on+AWS;RAG+%C2%B7+Agents+%C2%B7+LLM+evaluation;Serverless+systems+with+CDK%2C+Lambda+and+DynamoDB;Python+%C2%B7+TypeScript+%C2%B7+FastAPI+%C2%B7+React+%C2%B7+Next.js">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://elprince.net"><img alt="View my work" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-work.svg" height="62"></a>
  <a href="https://elprince.net/Resume%20-%20External.pdf"><img alt="Resume" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-resume.svg" height="62"></a>
  <a href="https://www.linkedin.com/in/elprince-dev/"><img alt="LinkedIn" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-linkedin.svg" height="62"></a>
  <a href="mailto:mohammad-elprince@proton.me"><img alt="Email" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-email.svg" height="62"></a>
</p>

<p align="center">
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=elprince-dev&label=Profile%20views&color=c13b68&style=for-the-badge">
  <img alt="AWS Certified Solutions Architect" src="https://img.shields.io/badge/AWS_Certified-Solutions_Architect-FFAD33?style=for-the-badge&labelColor=232F3E">
  <img alt="Open to AI, backend and cloud roles" src="https://img.shields.io/badge/Open_to-AI_%C2%B7_Backend_%C2%B7_Cloud_roles-047857?style=for-the-badge&labelColor=0B3D2E">
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-about-dark.svg">
  <img alt="About me" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-about-light.svg">
</picture>

I build production AI and serverless systems on AWS, at Amazon and on my own, and I own them end to end: architecture, infrastructure as code, tests and monitoring.

- 🔭 Running **Noor AI**, a live RAG assistant on Amazon Bedrock with sign-in, billing and evals
- 🤖 Building **LangGraph agent workflows** into MatchLayer
- ☁️ Shipping **20+ serverless automations** at Amazon with Lambda, EventBridge and CDK
- 🌱 Exploring **multi-agent systems** and the **Model Context Protocol**
- 🎓 Before software: an **MSc and an MEng** in mechanical engineering and **three peer-reviewed papers**
- 🎯 Open to **AI engineering, backend and cloud** roles

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-projects-dark.svg">
  <img alt="Featured projects" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-projects-light.svg">
</picture>

### 🌙 Noor AI

<p>
  <a href="https://nooraichat.com"><img alt="Live at nooraichat.com" src="https://img.shields.io/badge/Live-nooraichat.com-E6B92A?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=1A1405"></a>
  <a href="https://www.youtube.com/watch?v=Lj784Wq4Fnc"><img alt="Watch the demo" src="https://img.shields.io/badge/Watch-the_demo-CC0000?style=for-the-badge&logo=youtube&logoColor=white&labelColor=282828"></a>
</p>

An Islamic Q&A assistant that answers from the Quran and hadith and cites the verse or hadith behind every answer. It is live with free questions and paid plans.

<p>
  <a href="https://nooraichat.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/noor-ai-dark.webp">
      <img alt="The Noor AI home page: Bring your questions. Noor brings the sources." src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/noor-ai-light.webp" width="100%">
    </picture>
  </a>
</p>

- 📚 **Citations come from the data.** Each verse and hadith is its own retrieval unit with its citation attached, so the model quotes references and cannot invent them. Bedrock Knowledge Base on S3 Vectors, with Cohere multilingual embeddings for Arabic and English.
- ⚡ **Serverless end to end.** Streaming FastAPI on Lambda behind CloudFront, a LangChain agent with DynamoDB memory, Cognito sign-in and Stripe billing with per-user cost limits, deployed as eight AWS CDK stacks.
- 📈 **Measured in production.** Per-request traces of latency, tokens and cost feed a CloudWatch dashboard and alarms. An offline harness scores a golden dataset with an LLM judge, and user feedback routes weak answers back into it. 1,900+ automated tests.

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white">
  <img alt="LangChain" src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white">
  <img alt="Amazon Bedrock" src="https://img.shields.io/badge/Amazon_Bedrock-01806B?style=flat-square">
  <img alt="Claude Haiku 4.5" src="https://img.shields.io/badge/Claude_Haiku_4.5-D97757?style=flat-square&logo=claude&logoColor=white">
  <img alt="AWS CDK" src="https://img.shields.io/badge/AWS_CDK-C45500?style=flat-square">
  <img alt="DynamoDB" src="https://img.shields.io/badge/DynamoDB-C925D1?style=flat-square">
  <img alt="Cognito" src="https://img.shields.io/badge/Cognito-DD344C?style=flat-square">
  <img alt="Stripe" src="https://img.shields.io/badge/Stripe-635BFF?style=flat-square&logo=stripe&logoColor=white">
  <img alt="Next.js" src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white">
  <img alt="Tailwind CSS" src="https://img.shields.io/badge/Tailwind_CSS-0891B2?style=flat-square&logo=tailwindcss&logoColor=white">
</p>

### 🎯 MatchLayer

<p>
  <a href="https://github.com/elprince-dev/MatchLayer"><img alt="Source on GitHub" src="https://img.shields.io/badge/Source-MatchLayer-6D4AFF?style=for-the-badge&logo=github&logoColor=white&labelColor=24292F"></a>
  <img alt="Status: phase 4 of 7" src="https://img.shields.io/badge/Status-Phase_4_of_7-9B5DE5?style=for-the-badge&labelColor=2E1A47">
</p>

An ATS simulator that shows candidates how their resume scores against a job description, and why. It is a seven-phase build from MVP to SaaS.

- 🧮 **Transparent scoring.** Match scores combine sentence-embedding similarity in pgvector with keyword coverage, plus a skill-gap breakdown and suggestions.
- 💬 **AI coaching.** Streamed resume feedback, bullet rewrites and interview questions, now growing into LangGraph agent workflows.
- 🧱 **Typed monorepo.** Next.js and FastAPI on PostgreSQL and Redis, with TypeScript types and Zod schemas generated from the API's OpenAPI spec.

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white">
  <img alt="sentence-transformers" src="https://img.shields.io/badge/sentence--transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black">
  <img alt="pgvector" src="https://img.shields.io/badge/pgvector-4169E1?style=flat-square&logo=postgresql&logoColor=white">
  <img alt="LangGraph" src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langgraph&logoColor=white">
  <img alt="spaCy" src="https://img.shields.io/badge/spaCy-0782B0?style=flat-square&logo=spacy&logoColor=white">
  <img alt="Redis" src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white">
  <img alt="Next.js" src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white">
</p>

### 🧵 YasMade

<p>
  <a href="https://dev.yasmade.net"><img alt="Live at dev.yasmade.net" src="https://img.shields.io/badge/Live-dev.yasmade.net-B832D6?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=3B0F4A"></a>
  <a href="https://www.youtube.com/watch?v=v2QkcMPeY3w"><img alt="Watch the demo" src="https://img.shields.io/badge/Watch-the_demo-CC0000?style=for-the-badge&logo=youtube&logoColor=white&labelColor=282828"></a>
  <a href="https://github.com/elprince-dev/YasMadeAWS"><img alt="Source on GitHub" src="https://img.shields.io/badge/Source-YasMadeAWS-C45500?style=for-the-badge&logo=github&logoColor=white&labelColor=24292F"></a>
</p>

An online shop and workshop-booking site for a handmade embroidery business, used by real customers.

<p>
  <a href="https://dev.yasmade.net"><img alt="The YasMade home page: Where every stitch tells a story of faith and love." src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/yasmade.webp" width="100%"></a>
</p>

- 🛍️ **Storefront and admin.** React (Vite) shop with cart, orders, workshop booking, a blog and an admin dashboard, on Supabase with Zustand state.
- ☁️ **Moved to AWS.** From Netlify and Vercel to S3 and CloudFront hosting, SES email through Lambda, and a self-mutating CDK pipeline.

<p>
  <img alt="React" src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB">
  <img alt="Vite" src="https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white">
  <img alt="Tailwind CSS" src="https://img.shields.io/badge/Tailwind_CSS-0891B2?style=flat-square&logo=tailwindcss&logoColor=white">
  <img alt="Supabase" src="https://img.shields.io/badge/Supabase-1F9D63?style=flat-square&logo=supabase&logoColor=white">
  <img alt="Zustand" src="https://img.shields.io/badge/Zustand-443E38?style=flat-square">
  <img alt="AWS CDK" src="https://img.shields.io/badge/AWS_CDK-C45500?style=flat-square">
  <img alt="CloudFront" src="https://img.shields.io/badge/CloudFront-8C4FFF?style=flat-square">
  <img alt="SES" src="https://img.shields.io/badge/SES-DD344C?style=flat-square">
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-amazon-dark.svg">
  <img alt="At Amazon" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-amazon-light.svg">
</picture>

I build serverless tools and platform features for Amazon's fulfillment network in Ontario.

- ⚙️ **20+ serverless automations and services** (Python, TypeScript, Lambda, EventBridge, CDK) that turn operational data into real-time alerts for managers through Slack, SES and SNS.
- 📊 **Backend and data features for a quality management platform** in daily production use: tRPC endpoints, DynamoDB models with GSI-backed queries and defect analytics, shipped at 100% test coverage.
- 🤖 **An LLM-powered Slack bot on Amazon Bedrock** that answers operational questions from S3 data.
- 🏭 **Almost four years in fulfillment operations** before that, leading teams of 50+. That work decides which problems my tools solve.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-stack-dark.svg">
  <img alt="Tech stack" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-stack-light.svg">
</picture>

<h3 align="center">💻 Languages</h3>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py%2Cts%2Cjs%2Chtml%2Ccss%2Cbash&theme=dark">
    <img alt="Python, TypeScript, JavaScript, HTML, CSS and Bash" src="https://skillicons.dev/icons?i=py%2Cts%2Cjs%2Chtml%2Ccss%2Cbash&theme=light">
  </picture>
</p>

<h3 align="center">🧠 AI and machine learning</h3>

<p align="center">
  <img alt="Amazon Bedrock" src="https://img.shields.io/badge/Amazon_Bedrock-01806B?style=for-the-badge">
  <img alt="Claude" src="https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=claude&logoColor=white">
  <img alt="LangChain" src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white">
  <img alt="LangGraph" src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langgraph&logoColor=white">
  <img alt="RAG" src="https://img.shields.io/badge/RAG-E6B92A?style=for-the-badge">
  <img alt="pgvector" src="https://img.shields.io/badge/pgvector-4169E1?style=for-the-badge&logo=postgresql&logoColor=white">
  <img alt="Hugging Face" src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black">
  <img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-C76A0A?style=for-the-badge&logo=scikitlearn&logoColor=white">
  <img alt="spaCy" src="https://img.shields.io/badge/spaCy-0782B0?style=for-the-badge&logo=spacy&logoColor=white">
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white">
  <img alt="TensorFlow" src="https://img.shields.io/badge/TensorFlow-E65100?style=for-the-badge&logo=tensorflow&logoColor=white">
  <img alt="Model Context Protocol" src="https://img.shields.io/badge/MCP-6D4AFF?style=for-the-badge">
</p>

<h3 align="center">⚡ Backend and data</h3>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=fastapi%2Cflask%2Cnodejs%2Cpostgres%2Cdynamodb%2Credis%2Csupabase&theme=dark">
    <img alt="FastAPI, Flask, Node.js, PostgreSQL, DynamoDB, Redis and Supabase" src="https://skillicons.dev/icons?i=fastapi%2Cflask%2Cnodejs%2Cpostgres%2Cdynamodb%2Credis%2Csupabase&theme=light">
  </picture>
</p>

<h3 align="center">🎨 Frontend</h3>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=react%2Cnextjs%2Cvite%2Ctailwind&theme=dark">
    <img alt="React, Next.js, Vite and Tailwind CSS" src="https://skillicons.dev/icons?i=react%2Cnextjs%2Cvite%2Ctailwind&theme=light">
  </picture>
</p>

<h3 align="center">🐳 Cloud and DevOps</h3>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=aws%2Cdocker%2Cgithubactions%2Cgit%2Clinux%2Cvercel&theme=dark">
    <img alt="AWS, Docker, GitHub Actions, Git, Linux and Vercel" src="https://skillicons.dev/icons?i=aws%2Cdocker%2Cgithubactions%2Cgit%2Clinux%2Cvercel&theme=light">
  </picture>
</p>

<h3 align="center">☁️ AWS services</h3>

<p align="center">
  <img alt="AWS CDK" src="https://img.shields.io/badge/CDK-C45500?style=for-the-badge">
  <img alt="Lambda" src="https://img.shields.io/badge/Lambda-C45500?style=for-the-badge">
  <img alt="Lambda@Edge" src="https://img.shields.io/badge/Lambda@Edge-C45500?style=for-the-badge">
  <img alt="S3" src="https://img.shields.io/badge/S3-5A7A0F?style=for-the-badge">
  <img alt="DynamoDB" src="https://img.shields.io/badge/DynamoDB-C925D1?style=for-the-badge">
  <img alt="Bedrock" src="https://img.shields.io/badge/Bedrock-01806B?style=for-the-badge">
  <img alt="API Gateway" src="https://img.shields.io/badge/API_Gateway-C7116A?style=for-the-badge">
  <img alt="EventBridge" src="https://img.shields.io/badge/EventBridge-C7116A?style=for-the-badge">
  <img alt="SNS" src="https://img.shields.io/badge/SNS-C7116A?style=for-the-badge">
  <img alt="CloudWatch" src="https://img.shields.io/badge/CloudWatch-C7116A?style=for-the-badge">
  <img alt="CloudFront" src="https://img.shields.io/badge/CloudFront-8C4FFF?style=for-the-badge">
  <img alt="Route 53" src="https://img.shields.io/badge/Route_53-8C4FFF?style=for-the-badge">
  <img alt="VPC" src="https://img.shields.io/badge/VPC-8C4FFF?style=for-the-badge">
  <img alt="Cognito" src="https://img.shields.io/badge/Cognito-DD344C?style=for-the-badge">
  <img alt="IAM" src="https://img.shields.io/badge/IAM-DD344C?style=for-the-badge">
  <img alt="SES" src="https://img.shields.io/badge/SES-DD344C?style=for-the-badge">
  <img alt="WAF" src="https://img.shields.io/badge/WAF-DD344C?style=for-the-badge">
</p>

<h3 align="center">🧪 Testing and quality</h3>

<p align="center">
  <img alt="pytest" src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white">
  <img alt="Vitest" src="https://img.shields.io/badge/Vitest-6E9F18?style=for-the-badge&logo=vitest&logoColor=white">
  <img alt="Playwright" src="https://img.shields.io/badge/Playwright-248A3D?style=for-the-badge">
  <img alt="Hypothesis" src="https://img.shields.io/badge/Hypothesis-5B21B6?style=for-the-badge">
  <img alt="fast-check" src="https://img.shields.io/badge/fast--check-1E3A8A?style=for-the-badge">
  <img alt="Storybook" src="https://img.shields.io/badge/Storybook-FF4785?style=for-the-badge&logo=storybook&logoColor=white">
  <img alt="ESLint" src="https://img.shields.io/badge/ESLint-4B32C3?style=for-the-badge&logo=eslint&logoColor=white">
  <img alt="Ruff" src="https://img.shields.io/badge/Ruff-D7FF64?style=for-the-badge&logo=ruff&logoColor=black">
  <img alt="mypy" src="https://img.shields.io/badge/mypy-2A6DB2?style=for-the-badge">
  <img alt="WCAG 2.1 AA" src="https://img.shields.io/badge/WCAG_2.1-AA-047857?style=for-the-badge&labelColor=0B3D2E">
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-certs-dark.svg">
  <img alt="Credentials" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-certs-light.svg">
</picture>

<p align="center">
  <img alt="AWS Certified Solutions Architect – Associate" src="https://img.shields.io/badge/AWS_Certified-Solutions_Architect_%E2%80%93_Associate-FFAD33?style=for-the-badge&labelColor=232F3E">
  <img alt="AWS Certified Cloud Practitioner" src="https://img.shields.io/badge/AWS_Certified-Cloud_Practitioner-FFAD33?style=for-the-badge&labelColor=232F3E">
</p>
<p align="center">
  <img alt="IBM Machine Learning with Python" src="https://img.shields.io/badge/IBM-Machine_Learning_with_Python-0F62FE?style=for-the-badge&labelColor=052FAD">
  <img alt="IBM Deep Learning with Keras" src="https://img.shields.io/badge/IBM-Deep_Learning_with_Keras-D00000?style=for-the-badge&logo=keras&logoColor=white&labelColor=052FAD">
  <img alt="Flatiron School full-stack bootcamp" src="https://img.shields.io/badge/Flatiron_School-Full--Stack_Bootcamp-0277BD?style=for-the-badge&labelColor=2B2D42">
</p>

<p align="center">
  🎓 <b>MEng</b>, University of Guelph &nbsp;·&nbsp; <b>MSc and BSc</b>, KFUPM &nbsp;·&nbsp; mechanical engineering, with <b>three peer-reviewed papers</b> in fluid mechanics and heat transfer
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-analytics-dark.svg">
  <img alt="GitHub analytics" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-analytics-light.svg">
</picture>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=elprince-dev&show_icons=true&include_all_commits=true&rank_icon=github&hide=stars%2Cissues%2Ccontribs&show=prs_merged%2Cprs_merged_percentage&hide_border=true&border_radius=14&bg_color=30%2C0d1117%2C2a0f1f&title_color=f0adc3&icon_color=00d294&text_color=c9d1d9&ring_color=d4547e&custom_title=GitHub%20stats">
    <img alt="GitHub stats" height="180" src="https://github-readme-stats.vercel.app/api?username=elprince-dev&show_icons=true&include_all_commits=true&rank_icon=github&hide=stars%2Cissues%2Ccontribs&show=prs_merged%2Cprs_merged_percentage&border_radius=14&border_color=e5e7eb&bg_color=30%2Cffffff%2Cfdf0f5&title_color=a83d62&icon_color=00875a&text_color=24292f&ring_color=c13b68&custom_title=GitHub%20stats">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=elprince-dev&layout=compact&langs_count=6&hide=html%2Ccss%2Cscss%2Cmako%2Cdockerfile&hide_border=true&border_radius=14&bg_color=30%2C0d1117%2C2a0f1f&title_color=f0adc3&text_color=c9d1d9">
    <img alt="Most used languages" height="180" src="https://github-readme-stats.vercel.app/api/top-langs/?username=elprince-dev&layout=compact&langs_count=6&hide=html%2Ccss%2Cscss%2Cmako%2Cdockerfile&border_radius=14&border_color=e5e7eb&bg_color=30%2Cffffff%2Cfdf0f5&title_color=a83d62&text_color=24292f">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=elprince-dev&hide_border=true&border_radius=14&background=0D1117&stroke=30363D&ring=D4547E&fire=00D294&currStreakNum=F0ADC3&currStreakLabel=F0ADC3&sideNums=F0F0F0&sideLabels=A1A1AA&dates=8B949E">
    <img alt="Contribution streak" src="https://streak-stats.demolab.com?user=elprince-dev&border_radius=14&border=E5E7EB&background=FFFFFF&stroke=E5E7EB&ring=C13B68&fire=00A876&currStreakNum=A83D62&currStreakLabel=A83D62&sideNums=24292F&sideLabels=57606A&dates=6E7781">
  </picture>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=elprince-dev&bg_color=0d1117&color=f0adc3&title_color=f0adc3&line=d4547e&point=00d294&area=true&area_color=d4547e&hide_border=true&radius=14&custom_title=Contributions%20in%20the%20last%2031%20days">
  <img alt="Contributions in the last 31 days" src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=elprince-dev&bg_color=fff7fa&color=a83d62&title_color=a83d62&line=c13b68&point=00a876&area=true&area_color=f0adc3&hide_border=true&radius=14&custom_title=Contributions%20in%20the%20last%2031%20days" width="100%">
</picture>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://trophy.ryglcloud.net/?username=elprince-dev&theme=radical&no-frame=true&no-bg=true&column=-1&margin-w=14&rank=-C%2C-%3F">
    <img alt="GitHub trophies" src="https://trophy.ryglcloud.net/?username=elprince-dev&theme=flat&no-frame=true&no-bg=true&column=-1&margin-w=14&rank=-C%2C-%3F">
  </picture>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/output/github-contribution-grid-snake-dark.svg">
  <img alt="A snake eating my GitHub contribution graph" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/output/github-contribution-grid-snake.svg" width="100%">
</picture>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-connect-dark.svg">
  <img alt="Let's connect" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/title-connect-light.svg">
</picture>

<p align="center">
  I'm open to <b>AI engineering, backend and cloud</b> roles. Reach me on any of these:
</p>

<p align="center">
  <a href="https://elprince.net"><img alt="View my work" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-work.svg" height="62"></a>
  <a href="https://elprince.net/Resume%20-%20External.pdf"><img alt="Resume" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-resume.svg" height="62"></a>
  <a href="https://www.linkedin.com/in/elprince-dev/"><img alt="LinkedIn" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-linkedin.svg" height="62"></a>
  <a href="mailto:mohammad-elprince@proton.me"><img alt="Email" src="https://raw.githubusercontent.com/elprince-dev/elprince-dev/main/assets/button-email.svg" height="62"></a>
</p>

<p align="center">
  <i>“Verily, Allah loves that when any one of you does a job, he perfects it.”</i><br>
  <sub>Prophet Muhammad ﷺ</sub>
</p>

<img alt="" width="100%" src="https://capsule-render.vercel.app/api?type=waving&section=footer&height=120&color=0:d4547e,50:e07a9c,100:00d294">
