# Chat Filing Advisor

Tells you where an AI chat belongs and, if you ask, the menu steps to file it. It reads a conversation, ranks the Projects (or notebooks) it fits, drafts a title and Project instructions from the chat, then stops. Say `steps` and it gives numbered clicks from built-in, dated steps. It reads no help page unless you ask. **It advises only. You make every change.** It is a skill for Claude and Codex, a skill upload for Gemini, and pasted instructions for ChatGPT (it is not a ChatGPT plugin).

> **Note:** click guidance depends on each vendor's help pages and app menus, which change without notice. The skill shows steps only when you ask, uses built-in clicks with a last-checked date, and reads the current help page only if you ask it to. Check its steps against your screen.

## What it does

- Reads the whole chat (or what the host shows of it) and finds every topic it covers.
- Ranks up to three Projects, each with a reason and a High or Medium fit. It proposes a new Project, marked new, when nothing fits.
- Recommends one home, a title, optional reference notes in other Projects, and draft Project instructions (80 words at most, no secrets).
- On request (`steps`), gives numbered clicks from built-in steps (dated), all marked **Pending manual** until you report them done.
- Gives a rough token-cost estimate before and after. Offers an index entry you can search later with `Navigate: ...`.
- Always lets you choose `ignore this chat`.

## What it does not do

- It does not move, rename or edit anything. I found no public API or connector for moving chats in ChatGPT, Claude, Gemini or Codex, so it never claims to. "Browser control" means a tool in your host (for example Claude in Chrome) that lets the model click in a web page. This project does not ship one. If your session has one, the skill may offer to use it, but only for a plan you accepted, and it must report the result as verified or unverified.
- It cannot see your real usage, quota or typical spend. Cost figures are estimates. Your app's usage page has the exact numbers.
- It has no way to read your other chats. You paste the transcript and, for Gemini, your notebook names. I have not tested whether a Gemini skill can read your notebooks.

## Install

| Host | Setup |
| --- | --- |
| Claude Code | `/plugin marketplace add sangames/chat-filing-advisor`, then `/plugin install chat-filing-advisor --marketplace sangames/chat-filing-advisor` |
| Claude (app) | Run `python3 build.py`. In **Customize → Skills → Create skill → Upload a skill**, upload `dist/chat-filing-advisor.zip` and enable it. |
| Codex | From the repo root run `codex plugin marketplace add "$PWD"`, then install **Chat Filing Advisor** from Plugins. |
| ChatGPT web | Pasted instructions only: run `python3 build.py`, then paste the contents of `dist/chat-filing-advisor-chatgpt.md` into a chat as a message. This is not a ChatGPT plugin or skill, and it is not in any ChatGPT directory. |
| Gemini | Gems have been replaced by Skills. Run `python3 build.py`, then in Gemini open Skills, choose Create, then Upload, and upload `dist/chat-filing-advisor.zip` (the same zip as Claude). The maintainer confirmed this works on their own account. I believe a skill cannot be shared with other people, so each user uploads the zip themselves. The old Gem text is `dist/chat-filing-advisor-gemini.md`. |

No API key or server. Each host runs it under your own account limits.

**Directory status (2026-12-09).** Submitted to the Anthropic plugin directory and awaiting review. Not listed in OpenAI's plugin directory: its portal said "We are not accepting more skills-only submissions at this time" (this plugin is instructions only, with no MCP server), and also asked for a terms-of-service URL. It has not been added to any ChatGPT marketplace. Codex users can install from this repository as shown above. I found no public Gemini directory.

## How a run goes

1. **Invoke it on a chat.** The first line is a cost estimate and a reminder that the run counts toward your usage limit. Reply `go`, then `steps` only if you want the clicks. No help page is read unless you ask, which adds about 5,000 tokens.
2. **One reply** with the ranking and a recommended plan.
3. **You answer in one line:** `go`, `go` with changes (for example `go, title: Home lab`), or `ignore this chat`. A clear choice accepts the rest of the plan, and the skill says what it assumed.
4. **You get the clicks**, then tell it what you finished. It marks those **User-reported complete**.
5. If a usage limit stops it midway, it leaves a short resume note to paste into a new chat.

Example, abridged and paraphrased from test runs (synthetic chats from `demo/chats.md`, Projects Agent Lineage, Runtime Enforcement and Home Lab):

```text
You:      /chat-filing-advisor   (on CH05: delegation record IDs in runtime logs)
Advisor:  Estimated cost: about 3,000 to 4,000 tokens ... No help page is read unless you ask.
          1. Runtime Enforcement. High fit. Main deliverable is runtime log correlation.
          2. Agent Lineage. High fit. Builds on the delegation-record decision.
          Plan: keep title, home Runtime Enforcement, reference note in Agent Lineage,
          instruction "Include the delegation record ID in allow and deny events."
          Reply `go`, `go` with changes, or `ignore this chat`.
You:      go
Advisor:  Steps (Pending manual): 1. Open the chat's menu ... Estimated used: about 8,000 tokens.
```

![Demo: cost estimate, ranked plan, go, then steps, in Claude](demo/demo.gif)

Recorded in Claude on a synthetic chat (version 0.1.2): the cost estimate and ranked plan, `go`, then `steps`. To record one against your own host, see [demo/recording.md](demo/recording.md).

## Evaluation

Scope: all evaluation uses synthetic chats and runs the shipped instructions in fresh Codex CLI sessions, so the behavior results come from one model host. Nothing here tests Claude, ChatGPT or Gemini themselves, installation in the real apps, or whether vendor menu names are current. The Claude demo GIF is one manual run, not a test. When the design changed from writing to hosts to advising only, I deleted the earlier reference-dispatch tests and the mock-write harness, so the current suite does not cover those paths.

- **Ranking eval** (`demo/ranking_eval.py`): 8 chats against hand-labeled expected top Projects, including one that should match none. Result: **8 of 8**. The labels are mine and the chats are fairly clear-cut, so read this as agreement with one labeler on a small set, not general accuracy.
- **Behavior suite** (`demo/dfmea_checks.py`): 41 cases for ranking, ignoring, injected instructions, secrets, the `go` then `steps` flow, cost lines, the index and Navigator, plus the ChatGPT and Gemini wrappers. The last full run (before the cost line and the steps-on-request change) scored 38 of 39. **That score came after I loosened checks that were too strict**: the first runs failed more cases, mostly because my pattern checks rejected correct replies, so the pass count reflects tuned checks. After the steps-on-request change I re-ran 10 cases and all passed. I have not re-run the full suite since. See [demo/dfmea.md](demo/dfmea.md).
- **Build and manifest tests** run in CI. Claude plugin manifests pass `claude plugin validate --profile directory --strict`.

## Design decisions

**Why advisory-only.** The first design had the skill write to hosts: move, reference, rewrite Project text, then read back each result. I could not find a public way for any of the four hosts to do that, and a skill is only text. Claiming a move that never happened is the worst failure here, so the skill was rebuilt to advise. This also made the user step cheaper. Since nothing changes until the user clicks, one line of approval is enough, and a clear partial answer like "B is the title I prefer" accepts the rest.

**How the ranking works.** The skill finds every topic the chat substantively covers, not just the first or latest. It ranks at most three destinations best first, each with a reason from the chat and a High or Medium fit. Low fits are left out, because an early version padded unrelated chats with three Low-fit rows. It prefers an existing Project to a new one and marks any new Project as new. It asks the user when two Projects tie or share a name. It adds a reference note in a second Project only when that Project is also a High fit. It never invents Project names, and asks for the list if the host cannot show it.

**What the DFMEA found.** [demo/dfmea.md](demo/dfmea.md) rates each failure by severity, likelihood and detectability and prioritizes anything with severity 4 or 5: obeying instructions hidden in the chat or in a fetched help page, false completion, approving on a hedged reply, secrets copied into Project text, and stale click steps. Findings from running it:
- With no help page available, the model sometimes gave a deep help-article link recalled from memory. The skill now links only pages it read, plus the help-center home, and otherwise gives a search phrase.
- A real Claude transcript took three turns before any clicks because the skill re-asked questions the user had answered. That drove the one-reply flow.
- Several first-run failures were my regex checks, not model errors (curly apostrophes, wording variants). I widened the checks and recorded that, so the pass count reflects tuned checks.
- My own harness mistook the skill's "usage limit" wording for a real limit error and reported every case as blocked.
- Replies vary between runs, so one pass is evidence, not proof.

## Privacy and storage

- **Does chat content go anywhere beyond the host model?** Not through this project. It is plain instructions with no server, analytics, scripts or accounts. The chat is processed by the app you run it in (Claude, ChatGPT, Gemini or Codex) under that vendor's own terms. If you ask it to check a help page and your host can browse, the host reads one public page, and your chat is not sent to it. If you accept a plan and your host has a browser tool, that tool acts under the host's rules. See [PRIVACY.md](PRIVACY.md).
- **How is the index stored?** It is not. The skill stores nothing. When you ask, it writes a Markdown entry in the chat. You decide whether to save it, for example in a note or file, and you paste it back to use `Navigate: ...`.

## Disclaimer

Chat Filing Advisor is an independent open-source project. It is not affiliated with, endorsed by, or sponsored by OpenAI, Anthropic, Google or any other vendor. Product names are used only to describe compatibility. Suggestions, titles, Project text and click steps come from an AI model and may be wrong or out of date. Review them before you act. You are responsible for any change you make in your account. Do not paste secrets, credentials or other people's personal data into a chat you share with it. The software is provided as is, without warranty, as the [MIT License](LICENSE) states.

## Contributing and license

Issues and pull requests are welcome. Before submitting, run `python3 build.py` and `python3 -m unittest demo.test_build`. The behavior suite and ranking eval need an authenticated Codex CLI and spend its quota, so run selected cases (`python3 demo/dfmea_checks.py R01 G01`). Keep real transcripts and generated indexes out of the repository. Released under the [MIT License](LICENSE). See [REPORT.md](REPORT.md) for the goals audit.
