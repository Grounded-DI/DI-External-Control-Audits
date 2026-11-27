# After Handoff
Remembered Approval in the OpenAI Agents Python SDK

**Author:** Mark S. Weinstein
**Organization:** Grounded DI LLC
**Research date:** 2026-11-26
**Publication date:** 2026-11-27
**Edition:** Independent research; source PDF preserved unchanged.

## Artifacts
- [Original PDF](<After Handoff.pdf>) (9 pages; SHA-256 `10624e6968045ee639fc3f1da3d757e9330a422a9bd6e7fcd8c072b9e5c3fa0a`)
- [Machine-readable text](<After Handoff.txt>) (page-labeled extraction; PDF controls visual layout, tables and diagrams)
- [Structured findings](findings.json)
- [Source register](sources.json)
- [Release verification](Public_Release_Verification.json)
- [Checksums](SHA256SUMS.txt) (excludes itself)

## Research question
Does remembered approval stay within its intended authorization scope across a handoff?

## Software and pinned sources
OpenAI Agents Python SDK; v0.26.0.
Upstream repository: https://github.com/openai/openai-agents-python
- baseline: [`e355d69152d4f4730dfb03b63dbce53e8d9f5d8c`](https://github.com/openai/openai-agents-python/commit/e355d69152d4f4730dfb03b63dbce53e8d9f5d8c)
- main: [`6afdd47b4fab14d61e0e6f7c002e6ec9b36fcd71`](https://github.com/openai/openai-agents-python/commit/6afdd47b4fab14d61e0e6f7c002e6ec9b36fcd71)
- stable: [`0ad2d63a9371a23333a95ea6878141a826c9cdda`](https://github.com/openai/openai-agents-python/commit/0ad2d63a9371a23333a95ea6878141a826c9cdda)

## Executive summary
The report distinguishes local native-tool approval scope from ordinary function tools and documents November improvements to nested-run resume and evidence retention.

## Material findings
- **NOV-01 — REMAINS:** The reviewed local shell and patch approval scope can carry a remembered decision across a direct handoff. Ordinary function tools have a separate agent-specific scope. (PDF pp. 2, 3, 4). Documented behavior; combined October fixtures not rerun; application configuration matters.
- **NOV-03 — UPSTREAM_IMPROVEMENT:** PRs 5629, 5633 and 5643 improve nested checkpoint ownership, decision persistence and guardrail record retention; shipped in v0.25.0. (PDF pp. 5, 6). Separate from direct handoff scope.
- **NOV-04 — HISTORICAL:** October combined fixtures used scripted models and inert recorders; historical population was 11 upstream passes and eight audit-authored cases. (PDF pp. 4, 6). Combined fixtures not rerun for the November follow-up.
- **NOV-05 — UNRESOLVED:** Public PRs and chronology do not attribute the changes to Grounded DI. (PDF pp. 7). No causal claim.
- **NOV-06 — UNVERIFIED:** Production applications and real tool effects were outside scope. (PDF pp. 6). Selected component tests with scripted models and recorders.

## Favorable controls
- Exact per-call decisions take precedence over remembered defaults; a genuinely fresh approval state has no prior remembered decision. Separate from application permissions and enforcement.

## Reported verification results
| Revision | Reported passes |
|---|---:|
| `e355d69` | 38 |
| `0ad2d63` | 49 |
| `6afdd47` | 49 |

Python 3.12.14, pytest 9.2.0; exit 0 on each run; scripted models and inert executors, network and subprocesses blocked.
These are reported results in the source PDF, not tests rerun for publication.

## Upstream improvements and public chronology
October 31 publication; November 9 three PR merges; v0.25.0 November 17 Eastern (November 18 UTC); November 26 follow-up. No attribution established.

## Remaining limitations
No independent production verification or new replay is established by this publication package. See the finding-specific limitations above. No vendor certification, exploitation finding or attribution of vendor changes is implied.

## Practical engineering implications
Use approval scopes appropriate to the executor and permissions; obtain fresh authorization where required.

## Source references
See [sources.json](sources.json) for the full extracted public hyperlink register and the PDF source register. HTTP reachability outcomes are recorded in sources.json; reachability does not verify substantive claims.

## Related Grounded DI research
- [October 2026 control audit](../../openai/2026-10-control-audit/README.md) (related research; not necessarily the same control boundary).

## Artifact integrity
Original PDF bytes are preserved, including embedded metadata and content credentials if present. Checksums establish byte identity, not technical correctness, authorship or independent reproduction. The PDF governs visual layout; text extraction may alter table reading order and omit graphical content.

## Citation
Mark S. Weinstein. *After Handoff: Remembered Approval in the OpenAI Agents Python SDK.* Grounded DI LLC, 2026-11-26.
https://github.com/Grounded-DI/DI-External-Control-Audits

## Keywords and hashtags
GroundedDI, DeterministicIntelligence, ExecutionIntegrity, AgenticAI, AIGovernance, SoftwareEngineering, Reproducibility, IndependentResearch, OpenAI, AgentsSDK, AgentHandoff, ApprovalControls
#GroundedDI #DeterministicIntelligence #ExecutionIntegrity #AgenticAI #AIGovernance #SoftwareEngineering #Reproducibility #IndependentResearch #OpenAI #AgentsSDK #AgentHandoff #ApprovalControls
