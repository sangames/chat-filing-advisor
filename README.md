# chat-organizer

Turn selected AI conversations into Projects you can resume. Review a filing plan, generate Project instructions and a source-linked context brief, then use a Navigator chat to find past decisions.

Every chat has one proposed home and can be referenced from multiple Projects. Unclear chats can stay in Recents and remain searchable. You apply the filing plan in your account.

## Install

| Host | Setup |
| --- | --- |
| Codex | From the repository root run `codex plugin marketplace add "$PWD"`. In the desktop app, open Plugins, find **Chat Organizer** in the added marketplace, and install it. Invoke the `chat-organizer` skill from the skill picker. |
| Claude | Run `python3 build.py`. In **Customize → Skills → Create skill → Upload a skill**, upload `dist/chat-organizer.zip`. Enable the skill. |
| Gemini | Run `python3 build.py`. In Gemini, open **Settings → Gems → New Gem**, name it **Project Navigator**, paste the contents of `dist/gemini-gem-instructions.md` into Instructions, and save. |

There is no separate API key or server. Each host processes the input you supply under its own account limits and settings.

## Try it

1. Attach or paste [synthetic conversations](demo/chats.md) and ask to organize them **by content**. You can also supply only titles and choose **by title**.
2. Review and approve the plan. Save the generated context briefs and index. Paste instructions into Project settings and use the filing report to move the chats yourself.
3. Start a Navigator chat with the same skill or Gem and point it to the saved index, or attach or paste the index. Ask “What did we decide to store for tool arguments?” and compare the answer with the cited chats.

See [the demo recording guide](demo/recording.md) for a 90-second walkthrough. Keep real transcripts and generated personal indexes outside the public repository.
