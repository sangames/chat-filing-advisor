# chat-filing-advisor

Chat Filing Advisor reads a whole AI conversation and ranks every existing (or new) Project or notebook it fits. It then looks up the vendor's current help guide and gives you the exact clicks to file it, with a rename, references from other Projects, and instructions or context drawn from the chat. It advises. You make the moves, and you can ignore any suggestion or the whole chat. A Navigator chat can later search past decisions.

Each chat can have one home, with optional references from selected Projects. Chats left in Recents or their current location remain searchable.

> **Note:** the click guidance depends on each vendor's help pages and app menus, which change without notice. The skill reads the current page when it can and says so when it cannot. Always check its steps against what your screen shows.

## Install

| Host | Setup |
| --- | --- |
| ChatGPT web (personal Plus) | Run `python3 build.py`. Open an existing ordinary conversation on [chatgpt.com](https://chatgpt.com) and paste the contents of [`dist/chat-filing-advisor-chatgpt.md`](dist/chat-filing-advisor-chatgpt.md) as a message in that conversation. |
| Codex | From the repository root run `codex plugin marketplace add "$PWD"`. In the desktop app, open Plugins, find **Chat Filing Advisor** in the added marketplace, and install it. Invoke the `chat-filing-advisor` skill from the skill picker. |
| Claude | Run `python3 build.py`. In **Customize → Skills → Create skill → Upload a skill**, upload `dist/chat-filing-advisor.zip`. Enable the skill. |
| Gemini | Run `python3 build.py`. In Gemini, create a new Gem named **Chat Filing Advisor** and paste the contents of `dist/chat-filing-advisor-gemini.md` into Instructions. Paste a chat and your notebook names into the Gem. It ranks your notebooks and gives you the exact **Add to notebook** steps. |

There is no separate API key or server. Each host processes the input you supply under its own account limits and settings.

All four targets use the same shared workflow and the same name. The skill advises: it ranks where a chat fits, reads the current vendor guide, and tells you what to click. You make the changes.

## Use ChatGPT web

1. Paste the generated instructions into the existing chat. Chat Filing Advisor uses the earlier messages available in that chat. Supply the current sidebar title, location, and existing Project names if asked. To cite the original chat, include its URL from the address bar or an ID you use to identify it.
2. Accept, edit, or keep the title. Choose one home Project or keep the chat in its current location. You can also approve references as text notes in selected other Projects. Edit, approve, or skip each proposed Project instruction or context change. Choose **Ignore this chat** at invocation or final review to end the run without filing or changing the index.
3. Review the complete preview and reply **Approve manual plan** if it matches what you want. Follow the pending checklist, using the chat's sidebar menu for **Rename** and **Move to project**, and the affected Projects for approved instructions, context, or references. Report exactly what you completed so the advisor can update the per-action statuses. [ChatGPT Projects help](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
4. Save the latest Markdown index locally. To reconcile a chat in a saved index, supply that index when filing it again. To search, open a fresh ordinary ChatGPT chat, paste the generated instructions and paste or attach the saved index. Include a question beginning with **Navigate:** in the same message, for example, `Navigate: What did we decide about log retention?`

## Use Codex, Claude, or Gemini

1. Open the conversation in its original app and invoke Chat Filing Advisor. In a Gem, paste the chat and your notebook names. Supply the Project list if the host cannot read it.
2. Review the ranked suggestions and the proposed title. Choose a home, any references, and edit, approve, or skip each proposed Project text. Choose **Ignore this chat** at the start or before the steps to stop with nothing further.
3. After you confirm the plan, the skill reads the current official help page and gives numbered clicks, each marked **Pending manual**. Tell it what you finished. It marks only those steps **User-reported complete** and updates the index.
4. Save the index and supply it to a fresh Navigator chat. Ask about a past decision and check its cited sources.

See [the synthetic acceptance guide](demo/recording.md) and the [DFMEA](demo/dfmea.md). A successful build verifies packaging only. Click guidance depends on each vendor's current help pages, so check it against your app. Keep real transcripts and generated indexes out of the repository.

## Can it actually move the chat?

All four apps let *you* move a chat (ChatGPT: chat menu → Move to project; Claude: chat menu → Add to project; Gemini: More → Add to notebook; Codex app: move into a project). I found no public API or connector for this, so the skill does not claim to move chats. A skill, plugin or Gem is only instructions, so it can do the move itself only if your session gives it a tool that can, such as browser control. Otherwise it gives you a checklist and records what you report as done.

## Disclaimer

Chat Filing Advisor is an independent open-source project. It is not affiliated with, endorsed by, or sponsored by OpenAI, Anthropic, Google or any other vendor. Product names are used only to describe compatibility. The suggestions, titles, Project text and click steps come from an AI model and may be wrong or out of date. Review them before you act. You are responsible for any change you make in your account. Do not paste secrets, credentials or other people's personal data into a chat you share with it. The software is provided as is, without warranty, as the [MIT License](LICENSE) states.

## Contributing and license

Issues and pull requests are welcome. Run `python3 build.py` and `python3 -m unittest demo.test_build demo.test_reference_dispatch` before submitting. Released under the [MIT License](LICENSE). See [REPORT.md](REPORT.md) for the goals audit, build verification, and DFMEA summary.
