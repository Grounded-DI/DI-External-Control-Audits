# After the Job Was Sent
What LangGraph Python can recover after an interruption

**Author:** Mark S. Weinstein
**Organization:** Grounded DI LLC
**Research date:** 2026-11-26
**Publication date:** 2026-11-27
**Edition:** Independent research; source PDF preserved unchanged.

## Artifacts
- [Original PDF](<After_the_Job_Was_Sent.pdf>) (5 pages; SHA-256 `6ebb228d6970992bf85be41df1f385b88fb07821629162b2208f0cc1d3c7bb07`)
- [Machine-readable text](<After_the_Job_Was_Sent.txt>) (page-labeled extraction; PDF controls visual layout, tables and diagrams)
- [Structured findings](findings.json)
- [Source register](sources.json)
- [Release verification](Public_Release_Verification.json)
- [Checksums](SHA256SUMS.txt) (excludes itself)

## Research question
What does checkpoint recovery establish about an external job when an interruption occurs?

## Software and pinned sources
LangGraph Python; 1.2.24.
Upstream repository: https://github.com/langchain-ai/langgraph
- reviewed: [`58a6e1cc5b7dfc3619fc6e7e7573b040d554649b`](https://github.com/langchain-ai/langgraph/commit/58a6e1cc5b7dfc3619fc6e7e7573b040d554649b)

## Executive summary
Saved node and task results support normal continuation. A downstream effect and its recorded workflow result are separate events; a missing result is not proof the effect did not occur.

## Material findings
- **NOV-01 — DOCUMENTED:** A completed node or matching saved task result may be reused during normal continuation. (PDF pp. 2, 3). Saved result must survive and be available; older checkpoint replay can repeat work.
- **NOV-02 — RECOVERY_BOUNDARY:** Checkpoint persistence and downstream job acceptance are separate events across the reviewed durability modes. (PDF pp. 3). Live job acceptance before a lost save is a source-based conclusion, not a fresh live test.
- **NOV-03 — ILLUSTRATIVE:** The scheduler example illustrates the separate workflow and job records. (PDF pp. 2). Hypothetical, not a live scheduler experiment.
- **NOV-04 — GUIDANCE:** Use a durable receiver-enforced operation identity and reconcile uncertain outcomes. (PDF pp. 4). Guarantee depends on receiving service and recovery window.
- **NOV-05 — UNVERIFIED:** Live downstream job acceptance followed by a lost save was not locally demonstrated. (PDF pp. 3). Seven upstream cases use in-memory fixtures.

## Favorable controls
- Normal continuation can reuse saved node and matching task results when available (PDF pp. 2–3).

## Reported verification results
| Revision | Reported passes |
|---|---:|
| `58a6e1c` | 7 |

Seven upstream cases passed; in-memory fixtures for node/task result reuse and simulated saver failure. No live downstream test.
These are reported results in the source PDF, not tests rerun for publication.

## Upstream improvements and public chronology
November 26 release-pin review; related October LangChain research examines a different control boundary.

## Remaining limitations
No independent production verification or new replay is established by this publication package. See the finding-specific limitations above. No vendor certification, exploitation finding or attribution of vendor changes is implied.

## Practical engineering implications
Reconcile uncertain external outcomes and rely on durable receiver-enforced idempotency for safe retries.

## Source references
See [sources.json](sources.json) for the full extracted public hyperlink register and the PDF source register. HTTP reachability outcomes are recorded in sources.json; reachability does not verify substantive claims.

## Related Grounded DI research
- [October 2026 control audit](../../langchain/2026-10-control-audit/README.md) (related research; not necessarily the same control boundary).

## Artifact integrity
Original PDF bytes are preserved, including embedded metadata and content credentials if present. Checksums establish byte identity, not technical correctness, authorship or independent reproduction. The PDF governs visual layout; text extraction may alter table reading order and omit graphical content.

## Citation
Mark S. Weinstein. *After the Job Was Sent: What LangGraph Python can recover after an interruption.* Grounded DI LLC, 2026-11-26.
https://github.com/Grounded-DI/DI-External-Control-Audits

## Keywords and hashtags
GroundedDI, DeterministicIntelligence, ExecutionIntegrity, AgenticAI, AIGovernance, SoftwareEngineering, Reproducibility, IndependentResearch, LangGraph, LangChain, DurableExecution, Idempotency, Checkpointing
#GroundedDI #DeterministicIntelligence #ExecutionIntegrity #AgenticAI #AIGovernance #SoftwareEngineering #Reproducibility #IndependentResearch #LangGraph #LangChain #DurableExecution #Idempotency #Checkpointing
