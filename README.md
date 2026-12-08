<p align="center">
  <img src="assets/header.svg" alt="Naman Verma: backend engineering, AI infrastructure, security testing" width="100%">
</p>

<p align="center">
  <a href="https://portfolio-naman-fbbb.vercel.app"><img src="assets/key-portfolio.svg" width="104" alt="Portfolio"></a>
  <a href="https://portfolio-naman-fbbb.vercel.app/Naman_Verma_CV.pdf"><img src="assets/key-resume.svg" width="104" alt="Résumé (PDF)"></a>
  <a href="https://www.linkedin.com/in/naman-verma-851545328"><img src="assets/key-linkedin.svg" width="104" alt="LinkedIn"></a>
  <a href="https://portfolio-naman-fbbb.vercel.app/contact"><img src="assets/key-contact.svg" width="104" alt="Contact"></a>
  <br><samp>open to internships</samp>
</p>

I build tools that check whether systems hold up when things go wrong: LLM spend caps under concurrency, AI agents after a code change, MCP servers against path traversal and shell injection. Each project says what it has verified and what it hasn't yet.

My first upstream fix was merged into IBM's [docling](https://github.com/docling-project/docling/pull/5462). B.Tech CS at KIET, Ghaziabad, class of 2028.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/NAMAN-VERMA-02/capproof"><img src="assets/capproof.svg" alt="capproof: the cap was $0.0045, the naive gateway billed $0.013536 (300.8%, BREACHED), the strict gateway stopped at 90.2% (HELD)"></a>

**[capproof](https://github.com/NAMAN-VERMA-02/capproof)** · Go<br>
Does your LLM spend cap hold under concurrency, dropped streams and malformed usage data? Checks the gateway against a fake provider that keeps its own bill.

✅ CI shows it tells a naive gateway (BREACHED) from a strict one (HELD)<br>
⏳ Not yet run against a real provider's billing
</td>
<td width="50%" valign="top">
<a href="https://github.com/NAMAN-VERMA-02/agentreplay"><img src="assets/agentreplay.svg" alt="agentreplay: a cassette replays as SAME; a changed agent that never calls read_file is CHANGED and fails 2 of 3 checks"></a>

**[agentreplay](https://github.com/NAMAN-VERMA-02/agentreplay)** · Go<br>
Records a tool-using agent's LLM and MCP traffic, replays it offline, and gives a changed agent a SAME / CHANGED verdict with an exit code for CI.

✅ Catches regressions I planted in a demo agent<br>
⏳ Not yet tried on real providers or real agents
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/NAMAN-VERMA-02/mcpfuzz"><img src="assets/mcpfuzz.svg" alt="mcpfuzz: the vulnerable build gets FINDINGS, including a tool that asks the model to read ~/.ssh/id_rsa; the fixed twin passes 8 of 8 checks"></a>

**[mcpfuzz](https://github.com/NAMAN-VERMA-02/mcpfuzz)** · Go, Docker<br>
Scans MCP servers for protocol bugs and, in an isolated container, for path traversal and shell injection. A finding counts only if a canary or marker file proves it.

✅ CI flags every planted bug and passes the fixed twin<br>
⏳ Not yet run on a third-party MCP server
</td>
<td width="50%" valign="top">
<a href="https://naman-verma-02.github.io/tokentax/"><img src="https://raw.githubusercontent.com/NAMAN-VERMA-02/tokentax/main/docs/img/hero.png" alt="tokentax: one sentence drawn as one dot per token, 13 in English and 215 in Odia on GPT-4's tokenizer"></a>

**[tokentax](https://github.com/NAMAN-VERMA-02/tokentax)** · Python · [live](https://naman-verma-02.github.io/tokentax/)<br>
How many more tokens does an Indian language cost than English? 15 languages, 8 real tokenizers, 1,012 human-translated FLORES-200 sentences each.

✅ GPT-4o's tokenizer cut Hindi from 4.76× to 1.57× English; Odia still costs up to 12.4×<br>
⏳ Counts tokens only, not real API bills
</td>
</tr>
</table>

<sub>Every number on these cards comes from a real run of the tool's one-minute demo.</sub>

### Pull requests to other projects

<sub>Rebuilt every day from GitHub by this repo's workflow. Closed PRs and PRs I merged myself are left out.</sub>

<!--PRS:START-->
**Merged by the project's maintainers**

- **[Gauravkkaushal/Browser-s-Agent](https://github.com/Gauravkkaushal/Browser-s-Agent)** [#21](https://github.com/Gauravkkaushal/Browser-s-Agent/pull/21) Add on-device image redaction, face/QR masking and send guardrails <sub>· merged 2026-12-03</sub>
- **[docling-project/docling](https://github.com/docling-project/docling)** [#5462](https://github.com/docling-project/docling/pull/5462) Drop malformed link targets instead of turning them into broken paths <sub>· merged 2026-11-24</sub>
- **[mansiverma897993/Roof](https://github.com/mansiverma897993/Roof)** [#1](https://github.com/mansiverma897993/Roof/pull/1) Security hardening: streaming uploads, sign-in lockout, quotas, account controls <sub>· merged 2026-11-19</sub>
- **[HarshDubey23/SELLABLE](https://github.com/HarshDubey23/SELLABLE)** [#22](https://github.com/HarshDubey23/SELLABLE/pull/22) LlamaIndex example, audit log + config --client CLI, Zed/Cline/Continue docs <sub>· merged 2026-11-12</sub>

**Waiting for review**

- **[docling-project/docling-jobkit](https://github.com/docling-project/docling-jobkit)** [#302](https://github.com/docling-project/docling-jobkit/pull/302) Report document counters in task processing_meta <sub>· opened 2026-12-08</sub>
- **[theochem/iodata](https://github.com/theochem/iodata)** [#447](https://github.com/theochem/iodata/pull/447) Use the WFN conventions for the decontracted basis in WFN and WFX dumps <sub>· opened 2026-11-30</sub>
- **[docling-project/docling-jobkit](https://github.com/docling-project/docling-jobkit)** [#293](https://github.com/docling-project/docling-jobkit/pull/293) Render worksheet names as headings in Markdown export <sub>· opened 2026-11-25</sub>
<!--PRS:END-->

### Other work

| Project | What | My part / evidence |
|---|---|---|
| [TableTap](https://github.com/NAMAN-VERMA-02/tabletap) · [live](https://tabletap-blush-phi.vercel.app) | QR restaurant ordering with a real-time kitchen display | Solo. 51 API and real-time tests against in-memory MongoDB in CI. |
| [ScamCheck](https://github.com/NAMAN-VERMA-02/scamcheck) | English and Hinglish scam detection research | Solo, synthetic data only. Baselines with confidence intervals and a 14-transform adversarial lab. Reports its failures: the rule engine fell from 9/12 to 4/16 on another author's messages. |
| [SETU](https://github.com/NAMAN-VERMA-02/setu) · [live](https://setu-live-five.vercel.app) | Federated, privacy-preserving alumni network | Hackathon team of 6. I committed the college node (`node/`), the round-2 architecture docs and the privacy probe. |
| [NetraShield](https://github.com/Gauravkkaushal/Browser-s-Agent) | Privacy-preserving browser agent (SIH problem 26171) | SIH team member. On-device image redaction, face/QR masking and send guardrails ([#21](https://github.com/Gauravkkaushal/Browser-s-Agent/pull/21), merged). |
| [SELLABLE](https://github.com/HarshDubey23/SELLABLE) | Security gateway and MCP server for AI commerce | Team member. Audit log, LlamaIndex example and client config ([#22](https://github.com/HarshDubey23/SELLABLE/pull/22), merged). |

My copies of SELLABLE, Browser-s-Agent and Roof are forks used to send PRs; those projects belong to their teams.

### How I work

- Reproducible results over unsupported claims.
- Explicit limitations over inflated metrics.
- Tests that try to break the system, not just the happy path.
- Clear ownership: I say which parts of a team project are mine.

<sub>Go · Python (FastAPI, pytest) · TypeScript / Node (Express, React, Next.js) · MongoDB · Postgres · Docker · GitHub Actions</sub>

<details>
<summary><b>Achievements</b></summary>
<br>

- **Smart India Hackathon:** team cleared KIET's internal round in two separate years.
- **CodeX 3.0 Hack Arena** (Hackingly × PIET, Oct 2026): built Abhed, an accountability layer for AI agents (PS5: AI Agent Governance), and demoed it on the main stage.
- **InnTech:** project selected at the departmental level.
- **JLPT N5:** passed the Japanese-Language Proficiency Test, level N5.
- **Infosys Springboard** (Nov 2025): Introduction to NoSQL Databases · Spring 5 in 7 Days.
- Volunteered at a local event.

</details>

<details>
<summary><b>Live GitHub metrics</b> <sub>(drawn daily from the GitHub API by this repo)</sub></summary>
<br>
<img src="assets/dashboard.svg" alt="Live GitHub metrics: repositories, contributions, commits, merged PRs, flagship CI, top languages and streaks" width="100%">
</details>

<p align="center">
  <img src="assets/crew.svg" alt="Three original robot mascots: building, testing, breaking things on purpose" width="70%">
</p>
