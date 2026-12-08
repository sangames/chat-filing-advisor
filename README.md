# chat-organizer

Review an existing AI conversation's title, Project destination, and proposed Project context, then use a Navigator chat to find past decisions.

Each chat can have one home, with optional references from selected Projects. Chats left in Recents or their current location remain searchable.

## Install

| Host | Setup |
| --- | --- |
| Codex | From the repository root run `codex plugin marketplace add "$PWD"`. In the desktop app, open Plugins, find **Chat Organizer** in the added marketplace, and install it. Invoke the `chat-organizer` skill from the skill picker. |
| Claude | Run `python3 build.py`. In **Customize → Skills → Create skill → Upload a skill**, upload `dist/chat-organizer.zip`. Enable the skill. |
| Gemini | Run `python3 build.py`. In Gemini, open **Settings → Gems → New Gem**, name it **Project Navigator**, paste the contents of `dist/gemini-gem-instructions.md` into Instructions, and save. |

There is no separate API key or server. Each host processes the input you supply under its own account limits and settings.

The Codex package runs in Codex. This repository has no separate ChatGPT web package, and none of the packages includes a dedicated native filing adapter.

## Try it

1. Open the conversation in its original app and invoke Chat Organizer if available there. Otherwise supply a title, transcript, or export in a supported package. Review the current and proposed titles and the visible Project list. Supply the Project list if the host cannot read it.
2. Choose the title and destination independently. Keeping the current location still allows a rename. Choose any secondary references and edit, approve, or skip each proposed Project update. Confirm the resulting plan before any changes are attempted. Choose **Ignore this chat** at invocation or at the final preview to exit immediately and preserve the chat, Projects, and index as they are.
3. Review the result of each action. The packages share instructions and rely on capabilities available in the session. If an action is unavailable, choose whether to proceed manually. After you opt in, the skill provides exact steps and records them as pending. Verify the result in the original app and reconcile the Navigator index after manual filing.
4. Save the index and supply it to a fresh Navigator chat. Ask a question about a past decision and check its cited sources.

See [the synthetic recording guide](demo/recording.md) for the acceptance walkthrough. A successful local build verifies packaging. Installed-host capabilities and live filing require separate verification. Keep real transcripts and generated personal indexes outside the repository.

See the [DFMEA and synthetic checks](demo/dfmea.md) for failure modes, verification evidence, and remaining host dependencies.
