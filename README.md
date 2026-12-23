<a href="https://portfolio-naman-fbbb.vercel.app"><img src="assets/house-day.webp" width="100%" alt="A small 3D house with NAMAN VERMA on the roof. In each of its four rooms the same robot is put to the test: a coin jar fills past its limit (capproof), a boxing glove punches a server (mcpfuzz), a ghost copy repeats a run and slips (agentreplay), and a wrong line of code lights up (wirecheck)."></a>

**I build tools that check whether AI agents hold up when things go wrong.** Four rooms, four ways an agent can let you down.

<table>
<tr>
<td width="50%" valign="top"><a href="https://github.com/NAMAN-VERMA-02/capproof"><img src="assets/room-capproof.webp" width="100%" alt="capproof: coins keep falling into a jar after it passes its red limit line, and the robot throws up its arms"></a><br><b>It spends more than you allowed.</b><br><a href="https://github.com/NAMAN-VERMA-02/capproof">capproof</a> breaks LLM gateways on purpose and keeps its own bill. In its test, LiteLLM 1.115.0 let $0.0135 through a $0.0045 session cap.</td>
<td width="50%" valign="top"><a href="https://github.com/NAMAN-VERMA-02/mcpfuzz"><img src="assets/room-mcpfuzz.webp" width="100%" alt="mcpfuzz: a boxing glove on a spring punches a server rack while the robot holds its head"></a><br><b>Its tools get turned against it.</b><br><a href="https://github.com/NAMAN-VERMA-02/mcpfuzz">mcpfuzz</a> attacks MCP servers inside a container. A hole counts only with proof: the secret it planted comes back, or its command ran.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/NAMAN-VERMA-02/agentreplay"><img src="assets/room-agentreplay.webp" width="100%" alt="agentreplay: a robot and its see-through copy repeat the same moves in front of a tape recorder until the copy slips"></a><br><b>It quietly starts behaving differently.</b><br><a href="https://github.com/NAMAN-VERMA-02/agentreplay">agentreplay</a> records a run once, replays it offline, and fails CI when the tools or arguments change. Tested with the real Claude Code CLI.</td>
<td width="50%" valign="top"><a href="https://github.com/NAMAN-VERMA-02/wirecheck"><img src="assets/room-wirecheck.webp" width="100%" alt="wirecheck: the robot types code on a big screen until one line turns red and is marked wrong"></a><br><b>It says "done" when it is not.</b><br><a href="https://github.com/NAMAN-VERMA-02/wirecheck">wirecheck</a> compares the change with the whole repo: made-up methods, broken callers, tests that never ran. It flagged 14 of 448 agent pull requests.</td>
</tr>
</table>

Try two of them now. No API key:

```bash
pip install wirecheck && wirecheck demo
go run github.com/NAMAN-VERMA-02/capproof/cmd/capproof@latest demo
```

### Checked by other people

<table>
<tr><td width="22%" valign="top"><b>LiteLLM</b></td><td valign="top">A collaborator ran capproof on their code and confirmed two budget bugs, <a href="https://github.com/BerriAI/litellm/issues/50124#issuecomment-7848021789">50124</a> and <a href="https://github.com/BerriAI/litellm/issues/50125#issuecomment-7848022945">50125</a>: <i>"Thanks for building a harness for this, it made the check straightforward."</i></td></tr>
<tr><td width="22%" valign="top"><b>AtomDB, PyCI, docling</b></td><td valign="top">10 bug fixes merged by their maintainers: 8 in <a href="https://github.com/theochem/AtomDB/pulls?q=is%3Apr+author%3ANAMAN-VERMA-02+is%3Amerged">AtomDB</a>, 1 in <a href="https://github.com/theochem/PyCI/pull/116">PyCI</a>, 1 in <a href="https://github.com/docling-project/docling/pull/5462">docling</a>.</td></tr>
<tr><td width="22%" valign="top"><b>wirecheck</b></td><td valign="top">Four outside contributors sent five pull requests. All five are in <a href="https://github.com/NAMAN-VERMA-02/wirecheck/releases/tag/v0.2.0">0.2.0</a>.</td></tr>
</table>

**Also built:** [TableTap](https://github.com/NAMAN-VERMA-02/tabletap), QR ordering with a live kitchen screen ([demo](https://tabletap-blush-phi.vercel.app)), and [tokentax](https://naman-verma-02.github.io/tokentax/), which measures what Indian languages cost in tokens. Hinglish typed by people takes 1.36x the tokens of English on GPT-4o.

**Stack:** Go, Python, TypeScript, React, Node.js, MongoDB, PostgreSQL, Docker, GitHub Actions.

Third-year CS at KIET, Ghaziabad. **Looking for a backend or AI infrastructure internship.**

**[Portfolio](https://portfolio-naman-fbbb.vercel.app) · [Résumé](https://portfolio-naman-fbbb.vercel.app/Naman_Verma_CV.pdf) · [LinkedIn](https://www.linkedin.com/in/naman-verma-851545328) · [All pull requests](https://github.com/search?q=author%3ANAMAN-VERMA-02+type%3Apr+-user%3ANAMAN-VERMA-02&type=pullrequests)**
