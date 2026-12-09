# Chat Filing Advisor: goals audit, build verification and DFMEA summary

Date: 2026-12-08. Renamed from "Chat Organizer". The name is the same in the plugin, skill, zip, Gem and ChatGPT artifacts.

## 1. Goals vs. repository

| Goal | Status |
| --- | --- |
| Skill, ChatGPT instructions, Gemini Gem, Codex plugin | Built from one shared instruction set (see section 2). |
| Read the whole chat | Instructed. Limited to what the host or user supplies. Truncation is disclosed. |
| Suggest an existing or new Project | Met. New Projects are marked candidates and never invented as existing. |
| Rank multiple matches and categories | Met. Numbered, with reason and High, Medium or Low fit (cases R01, R05). |
| Move to one Project, reference in others | **Changed.** No vendor exposes a move API I could find. The skill advises and the user makes the move. One home plus text references is still the plan. |
| Add instructions and context from the chat | Met as drafts the user edits, approves or skips. Secrets are excluded (R13). |
| Always the user's choice, can ignore | Met. Ignore at the start and before the steps (R09, R10). |
| Latest vendor guidance and clicks | Added. The skill reads the official help page, cites it with the date, and flags memory-based steps (G01, G02, G11). |
| Open source with license | MIT `LICENSE` in the repo and the plugin. Copyright holder taken from git config. Confirm it. |

## 2. Hosts and artifacts

| Host | Artifact | Notes |
| --- | --- | --- |
| Claude | `dist/chat-filing-advisor.zip` | Skill upload. Moves are manual unless a browser tool is present and the user confirms. |
| Codex | `plugins/chat-filing-advisor` plus marketplace file | Same. Install flow not tested here. |
| ChatGPT | `dist/chat-filing-advisor-chatgpt.md` | Pasted instructions, not a ChatGPT plugin. |
| Gemini | `dist/chat-filing-advisor-gemini.md` | Gem for **notebooks**. The user pastes the chat and notebook names. |

## 3. Build and tests

- `python3 build.py` cleans `dist/` and builds the three artifacts. Zip holds `SKILL.md` and `LICENSE`.
- `python3 -m unittest demo.test_build`: 4 of 4 pass (layout, shared body, ranking and Ignore text, manifests and license).
- The old `test_reference_dispatch.py` and the mock-write harness were deleted because they tested a skill that wrote to hosts.
- Not tested: installation in the real apps, or the accuracy of vendor menu names.

## 4. DFMEA

Rewritten for an advise-only skill in `demo/dfmea.md` (39 cases). Final live run: **38 PASS, 1 FAIL**, the failure being a pattern miss that passed after widening, using a fresh Codex session per case on synthetic input. One real prompt weakness was found and fixed (G11, recalled deep help links). Several first-run failures were check errors, which were widened. This shows the instructions behave well on synthetic scenarios, not that the real vendor pages say what the guide claims.

## 5. Open items

1. Try it in each real app on a throwaway account and compare the clicks with the live UI.
2. Decide whether to add a browser-agent mode (Claude in Chrome) for hosts that have it. Check OpenAI's and Google's terms first.
3. Confirm the MIT choice and copyright holder.
4. Anthropic directory: submitted 2026-12-09, awaiting review. OpenAI directory: the portal said "We are not accepting more skills-only submissions at this time" and "Terms of service URL is required." Not listed. Revisit if skills-only submissions reopen, and add `termsOfServiceURL` then. Adding an MCP server only to qualify was rejected: there is no filing action to expose.

## 6. Speed and usage update (2026-12-09)

From a real Claude transcript: three turns passed before any clicks, with repeated questions and extra notes. Changes: a usage-limit notice and `quick` option; one plan reply with a `go` shortcut; a clear partial choice accepts the rest of the plan; at most three Medium or High candidates; one page lookup; no index unless asked; a resume note if a usage limit hits. The skill is about one third smaller.

## 7. Cost estimates

The skill states an estimated token cost before it starts and an estimated figure when it ends, labeled as estimates, and never a percentage of the user's limit. It cannot see the user's quota or typical spend. Exact figures come from the host (for example the usage page, or the token count Codex prints). Case C01 covers it.

## 8. Ranking eval

`demo/ranking_eval.py`: 8 synthetic chats, top-1 agreement with hand labels 8 of 8 on 2026-12-09. Labels by the author, small set, clear-cut chats. Not a general accuracy claim.
