# When Policy Evaluation Fails
What Cedar reports and what AWS AgentCore Gateway documents

**Author:** Mark S. Weinstein
**Organization:** Grounded DI LLC
**Research date:** 2026-11-26
**Publication date:** 2026-11-27
**Edition:** Independent research; source PDF preserved unchanged.

## Artifacts
- [Original PDF](<When_Policy_Evaluation_Fails.pdf>) (5 pages; SHA-256 `218c89422000fe624ecdf6003529403be08d5fa08be4008cfe73049ba184d3dc`)
- [Machine-readable text](<When_Policy_Evaluation_Fails.txt>) (page-labeled extraction; PDF controls visual layout, tables and diagrams)
- [Structured findings](findings.json)
- [Source register](sources.json)
- [Release verification](Public_Release_Verification.json)
- [Checksums](SHA256SUMS.txt) (excludes itself)

## Research question
Does public documentation establish that an applicable policy evaluation error prevents downstream execution?

## Software and pinned sources
Cedar / AWS AgentCore Gateway; Cedar v4.15.0.
Upstream repository: https://github.com/cedar-policy/cedar
- baseline: [`6e4fa639c1a77ab2e1fa822a9bd3b6f0a4228e40`](https://github.com/cedar-policy/cedar/commit/6e4fa639c1a77ab2e1fa822a9bd3b6f0a4228e40)
- reviewed: [`5f9f92e9af79bb0314ca290a832348c30879cd86`](https://github.com/cedar-policy/cedar/commit/5f9f92e9af79bb0314ca290a832348c30879cd86)

## Executive summary
Cedar decision and diagnostics are distinct. The reviewed AWS documentation does not establish the managed Gateway behavior for every applicable policy evaluation error.

## Material findings
- **NOV-01 — DOCUMENTED:** Cedar combines successful policy decisions and records evaluation errors separately. (PDF pp. 2, 4). Cedar semantics do not establish managed Gateway behavior.
- **NOV-03 — DOCUMENTED:** AWS documents enforcement modes, tracing, mismatch metrics and denial errors. (PDF pp. 3). An authorization trace alone does not establish downstream execution.
- **NOV-04 — UNRESOLVED:** The reviewed documents do not establish whether every applicable evaluation error blocks an otherwise permitted request. (PDF pp. 3). No finding that managed Gateway fails open.
- **NOV-05 — UNCHANGED_AT_PINS:** The authorizer and decision-combination files were reported byte-identical at the two reviewed revisions. (PDF pp. 4). Not a statement about the entire source tree.
- **NOV-06 — UNVERIFIED:** Managed downstream invocation was outside scope. (PDF pp. 4). Local decision assertions and documentation only.

## Favorable controls
- A successful forbid overrides a permit; absent a successful permit Cedar denies by default. Scoped to Cedar decision rules.

## Reported verification results
| Revision | Reported passes |
|---|---:|
| `5f9f92e` | 1 |

One upstream test covered four decision cases, exit 0. Assertions covered decisions, not managed tool invocation. Diagnostics established by source review.
These are reported results in the source PDF, not tests rerun for publication.

## Upstream improvements and public chronology
October audit compared with Cedar v4.15.0 on November 26; no vendor remediation claim.

## Remaining limitations
No independent production verification or new replay is established by this publication package. See the finding-specific limitations above. No vendor certification, exploitation finding or attribution of vendor changes is implied.

## Practical engineering implications
Confirm the managed enforcement guarantee and corresponding execution evidence before relying on it.

## Source references
See [sources.json](sources.json) for the full extracted public hyperlink register and the PDF source register. HTTP reachability outcomes are recorded in sources.json; reachability does not verify substantive claims.

## Related Grounded DI research
- [October 2026 control audit](../../aws/2026-10-control-audit/README.md) (related research; not necessarily the same control boundary).

## Artifact integrity
Original PDF bytes are preserved, including embedded metadata and content credentials if present. Checksums establish byte identity, not technical correctness, authorship or independent reproduction. The PDF governs visual layout; text extraction may alter table reading order and omit graphical content.

## Citation
Mark S. Weinstein. *When Policy Evaluation Fails: What Cedar reports and what AWS AgentCore Gateway documents.* Grounded DI LLC, 2026-11-26.
https://github.com/Grounded-DI/DI-External-Control-Audits

## Keywords and hashtags
GroundedDI, DeterministicIntelligence, ExecutionIntegrity, AgenticAI, AIGovernance, SoftwareEngineering, Reproducibility, IndependentResearch, AWS, AgentCore, CedarPolicy, PolicyEvaluation
#GroundedDI #DeterministicIntelligence #ExecutionIntegrity #AgenticAI #AIGovernance #SoftwareEngineering #Reproducibility #IndependentResearch #AWS #AgentCore #CedarPolicy #PolicyEvaluation
