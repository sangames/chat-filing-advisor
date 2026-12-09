# Chat Filing Advisor

A skill that tells you which Project (or notebook) an AI chat belongs in and, if you ask, shows the menu steps to file it. It reads the conversation, ranks up to three matching Projects with a reason each, drafts a title and Project instructions, then stops. Reply `steps` for numbered clicks. It advises only. You make every change in your own app, and you can always reply `ignore this chat`.

## What it runs, sends and fetches

- It is plain instructions in `skills/chat-filing-advisor/SKILL.md`. There are no scripts, hooks, MCP servers, packages or binaries, and it changes no permission settings.
- It sends nothing anywhere itself. The host app processes the chat you give it under your own account.
- It reads no help page by default. If you ask it to check the latest guide and your host can browse, it reads one official help page (Anthropic's, OpenAI's or Google's) for current menu names. It sends no data from your chat to it.
- It cannot see your usage or quota, so the cost figures it gives are estimates.

## Install and use

In Claude Code: `/plugin marketplace add sangames/chat-filing-advisor`, then `/plugin install chat-filing-advisor --marketplace sangames/chat-filing-advisor`.

Invoke `chat-filing-advisor` on a chat. Reply `go`, `go` with changes, or `ignore this chat`. It then gives steps marked Pending manual until you report them done.

Source, tests and design notes: https://github.com/sangames/chat-filing-advisor. MIT licensed. Independent project, not affiliated with Anthropic, OpenAI or Google.
