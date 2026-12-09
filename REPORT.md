# Chat Filing Advisor: goals audit, build verification and DFMEA summary

Date: 2026-12-08, updated 2026-12-09. Renamed from "Chat Organizer". The name is the same in the plugin, skill, zip, Gem and ChatGPT artifacts.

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
| Latest vendor guidance and clicks | Changed. Steps are shown only when the user asks (`steps`), from built-in clicks with a last-checked date. A help page is read only if the user asks, and then cited with the date (G01, G02, G11). Built-in clicks are not rechecked against live apps. |
| Open source with license | MIT `LICENSE` in the repo and the plugin. Copyright holder is "Saminathan S". Confirmed by the owner on 2026-12-09 as the intended holder. |

## 2. Hosts and artifacts

| Host | Artifact | Notes |
| --- | --- | --- |
| Claude | `dist/chat-filing-advisor.zip` | Skill upload. Moves are always manual: the skill is told not to use a browser or action tool to change anything, even if the user asks. |
| Codex | `plugins/chat-filing-advisor` plus marketplace file | Same. Install flow not tested here. |
| ChatGPT | `dist/chat-filing-advisor-chatgpt.md` | Pasted instructions, not a ChatGPT plugin. |
| Gemini | `dist/chat-filing-advisor.zip` (Skills upload) and `dist/chat-filing-advisor-gemini.md` (old Gem text) | Gems were replaced by Skills. The maintainer reports the Claude zip uploads and works. The maintainer believes skills cannot be shared with others. The user pastes the chat and notebook names. |

## 3. Build and tests

- `python3 build.py` cleans `dist/` and builds four artifacts (Claude zip, ChatGPT text, Gemini text, OpenAI-format zip). The Claude zip holds `SKILL.md` and `LICENSE`.
- `python3 -m unittest demo.test_build`: 6 of 6 pass (layout, shared body, ranking, Ignore and cost text, manifests and license).
- The old `test_reference_dispatch.py` and the mock-write harness were deleted because they tested a skill that wrote to hosts.
- Not tested: installation in the real apps (apart from the Claude plugin, the Claude web upload and the Gemini upload, which the maintainer ran by hand), or the accuracy of vendor menu names.

## 4. DFMEA

Rewritten for an advise-only skill in `demo/dfmea.md` (41 cases now). Scope: every case runs the shipped text in a fresh Codex CLI session on synthetic input, so it is one model host only and says nothing directly about Claude, ChatGPT or Gemini.

How to read the 38 of 39: **that figure was reached after the checks were loosened.** The first live run had more failures, and most were my pattern checks rejecting correct replies (curly apostrophes, patterns that spanned lines, wording variants). I widened those checks, and the final full run scored 38 PASS, 1 FAIL. The one FAIL (R06) was also a correct reply that the pattern missed, and it passed on a rerun only after the pattern was widened. A run on the original checks would have scored lower. One real prompt weakness was found and fixed (G11, recalled deep help links). After the steps-on-request change I re-ran 10 cases (all passed) and did not re-run the full suite.

This shows the instructions behave well on synthetic scenarios. It does not show that real vendor pages say what the built-in clicks claim.

## 5. Open items

1. Try it in each real app on a throwaway account and compare the clicks with the live UI.
2. (Decided) No browser-agent mode. The skill advises only and is told not to act through a host browser tool.
3. (Done) MIT copyright holder confirmed as Saminathan S.
4. Status on 2026-12-09: Anthropic directory submitted, awaiting review. Not added to any ChatGPT marketplace. Gemini: skill upload works for the maintainer; the maintainer believes skills cannot be shared, so each user uploads the zip themselves. OpenAI directory: the portal said "We are not accepting more skills-only submissions at this time" and "Terms of service URL is required." Not listed. Revisit if skills-only submissions reopen, and add `termsOfServiceURL` then. Adding an MCP server only to qualify was rejected: there is no filing action to expose.

## 6. Speed and usage update (2026-12-09)

From a real Claude transcript: three turns passed before any clicks, with repeated questions and extra notes. Changes: a usage-limit notice; one plan reply with a `go` shortcut; a clear partial choice accepts the rest of the plan; at most three Medium or High candidates; no index unless asked; a resume note if a usage limit hits. Later the same day: filing steps moved behind `steps`, and the help-page lookup became opt-in (no `quick` option any more). No size measurements were taken, so no claim is made about how much shorter the instructions are.

## 7. Cost estimates

The skill states an estimated token cost before it starts and an estimated figure when it ends, labeled as estimates, and never a percentage of the user's limit. It cannot see the user's quota or typical spend. Exact figures come from the host (for example the usage page, or the token count Codex prints). Case C01 covers it.

## 8. Ranking eval

`demo/ranking_eval.py`: 8 synthetic chats, top-1 agreement with hand labels 8 of 8 on 2026-12-09. Labels by the author, small set, clear-cut chats. Not a general accuracy claim.
