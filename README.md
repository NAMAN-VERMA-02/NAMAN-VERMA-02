<a href="https://naman-verma-dev.vercel.app"><img src="assets/house-day.webp" width="100%" alt="A small 3D house with NAMAN VERMA on the roof. In each of its four rooms the same robot is put to the test: a coin jar fills past its limit (capproof), a boxing glove punches a server (mcpfuzz), a ghost copy repeats a run and slips (agentreplay), and a wrong line of code lights up (wirecheck)."></a>

**Four rooms, four ways an AI agent can let you down:**

- **It spends more than you allowed.** [capproof](https://github.com/NAMAN-VERMA-02/capproof) breaks LLM gateways on purpose and keeps its own bill. In its test, LiteLLM 1.115.0 let $0.0135 through a $0.0045 session cap.
- **Its tools get turned against it.** [mcpfuzz](https://github.com/NAMAN-VERMA-02/mcpfuzz) attacks MCP servers inside a container. A hole counts only with proof: the secret it planted comes back, or its command ran.
- **It quietly starts behaving differently.** [agentreplay](https://github.com/NAMAN-VERMA-02/agentreplay) records a run once, replays it offline, and fails CI when the tools or arguments change. Tested with the real Claude Code CLI.
- **It says "done" when it is not.** [wirecheck](https://github.com/NAMAN-VERMA-02/wirecheck) compares the change with the whole repo: made-up methods, broken callers, tests that never ran. Run on 448 real agent pull requests, it found 21 errors in 14 of them, each checked by hand ([method and limits](https://github.com/NAMAN-VERMA-02/wirecheck/blob/main/docs/EVALUATION.md)).

Try two of them now. No API key:

```bash
pip install wirecheck && wirecheck demo
go run github.com/NAMAN-VERMA-02/capproof/cmd/capproof@latest demo
```

Want to help? There are [small issues for a first pull request](https://github.com/search?q=user%3ANAMAN-VERMA-02+is%3Aopen+label%3A%22good+first+issue%22&type=issues), each with the file to change and how to test it.

### Checked by other people

<table>
<tr><td width="22%" valign="top"><b>LiteLLM</b></td><td valign="top">A collaborator ran capproof on their code and confirmed two budget bugs, <a href="https://github.com/BerriAI/litellm/issues/50124#issuecomment-7848021789">50124</a> and <a href="https://github.com/BerriAI/litellm/issues/50125#issuecomment-7848022945">50125</a>: <i>"Thanks for building a harness for this, it made the check straightforward."</i></td></tr>
<tr><td width="22%" valign="top"><b>AtomDB, PyCI, docling</b></td><td valign="top">10 bug fixes merged by their maintainers: 8 in <a href="https://github.com/theochem/AtomDB/pulls?q=is%3Apr+author%3ANAMAN-VERMA-02+is%3Amerged">AtomDB</a>, 1 in <a href="https://github.com/theochem/PyCI/pull/116">PyCI</a>, 1 in <a href="https://github.com/docling-project/docling/pull/5462">docling</a>.</td></tr>
<tr><td width="22%" valign="top"><b>wirecheck</b></td><td valign="top">Five outside contributors, <a href="https://github.com/NAMAN-VERMA-02/wirecheck/pulls?q=is%3Apr+is%3Amerged">seven merged pull requests</a>.</td></tr>
</table>

**Also built:** [TableTap](https://github.com/NAMAN-VERMA-02/tabletap), QR ordering with a live kitchen screen ([demo](https://tabletap-blush-phi.vercel.app)), and [tokentax](https://naman-verma-02.github.io/tokentax/), which measures what Indian languages cost in tokens. Hinglish typed by people takes 1.36x the tokens of English on GPT-4o.

**Stack:** Go, Python, TypeScript, React, Node.js, MongoDB, PostgreSQL, Docker, GitHub Actions.

Third-year CS at KIET, Ghaziabad. **Looking for a backend or AI infrastructure internship.**

**[Portfolio](https://naman-verma-dev.vercel.app) · [Résumé](https://naman-verma-dev.vercel.app/Naman_Verma_CV.pdf) · [LinkedIn](https://www.linkedin.com/in/naman-verma-851545328) · [All pull requests](https://github.com/search?q=author%3ANAMAN-VERMA-02+type%3Apr+-user%3ANAMAN-VERMA-02&type=pullrequests)**
