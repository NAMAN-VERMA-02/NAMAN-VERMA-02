# Naman Verma
**Backend & AI infrastructure | B.Tech CS, KIET '28 | Open to internships**

I build and test tools for AI-assisted development, with a focus on reliability and failure cases.

## Selected work

- [WireCheck](https://github.com/NAMAN-VERMA-02/wirecheck) — Python static checks for repository contracts after code changes.
- [Capproof](https://github.com/NAMAN-VERMA-02/capproof) — exercises LLM spend caps against a fake provider.
- [AgentReplay](https://github.com/NAMAN-VERMA-02/agentreplay) — offline replay of LLM and MCP traffic.
- [TokenTax](https://github.com/NAMAN-VERMA-02/tokentax) — compares tokenization across Indian languages.

Open-source fixes merged in [Docling](https://github.com/docling-project/docling/pull/5462) and [AtomDB](https://github.com/theochem/AtomDB/pull/196).

[Portfolio](https://portfolio-naman-fbbb.vercel.app) | [Résumé](https://portfolio-naman-fbbb.vercel.app/Naman_Verma_CV.pdf) | [LinkedIn](https://www.linkedin.com/in/naman-verma-851545328)

<p align="center">
  <img src="assets/header.svg" alt="Naman Verma: backend engineering, AI infrastructure, security testing" width="100%">
</p>

<p align="center">
  <img src="assets/identity.svg" width="100%" alt="Build it, break it: a terminal replays results from my tools (capproof BREACHED vs HELD, mcpfuzz, agentreplay, tokentax) beside live GitHub numbers. Redrawn daily.">
</p>

<p align="center">
  <a href="https://portfolio-naman-fbbb.vercel.app"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/key-portfolio.svg"><img src="assets/key-portfolio-light.svg" width="104" alt="Portfolio"></picture></a>
  <a href="https://portfolio-naman-fbbb.vercel.app/Naman_Verma_CV.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/key-resume.svg"><img src="assets/key-resume-light.svg" width="104" alt="Résumé (PDF)"></picture></a>
  <a href="https://www.linkedin.com/in/naman-verma-851545328"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/key-linkedin.svg"><img src="assets/key-linkedin-light.svg" width="104" alt="LinkedIn"></picture></a>
  <a href="https://portfolio-naman-fbbb.vercel.app/contact"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/key-contact.svg"><img src="assets/key-contact-light.svg" width="104" alt="Contact"></picture></a>
  <br><samp>open to internships</samp>
</p>

<p align="center"><a href="https://github.com/NAMAN-VERMA-02"><img src="assets/badge.svg" width="260" alt="GitHub @naman-verma-02"></a></p>

I build tools that check whether systems hold up when things go wrong: LLM spend caps under concurrency, AI agents after a code change, MCP servers against path traversal and shell injection. Each project says what it has verified and what it hasn't yet.

Upstream fixes merged into IBM's [docling](https://github.com/docling-project/docling/pull/5462) and theochem's [AtomDB](https://github.com/theochem/AtomDB/pulls?q=is%3Apr+author%3ANAMAN-VERMA-02+is%3Amerged), with more open in grid, iodata, gbasis and scancode-toolkit. B.Tech CS at KIET, Ghaziabad, class of 2028.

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
⏳ Passive scans of 5 reference servers: most findings were the scanner's own mistakes, no server bug confirmed; no active scan yet
</td>
<td width="50%" valign="top">
<a href="https://naman-verma-02.github.io/tokentax/"><img src="https://raw.githubusercontent.com/NAMAN-VERMA-02/tokentax/main/docs/img/hero.png" alt="tokentax: one sentence drawn as one dot per token, 13 in English and 215 in Odia on GPT-4's tokenizer"></a>

**[tokentax](https://github.com/NAMAN-VERMA-02/tokentax)** · Python · [live](https://naman-verma-02.github.io/tokentax/)<br>
How many more tokens does an Indian language cost than English? 15 languages, 10 real tokenizers, 1,012 human-translated FLORES-200 sentences each.

✅ GPT-4o's tokenizer cut Hindi from 4.76× to 1.57× English; Odia still costs up to 12.9×<br>
⏳ Counts tokens only, not real API bills
</td>
</tr>
</table>

<sub>Every number on these cards comes from a real run of the tool's one-minute demo.</sub>

### Open source

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/oss.svg"><img src="assets/oss-light.svg" width="100%" alt="My pull requests to other projects: merged by maintainers and waiting for review. Redrawn every day from GitHub."></picture>

<details>
<summary>Links to each pull request <sub>(rebuilt daily; closed PRs and PRs I merged myself are left out)</sub></summary>

<!--PRS:START-->
**Merged by the project's maintainers**

- **[anmolsah/firstissue.dev](https://github.com/anmolsah/firstissue.dev)** [#58](https://github.com/anmolsah/firstissue.dev/pull/58) Add WireCheck to community projects <sub>· merged 2026-12-20</sub>
- **[theochem/PyCI](https://github.com/theochem/PyCI)** [#116](https://github.com/theochem/PyCI/pull/116) Fix the FullCI to GenCI wavefunction conversion <sub>· merged 2026-12-17</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#196](https://github.com/theochem/AtomDB/pull/196) Reject non-integer element numbers in the periodic helpers <sub>· merged 2026-12-17</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#192](https://github.com/theochem/AtomDB/pull/192) Pass remotepath to the wildcard load in make_promolecule <sub>· merged 2026-12-14</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#188](https://github.com/theochem/AtomDB/pull/188) Sum the spin numbers of the atoms in Promolecule.nspin <sub>· merged 2026-12-14</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#189](https://github.com/theochem/AtomDB/pull/189) Leave bare nuclei out of Promolecule ip, mu and eta <sub>· merged 2026-12-14</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#190](https://github.com/theochem/AtomDB/pull/190) Skip species without an energy when building a promolecule by linprog <sub>· merged 2026-12-14</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#191](https://github.com/theochem/AtomDB/pull/191) Refuse charges and mults that do not give one entry per atom <sub>· merged 2026-12-14</sub>
- **[Sagargupta16/awesome-mcp-servers](https://github.com/Sagargupta16/awesome-mcp-servers)** [#866](https://github.com/Sagargupta16/awesome-mcp-servers/pull/866) Add mcpfuzz to Security <sub>· merged 2026-12-10</sub>
- **[Sagargupta16/awesome-mcp-servers](https://github.com/Sagargupta16/awesome-mcp-servers)** [#867](https://github.com/Sagargupta16/awesome-mcp-servers/pull/867) Add agentreplay to Testing & QA <sub>· merged 2026-12-09</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#183](https://github.com/theochem/AtomDB/pull/183) Fix the total radial density derivatives in the hci dataset script <sub>· merged 2026-12-09</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#182](https://github.com/theochem/AtomDB/pull/182) Treat integer-valued float charges as integers in make_promolecule <sub>· merged 2026-12-08</sub>
- **[Gauravkkaushal/Browser-s-Agent](https://github.com/Gauravkkaushal/Browser-s-Agent)** [#21](https://github.com/Gauravkkaushal/Browser-s-Agent/pull/21) Add on-device image redaction, face/QR masking and send guardrails <sub>· merged 2026-12-03</sub>
- **[docling-project/docling](https://github.com/docling-project/docling)** [#5462](https://github.com/docling-project/docling/pull/5462) Drop malformed link targets instead of turning them into broken paths <sub>· merged 2026-11-24</sub>
- **[mansiverma897993/Roof](https://github.com/mansiverma897993/Roof)** [#1](https://github.com/mansiverma897993/Roof/pull/1) Security hardening: streaming uploads, sign-in lockout, quotas, account controls <sub>· merged 2026-11-19</sub>
- **[HarshDubey23/SELLABLE](https://github.com/HarshDubey23/SELLABLE)** [#22](https://github.com/HarshDubey23/SELLABLE/pull/22) LlamaIndex example, audit log + config --client CLI, Zed/Cline/Continue docs <sub>· merged 2026-11-12</sub>

**Waiting for review**

- **[up-for-grabs/up-for-grabs.net](https://github.com/up-for-grabs/up-for-grabs.net)** [#6738](https://github.com/up-for-grabs/up-for-grabs.net/pull/6738) List WireCheck <sub>· opened 2026-12-19</sub>
- **[theochem/ModelHamiltonian](https://github.com/theochem/ModelHamiltonian)** [#208](https://github.com/theochem/ModelHamiltonian/pull/208) Give both atoms of a bond their default on-site parameter <sub>· opened 2026-12-18</sub>
- **[theochem/PyCI](https://github.com/theochem/PyCI)** [#120](https://github.com/theochem/PyCI/pull/120) Pass qmax to the odometer functions in add_cost <sub>· opened 2026-12-18</sub>
- **[theochem/PyCI](https://github.com/theochem/PyCI)** [#119](https://github.com/theochem/PyCI/pull/119) Use the real maximum seniority in add_seniorities <sub>· opened 2026-12-18</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#202](https://github.com/theochem/AtomDB/pull/202) Store MO densities as the orbital densities of the gaussian dataset <sub>· opened 2026-12-18</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#200](https://github.com/theochem/AtomDB/pull/200) Keep the sign of the magnetization density when log=True <sub>· opened 2026-12-18</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#198](https://github.com/theochem/AtomDB/pull/198) Look up default multiplicities per atom in make_promolecule <sub>· opened 2026-12-18</sub>
- **[theochem/gbasis](https://github.com/theochem/gbasis)** [#294](https://github.com/theochem/gbasis/pull/294) Check the density matrix against transform in electrostatic_potential <sub>· opened 2026-12-17</sub>
- **[theochem/AtomDB](https://github.com/theochem/AtomDB)** [#193](https://github.com/theochem/AtomDB/pull/193) Add the multiplicities of the lanthanide cations missing from NIST <sub>· opened 2026-12-14</sub>
- **[theochem/gbasis](https://github.com/theochem/gbasis)** [#286](https://github.com/theochem/gbasis/pull/286) Parse basis files whose first line is not a comment <sub>· opened 2026-12-11</sub>
- **[theochem/grid](https://github.com/theochem/grid)** [#372](https://github.com/theochem/grid/pull/372) Raise a clear error when ExpSinh points overflow <sub>· opened 2026-12-11</sub>
- **[theochem/grid](https://github.com/theochem/grid)** [#371](https://github.com/theochem/grid/pull/371) Compute LogExpSinh points and weights without overflow <sub>· opened 2026-12-11</sub>
- **[theochem/iodata](https://github.com/theochem/iodata)** [#456](https://github.com/theochem/iodata/pull/456) Load pure H shells written by the Molekel dumper <sub>· opened 2026-12-11</sub>
- **[aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit)** [#5612](https://github.com/aboutcode-org/scancode-toolkit/pull/5612) Detect copyrights with "YEAR to present" year ranges <sub>· opened 2026-12-10</sub>
- **[aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit)** [#5611](https://github.com/aboutcode-org/scancode-toolkit/pull/5611) Detect "The PNG Reference Library Authors" as a copyright holder <sub>· opened 2026-12-10</sub>
- **[aboutcode-org/scancode-toolkit](https://github.com/aboutcode-org/scancode-toolkit)** [#5610](https://github.com/aboutcode-org/scancode-toolkit/pull/5610) Detect holder in "Copyright (c) OASIS Open 2016" #5609 <sub>· opened 2026-12-10</sub>
- **[theochem/grid](https://github.com/theochem/grid)** [#367](https://github.com/theochem/grid/pull/367) Fix the interpolated gradient on the z-axis through an AtomGrid center <sub>· opened 2026-12-08</sub>
- **[docling-project/docling-jobkit](https://github.com/docling-project/docling-jobkit)** [#302](https://github.com/docling-project/docling-jobkit/pull/302) Report document counters in task processing_meta <sub>· opened 2026-12-08</sub>
- **[theochem/iodata](https://github.com/theochem/iodata)** [#447](https://github.com/theochem/iodata/pull/447) Use the WFN conventions for the decontracted basis in WFN and WFX dumps <sub>· opened 2026-11-30</sub>
- **[docling-project/docling-jobkit](https://github.com/docling-project/docling-jobkit)** [#293](https://github.com/docling-project/docling-jobkit/pull/293) Render worksheet names as headings in Markdown export <sub>· opened 2026-11-25</sub>
<!--PRS:END-->

</details>

Bug report: my proxy-level reproduction of a session-budget bypass in [BerriAI/litellm #34732](https://github.com/BerriAI/litellm/issues/34732#issuecomment-7824202386) (30 parallel calls went 3x over a session cap) was credited by a maintainer, who then confirmed the bug on main.

### More work

<p align="center">
  <a href="https://github.com/NAMAN-VERMA-02/tabletap"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-tabletap.svg"><img src="assets/tile-tabletap-light.svg" width="49%" alt="TableTap: QR restaurant ordering with a real-time kitchen display. Solo, 51 tests in CI, live demo."></picture></a>
  <a href="https://github.com/NAMAN-VERMA-02/scamcheck"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-scamcheck.svg"><img src="assets/tile-scamcheck-light.svg" width="49%" alt="ScamCheck: English and Hinglish scam detection research. Synthetic data only; the rule engine fell from 9/12 to 4/16 on another author's messages."></picture></a>
  <a href="https://github.com/NAMAN-VERMA-02/setu"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-setu.svg"><img src="assets/tile-setu-light.svg" width="49%" alt="SETU: federated, privacy-preserving alumni network. Hackathon team of 6; I committed the college node and the privacy probe."></picture></a>
  <a href="https://github.com/Gauravkkaushal/Browser-s-Agent"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-netrashield.svg"><img src="assets/tile-netrashield-light.svg" width="49%" alt="NetraShield: privacy-preserving browser agent for SIH problem 26171. Team member; my PR #21 with on-device redaction was merged."></picture></a>
  <a href="https://github.com/HarshDubey23/SELLABLE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-sellable.svg"><img src="assets/tile-sellable-light.svg" width="49%" alt="SELLABLE: security gateway and MCP server for AI commerce. Team member; my PR #22 was merged."></picture></a>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/tile-toolbox.svg"><img src="assets/tile-toolbox-light.svg" width="49%" alt="Toolbox: Go, Python, TypeScript, Node.js, FastAPI, React, Next.js, MongoDB, Postgres, Supabase, Docker, GitHub Actions."></picture>
</p>

<sub>Live: [TableTap](https://tabletap-blush-phi.vercel.app) · [SETU](https://setu-live-five.vercel.app) · [tokentax](https://naman-verma-02.github.io/tokentax/). My copies of SELLABLE, Browser-s-Agent and Roof are forks used to send PRs; those projects belong to their teams.</sub>

### At a glance

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://naman-contrib.vercel.app/api/contrib?theme=dark">
  <source media="(prefers-color-scheme: light)" srcset="https://naman-contrib.vercel.app/api/contrib?theme=light">
  <img src="assets/contrib-skyline-light.svg" width="100%" alt="My contribution year, drawn one of three ways at random on each visit: a city skyline with one tower per day, an orbit dial with one spoke per day, or a heart monitor with one beat per week. Redrawn daily from the GitHub API.">
</picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/contrib-shooter-dark.svg"><img src="assets/contrib-shooter-light.svg" width="100%" alt="Signal run: a small ship flies under my real contribution grid for the last year and shoots each week that has contributions. Redrawn daily from the GitHub API."></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/achievements.svg"><img src="assets/achievements-light.svg" width="100%" alt="Achievements: Smart India Hackathon KIET round cleared twice; CodeX 3.0, built Abhed and demoed on the main stage; InnTech, selected at department level; JLPT N5; Infosys Springboard certificates in NoSQL and Spring 5; event volunteer."></picture>

### How I work

- Reproducible results over unsupported claims.
- Explicit limitations over inflated metrics.
- Tests that try to break the system, not just the happy path.
- Clear ownership: I say which parts of a team project are mine.

<p align="center">
  <img src="assets/crew.svg" alt="Three original robot mascots: building, testing, breaking things on purpose" width="70%">
</p>
