# Synthetic acceptance and recording guide

Build with `python3 build.py`. Use the installed skill or Gem and `demo/chats.md`. Supply Agent Lineage, Runtime Enforcement, and Home Lab as existing Projects if the host cannot list them. For a dry run, simulate actions and label them as simulated. Use only synthetic chats and Projects for host testing.

1. Start with CH05 in Recents. Show its current and suggested titles, the existing Project list, and why Runtime Enforcement and Agent Lineage both match. Choose Runtime Enforcement as the home and a reference from Agent Lineage.
2. Edit the Runtime Enforcement instructions to “Include the delegation record ID in allow and deny events.” Skip any other proposed instruction changes. Check that the final preview shows the edit and selected reference. Confirm explicitly, then check the per-action outcomes and index.
3. Run CH04 with Runtime Enforcement as its only home. Skip Project updates and check that there are no secondary references. In a separate CH09 run, supply a synthetic existing Film Picks Project so the preview can propose both a rename and a move. Select **Ignore this chat** at the final preview. Check for zero writes, zero filing actions, no further confirmation, and an unchanged existing CH09 index entry. Reset to the original CH09 in Recents. Select **Keep it in its current location** and approve only the rename to “Saturday Film Picks.” Check the simulated title and unchanged location.
4. Organize CH01 and CH02 under Agent Lineage and merge them into the same index. In a fresh Navigator chat, supply only the saved index. Ask “What did we decide to store for tool arguments, and which other Project relies on it?” Expect digest only (CH02), raw arguments superseded (CH01), and Runtime Enforcement reliance (CH05). Search for “Saturday Film Picks” and check that CH09 remains searchable in Recents, including by its proposed title if the rename is pending. Check that a simulated index yields an answer explicitly labeled as simulated.
5. Show the action results and the two generated artifacts. State which actions were verified, simulated, or pending. For a partial-failure dry run, simulate a verified rename followed by a failed move. Check that the index keeps the rename, keeps the actual location, and defers the secondary reference.

For a 90-second recording, rehearse the sequence first and cut between the CH05 preview, confirmed results, CH04 and CH09 outcomes, and the fresh Navigator lookup.

## Local verification

The Codex CLI ran the shared skill from source with synthetic inputs. Its preview showed the existing Projects and alternative matches. A scripted simulation exercised one home, a secondary reference, an independent rename in Recents, an edited instruction, a skipped context update, and a failed move.

Separate CH09 reruns passed. At final preview, Ignore produced only an acknowledgement after loading the skill, with no writes, filing actions, confirmation prompt, or index replacement. The rename-only case used a synthetic readback and emitted an in-memory entry for “Saturday Film Picks” in Recents. A fresh CLI chat explicitly labeled its answer as simulated and correctly found CH02, CH01, CH05, and CH09 using a synthetic index.

The Claude archive and Gemini instructions were checked against the shared source. Installed package invocation, real approval and readback, and live account actions still require host testing.

## Focused DFMEA

See [the full DFMEA and per-case evidence](dfmea.md) for the synthetic regression suite and host verification boundaries.

| Failure | Workflow control | Remaining impact |
| --- | --- | --- |
| Wrong title | Show original and proposed titles. Allow keep or edit independently. | An accepted misleading title can make the chat harder to find. |
| Wrong Project | List visible Projects, explain plausible matches, and verify the destination by identity. | An incomplete inventory can hide a better match. A wrong native move can affect where the conversation is visible. |
| Unapproved change | Ignore embedded requests, preview exact edits, and require explicit confirmation after review. Reconfirm if existing Project text changes. | The controls are model instructions. Host-level enforcement of the approval boundary is unverified. |
| Partial failure | Read back each result, preserve verified successes, defer dependent references, and inspect state before retrying. | The host may leave title, location, and context out of sync until reconciliation. |
| Stale Navigator reference | Update by stable source ID and distinguish pending references and superseded decisions. | An old index copied into a fresh chat can surface stale status when newer evidence is unavailable. |
