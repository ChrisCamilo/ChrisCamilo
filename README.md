<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:2D1B69,50:B721FF,100:21D4FD&height=220&section=header&text=Christian%20Camilo&fontSize=55&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=QA%20Automation%20Engineer%20%7C%20SDET&descAlignY=58&descSize=20" alt="header banner"/>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&duration=3000&pause=1000&color=FF1493&center=true&vCenter=true&width=600&lines=A+green+test+only+proves+what+it+checks;Testing+beyond+the+happy+path;BDD+first%2C+Gherkin+always;Powered+by+coffee+and+synthwave" alt="typing banner"/>
</p>

Hi, I'm Christian 👋

I'm a QA engineer who builds the tooling. I spent nearly five years testing web, API and mobile products, and before that I was a full-stack developer, so I read the code before I trust the screen. I live in Rio Claro, Brazil, and I'm open to remote QA Automation / SDET roles.

## What I'm building right now

<p align="center">
  <a href="https://chriscamilo.github.io/apc-universal-repair/">
    <img src="https://chriscamilo.github.io/apc-universal-repair/banner.jpg" alt="APC Universal Repair" width="600"/>
  </a>
</p>

For five years Selenium was my tool on every project, and I never got to use Playwright at work. So I found a way to learn it for real: building an auto parts inventory and vehicle catalog for my dad's store.

**[APC Universal Repair](https://github.com/ChrisCamilo/apc-universal-repair)** runs as a Windows desktop app, an Android app that pairs with it over Wi-Fi and works offline, and a web app, in Portuguese and English. I treat it like a product with a QA team of one:

- **2,000+** unit, component, screenshot and mobile tests, plus Playwright E2E on web and desktop and Detox on Android.
- The automated tests caught **7 real bugs, 5 of them accessibility issues** found by axe.
- One locator file per area of the app, reused by every test. A screen changes, one file changes.
- CI takes about **6.5 minutes** per pull request, and a test that passes only on a retry fails the build.

👉 [Interactive demo](https://chriscamilo.github.io/apc-universal-repair/demo/) · [Source code](https://github.com/ChrisCamilo/apc-universal-repair)

## How I think about testing

- **A green test only proves what it checks.** I validate the whole record, not just the field the UI shows.
- **A failing test gets fixed, never weakened.** If the app is wrong, the test stays red and the bug gets reported.
- **When a test passes on rerun, I investigate.** Flaky is a symptom, not a personality.
- **The happy path is where testing starts.** Boundary values, equivalence partitioning, decision tables, state transitions and negative cases come next.
- **BDD first.** Gherkin scenarios describe the behavior, then become the tests. I like being in refinement too, reviewing acceptance criteria before any code exists.
- **Automation is for the whole team.** If only QA can read or run it, it's not done yet.

## A few stories from the field

<details>
<summary><b>🚀 "Can a QA run this for me?"</b> → developers validating their own tickets</summary>
<br>

On my last project, validating a ticket meant messaging one of three QAs and waiting 10 to 30 minutes, sometimes until the next day. I built a GitLab CI/CD pipeline that takes Jira ticket IDs, triggers the run on AWS EC2 through Systems Manager and runs only the linked scenarios, using Xray keys as Gherkin tags. Logs stream back and results land in Jira.

The wait became just the test's run time. All 8 developers and DevOps engineers who validated tickets started using it, and the QAs stopped being interrupted.
</details>

<details>
<summary><b>⏱️ A 5–10 minute workflow with a 1.5 minute SLA</b></summary>
<br>

I used our C# test framework to trace each run end to end while pulling per-Lambda durations from CloudWatch, running batteries of tests to separate real bottlenecks from cold starts. Working with the developers and retesting each fix, the main workflow went from 5–10 minutes to about 1.5.
</details>

<details>
<summary><b>🎲 From 40–50 flaky tests to 10–15</b></summary>
<br>

Two root causes: race conditions in our framework, and tests calling an endpoint while the workflow was "in progress" but before the data reached the right Lambda. I fixed the synchronization and made the tests wait for that exact state, and opened tickets for the system side too.
</details>

<details>
<summary><b>🔓 The API that accepted anything</b></summary>
<br>

Through exploratory testing and reading the code, I found about 5 services with no server-side schema validation: extra fields, test JSON and SQL injection strings were saved as is. The first answer was "a normal user would never do that", so I showed the risk with evidence. All of them were fixed, and I added negative tests so they stay fixed.
</details>

## How I work with AI

I use Claude Code every day with a spec-driven workflow: I write the spec, it breaks the work into tasks, writes the code and tests, and opens pull requests that I review before merging. I keep the testing rules in Claude skills and `CLAUDE.md`, so the agent follows the same standards I do.

I never trust the summary. Once, tests got slow and flaky and the agent "fixed" them by raising the timeouts. CI went green, but the root cause was still there. The Trace Viewer showed the real problem, we fixed it at the root, and that rule now lives in the project's instructions.

## Toolbox

<p>
  <img src="https://img.shields.io/badge/C%23%20%2F%20.NET-2D1B69?style=for-the-badge&logo=dotnet&logoColor=B721FF" alt="C# / .NET"/>
  <img src="https://img.shields.io/badge/Python-2D1B69?style=for-the-badge&logo=python&logoColor=21D4FD" alt="Python"/>
  <img src="https://img.shields.io/badge/JavaScript-2D1B69?style=for-the-badge&logo=javascript&logoColor=FFE81A" alt="JavaScript"/>
  <img src="https://img.shields.io/badge/SQL-2D1B69?style=for-the-badge&logo=mysql&logoColor=21D4FD" alt="SQL"/>
  <img src="https://img.shields.io/badge/Selenium-2D1B69?style=for-the-badge&logo=selenium&logoColor=21D4FD" alt="Selenium"/>
  <img src="https://img.shields.io/badge/SpecFlow%20%2F%20Gherkin-2D1B69?style=for-the-badge&logo=cucumber&logoColor=23D96C" alt="SpecFlow / Gherkin"/>
  <img src="https://img.shields.io/badge/Robot%20Framework-2D1B69?style=for-the-badge&logo=robotframework&logoColor=B721FF" alt="Robot Framework"/>
  <img src="https://img.shields.io/badge/Appium-2D1B69?style=for-the-badge&logo=appium&logoColor=FF1493" alt="Appium"/>
  <img src="https://img.shields.io/badge/Postman-2D1B69?style=for-the-badge&logo=postman&logoColor=FF6C37" alt="Postman"/>
  <img src="https://img.shields.io/badge/AWS-2D1B69?style=for-the-badge&logo=amazonaws&logoColor=FF9900" alt="AWS"/>
  <img src="https://img.shields.io/badge/GitLab%20CI%2FCD-2D1B69?style=for-the-badge&logo=gitlab&logoColor=FC6D26" alt="GitLab CI/CD"/>
  <img src="https://img.shields.io/badge/Jenkins-2D1B69?style=for-the-badge&logo=jenkins&logoColor=21D4FD" alt="Jenkins"/>
  <img src="https://img.shields.io/badge/Jira%20%2F%20Xray-2D1B69?style=for-the-badge&logo=jira&logoColor=21D4FD" alt="Jira / Xray"/>
</p>

**In my personal project:**

<p>
  <img src="https://img.shields.io/badge/Playwright-2D1B69?style=for-the-badge&logo=playwright&logoColor=FF1493" alt="Playwright"/>
  <img src="https://img.shields.io/badge/TypeScript-2D1B69?style=for-the-badge&logo=typescript&logoColor=21D4FD" alt="TypeScript"/>
  <img src="https://img.shields.io/badge/React-2D1B69?style=for-the-badge&logo=react&logoColor=21D4FD" alt="React"/>
  <img src="https://img.shields.io/badge/Electron-2D1B69?style=for-the-badge&logo=electron&logoColor=21D4FD" alt="Electron"/>
  <img src="https://img.shields.io/badge/Claude%20Code-2D1B69?style=for-the-badge&logo=anthropic&logoColor=FF9900" alt="Claude Code"/>
</p>

<details>
<summary><b>📚 What I've been studying</b></summary>
<br>

I took 19 AI courses in 2026, mostly to get better at guiding agents and writing the rules they follow.

<p>
  <a href="https://www.coursera.org/account/accomplishments/badge/yoZoU9jSR8SGaFPY0hfESQ">
    <img src="https://coursera-badge-assets.s3.amazonaws.com/preview/9c15479b056d43b7ae97549b8f46a574.png" alt="Gen AI Training Path – Foundational" width="120"/>
  </a>
  <a href="https://www.coursera.org/account/accomplishments/badge/uBZ53Aj7RCmWedwI-4QpZA">
    <img src="https://coursera-badge-assets.s3.amazonaws.com/preview/82231859aae342d78bbe74478c3f77b8.png" alt="Gen AI Training Path – Technical" width="120"/>
  </a>
  <a href="https://www.coursera.org/account/accomplishments/badge/zQDfqA-9RMaA36gPvTTGtA">
    <img src="https://coursera-badge-assets.s3.amazonaws.com/preview/dd85d4a47aca469aa8d003080b851ed9.png" alt="Gen AI Training Path – Agentic Track" width="120"/>
  </a>
</p>

- **Anthropic:** Claude Code in Action · Claude Code 101 · Claude 101 · Model Context Protocol (intro and advanced) · Agent Skills · Subagents · Claude Cowork · AI Fluency
- **IBM:** Agentic AI with LangGraph, CrewAI, AutoGen and BeeAI · Agentic AI with LangChain and LangGraph · AI Agents with RAG and LangChain · Prompt Engineering Basics
- **DeepLearning.AI:** Generative AI with LLMs (with AWS) · Generative AI for Everyone · Generative AI for Software Development · Team Software Engineering with AI · AI-Powered Software and System Design
- **Vanderbilt:** Advanced Prompt Engineering
- **Testing (Udemy):** Playwright JS/TS Automation · Postman API Testing
- **Fundação Bradesco:** Information Security · LGPD
</details>

## A bit more about me

- 🎓 Computer Science at UNESP, where I graduated as the top student of the Class of 2022.
- 🧑‍💻 In college I led three Scrum squads at Info Jr., our junior enterprise, coding with the team and reviewing their code. That's where my developer's view of quality comes from.
- 🏆 On my last project I became the person who knew the business rules, which earned me an Encora Certificate of Recognition in 2025.
- 🇧🇷 Portuguese is my first language, and I've worked in English with US clients every day since 2021 ([Voxy English Certificate](https://app.voxy.com/certificates/proficiency-test/61672df819a26603e7345dc3/)).
- ✝️ I'm a Christian, and I try to carry that into how I work and treat people.

Full work history is on [LinkedIn](https://www.linkedin.com/in/christian-camilo-2000rc). If you want to talk about testing, flaky tests or AI agents, that's the best place to find me.

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:21D4FD,50:B721FF,100:2D1B69&height=100&section=footer" alt="footer banner"/>
</p>
