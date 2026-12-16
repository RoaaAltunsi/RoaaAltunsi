<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Roaa Altunsi: Full-Stack Software Engineer and Agentic AI Engineer" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://roaa-altunsi.vercel.app"><img src="https://img.shields.io/badge/Portfolio-roaa--altunsi.vercel.app-8B5CF6?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"></a>
  <a href="https://linkedin.com/in/roaa-altunsi"><img src="https://img.shields.io/badge/LinkedIn-roaa--altunsi-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:roaaaltunsi@gmail.com"><img src="https://img.shields.io/badge/Email-Say%20hello-22D3EE?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

I'm a **Software Engineer at [Spiders AI](https://spiders.ai)**, where I build an agentic SaaS platform end to end: the Next.js frontend, the APIs, the database, the authorization layer, and the AI agents that use it all. I also lead a 3-member remote team and own QA.

Computer Science graduate from King Abdulaziz University (GPA 4.98/5, First-Class Honors).

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-01-impact-dark.svg">
  <img alt="01 Impact" src="assets/h-01-impact-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="75% lower LLM cost · 12 integrations · 2+ years · GPA 4.98/5 · 1st place hackathon" src="assets/stats-light.svg" width="100%">
</picture>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-02-how-i-build-ai-agents-dark.svg">
  <img alt="02 How I build AI agents" src="assets/h-02-how-i-build-ai-agents-light.svg" width="100%">
</picture>

```mermaid
flowchart LR
    U(["User<br/>Web · WhatsApp"]) --> APP["Next.js + TypeScript<br/>Clerk · OAuth 2.0"]
    APP --> AG{{"LangGraph agent<br/>Vercel AI SDK"}}
    AG --> RT["OpenRouter<br/>routes by task & cost"]
    AG --> CTX["RAG + context engineering<br/>-75% input tokens"]
    AG --> TL["Tool calling<br/>12 integrations"]
    AG --> SB["E2B sandbox<br/>safe code execution"]
    CTX --> DB[("Convex DB<br/>PostgreSQL · Neon")]
    TL --> EXT["Gmail · Calendar · Drive · Outlook<br/>Notion · Jira · ClickUp · Slack · WhatsApp"]
    APP -. "permissions on every tool call" .-> TL
```

- **Context engineering:** I redesigned how the agent gets its context and cut LLM input tokens and cost by **75%**.
- **Model routing:** each request goes to a model that fits its complexity and cost.
- **Safe actions:** user permissions are checked before the agent runs a tool, and generated code runs in an isolated sandbox.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-03-tech-stack-dark.svg">
  <img alt="03 Tech stack" src="assets/h-03-tech-stack-light.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="170"><b>Agentic AI</b></td>
    <td>
      <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph">
      <img src="https://img.shields.io/badge/Vercel%20AI%20SDK-000000?style=flat-square&logo=vercel&logoColor=white" alt="Vercel AI SDK">
      <img src="https://img.shields.io/badge/OpenRouter-6467F2?style=flat-square" alt="OpenRouter">
      <img src="https://img.shields.io/badge/RAG-8B5CF6?style=flat-square" alt="RAG">
      <img src="https://img.shields.io/badge/Tool%20calling-8B5CF6?style=flat-square" alt="Tool calling">
      <img src="https://img.shields.io/badge/Context%20engineering-8B5CF6?style=flat-square" alt="Context engineering">
      <img src="https://img.shields.io/badge/E2B%20sandboxes-FF8800?style=flat-square" alt="E2B">
    </td>
  </tr>
  <tr>
    <td><b>Frontend</b></td>
    <td>
      <img src="https://skillicons.dev/icons?i=nextjs,react,ts,js,tailwind,redux,html,css&perline=8" alt="Next.js, React, TypeScript, JavaScript, Tailwind, Redux, HTML, CSS"><br>
      <img src="https://img.shields.io/badge/React%20Native-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React Native">
    </td>
  </tr>
  <tr>
    <td><b>Backend & data</b></td>
    <td>
      <img src="https://skillicons.dev/icons?i=laravel,php,py,postgres,mysql,redis,firebase&perline=8" alt="Laravel, PHP, Python, PostgreSQL, MySQL, Redis, Firebase"><br>
      <img src="https://img.shields.io/badge/Convex%20DB-EE342F?style=flat-square" alt="Convex DB">
      <img src="https://img.shields.io/badge/REST%20APIs-0F172A?style=flat-square" alt="REST APIs">
      <img src="https://img.shields.io/badge/RBAC-0F172A?style=flat-square" alt="RBAC">
      <img src="https://img.shields.io/badge/OAuth%202.0-0F172A?style=flat-square" alt="OAuth 2.0">
      <img src="https://img.shields.io/badge/Clerk-6C47FF?style=flat-square&logo=clerk&logoColor=white" alt="Clerk">
      <img src="https://img.shields.io/badge/Stripe%20·%20EdfaPay%20·%20Ottu-635BFF?style=flat-square&logo=stripe&logoColor=white" alt="Payment gateways">
    </td>
  </tr>
  <tr>
    <td><b>Ship & quality</b></td>
    <td>
      <img src="https://skillicons.dev/icons?i=vercel,git,github,vitest,postman,figma&perline=8" alt="Vercel, Git, GitHub, Vitest, Postman, Figma"><br>
      <img src="https://img.shields.io/badge/Jira-0052CC?style=flat-square&logo=jira&logoColor=white" alt="Jira">
      <img src="https://img.shields.io/badge/Agile%20sprints-0F172A?style=flat-square" alt="Agile">
    </td>
  </tr>
</table>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-04-featured-work-dark.svg">
  <img alt="04 Featured work" src="assets/h-04-featured-work-light.svg" width="100%">
</picture>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🪐 Orrery</h3>
      An interactive 3D solar system. Planet positions are calculated in real time from NASA/JPL orbital data using Keplerian orbital mechanics.<br><br>
      <code>React</code> <code>Three.js</code> <code>JavaScript</code><br><br>
      <a href="https://orrery-indol.vercel.app"><b>Live demo →</b></a> · <a href="https://github.com/RoaaAltunsi/orrery">Code</a>
    </td>
    <td width="50%" valign="top">
      <h3>🚗 Saiq Alber</h3>
      A volunteer transport app on Google Play that helps kidney patients get rides to hospital appointments. It has live maps, navigation, and real-time chat.<br><br>
      <code>React Native</code> <code>Redux</code> <code>Firebase</code> <code>Google Maps</code><br><br>
      <a href="https://play.google.com/store/apps/details?id=com.saiqalbir.driver"><b>Google Play →</b></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>📚 MOPlearn</h3>
      A platform for finding free and discounted courses and learning partners. I built it solo, from the Figma design to the database.<br><br>
      <code>React</code> <code>Redux Toolkit</code> <code>Laravel</code> <code>MySQL</code><br><br>
      <a href="https://github.com/RoaaAltunsi/MOPlearn"><b>Code →</b></a> · <a href="https://www.figma.com/proto/48gPIStwGQrmmykF11rV76/MOP?node-id=0-1&t=1KEeupdpYMxNOK1c-1">Figma prototype</a>
    </td>
    <td width="50%" valign="top">
      <h3>🎙️ MOED</h3>
      An AI interview simulation platform and my graduation project. I built its three AI models. It was a finalist (top 10%) in Dell's Graduation Projects Competition.<br><br>
      <code>Python</code> <code>NLP</code> <code>Transformers</code> <code>T5</code><br><br>
      <a href="https://www.youtube.com/watch?v=HS7B1TZf9N8"><b>Video demo →</b></a>
    </td>
  </tr>
</table>

<details>
  <summary><b>🏆 Awards</b></summary>
  <br>

  - **1st place:** DTEDUHACK Hackathon, Prince Sultan University (Oct 2023)
  - **Finalist, top 10%:** Dell Graduation Projects Competition, Middle East, Africa & Turkey (Aug 2024)
  - **5th place:** Eduthon Hackathon, King Khalid University (Jul 2024)
</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-05-lets-connect-dark.svg">
  <img alt="05 Let's connect" src="assets/h-05-lets-connect-light.svg" width="100%">
</picture>

I'm open to **Full-Stack**, **Frontend**, and **Agentic AI Engineer** roles: onsite in Jeddah or Riyadh, hybrid, or remote.
The best way to reach me is [LinkedIn](https://linkedin.com/in/roaa-altunsi) or [email](mailto:roaaaltunsi@gmail.com).
