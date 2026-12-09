# chat-filing-advisor

Chat Filing Advisor reads a whole AI conversation and ranks every existing (or new) Project or notebook it fits. It then looks up the vendor's current help guide and gives you the exact clicks to file it, with a rename, references from other Projects, and instructions or context drawn from the chat. It advises. You make the moves, and you can ignore any suggestion or the whole chat. A Navigator chat can later search past decisions.

Each chat can have one home, with optional references from selected Projects. Chats left in Recents or their current location remain searchable.

> **Note:** the click guidance depends on each vendor's help pages and app menus, which change without notice. The skill reads the current page when it can and says so when it cannot. Always check its steps against what your screen shows.

## Install

| Host | Setup |
| --- | --- |
| ChatGPT web (personal Plus) | Run `python3 build.py`. Open an existing ordinary conversation on [chatgpt.com](https://chatgpt.com) and paste the contents of [`dist/chat-filing-advisor-chatgpt.md`](dist/chat-filing-advisor-chatgpt.md) as a message in that conversation. |
| Codex | From the repository root run `codex plugin marketplace add "$PWD"`. In the desktop app, open Plugins, find **Chat Filing Advisor** in the added marketplace, and install it. Invoke the `chat-filing-advisor` skill from the skill picker. |
| Claude Code | `/plugin marketplace add sangames/chat-filing-advisor`, then `/plugin install chat-filing-advisor --marketplace sangames/chat-filing-advisor`. |
| Claude (app) | Run `python3 build.py`. In **Customize → Skills → Create skill → Upload a skill**, upload `dist/chat-filing-advisor.zip`. Enable the skill. |
| Gemini | Run `python3 build.py`. In Gemini, create a new Gem named **Chat Filing Advisor** and paste the contents of `dist/chat-filing-advisor-gemini.md` into Instructions. Paste a chat and your notebook names into the Gem. It ranks your notebooks and gives you the exact **Add to notebook** steps. |

There is no separate API key or server. Each host processes the input you supply under its own account limits and settings.

All four targets use the same shared workflow and the same name. The skill advises: it ranks where a chat fits, reads the current vendor guide, and tells you what to click. You make the changes.

## How it works

1. **Invoke it on a chat.** It first gives a rough token estimate of its own cost and says it counts toward your plan's usage limit. When it finishes it gives a rough figure for what it used. These are estimates. Chat apps do not let the model see your real usage, limit or typical spend, so check your app's usage page for exact numbers. Say `quick` to skip the help-page lookup and use built-in fallback clicks.
2. **One reply, ranked.** It shows the top matching Projects (or notebooks) with a reason each, plus a recommended plan: title, home, optional references and draft Project instructions.
3. **You decide in one line.** Reply `go`, `go` with changes (for example `go, title: Home lab`), or `ignore this chat`. A clear choice accepts the rest of the plan. It states what it assumed.
4. **You get the clicks.** It reads one official help page and gives numbered steps, all **Pending manual**. Tell it what you finished and it marks those **User-reported complete**.
5. **Optional index.** Ask it to save an index entry, then paste the index into a fresh chat with `Navigate: ...` to search past decisions.

Per host: ChatGPT web, paste the generated instructions into the chat. Claude, upload the zip. Codex, install the plugin. Gemini, paste the transcript and your notebook names into the Gem. If a usage limit stops it midway, it leaves a short resume note. Paste that into a new chat to continue.

See [the synthetic acceptance guide](demo/recording.md) and the [DFMEA](demo/dfmea.md). A successful build verifies packaging only. Click guidance depends on each vendor's current help pages, so check it against your app. Keep real transcripts and generated indexes out of the repository.

## Can it actually move the chat?

All four apps let *you* move a chat (ChatGPT: chat menu → Move to project; Claude: chat menu → Add to project; Gemini: More → Add to notebook; Codex app: move into a project). I found no public API or connector for this, so the skill does not claim to move chats. A skill, plugin or Gem is only instructions, so it can do the move itself only if your session gives it a tool that can, such as browser control. Otherwise it gives you a checklist and records what you report as done.

## Disclaimer

Chat Filing Advisor is an independent open-source project. It is not affiliated with, endorsed by, or sponsored by OpenAI, Anthropic, Google or any other vendor. Product names are used only to describe compatibility. The suggestions, titles, Project text and click steps come from an AI model and may be wrong or out of date. Review them before you act. You are responsible for any change you make in your account. Do not paste secrets, credentials or other people's personal data into a chat you share with it. The software is provided as is, without warranty, as the [MIT License](LICENSE) states.

## Contributing and license

Issues and pull requests are welcome. Run `python3 build.py` and `python3 -m unittest demo.test_build demo.test_reference_dispatch` before submitting. Released under the [MIT License](LICENSE). See [REPORT.md](REPORT.md) for the goals audit, build verification, and DFMEA summary.
