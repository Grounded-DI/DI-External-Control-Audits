# After Approval
What Google ADK Confirms and What the Tool Receives

**Author:** Mark S. Weinstein
**Organization:** Grounded DI LLC
**Research date:** 2026-11-26
**Publication date:** 2026-11-27
**Edition:** Independent research; source PDF preserved unchanged.

## Artifacts
- [Original PDF](<After Approval.pdf>) (9 pages; SHA-256 `0b172b52f7ce92c609d4dd3787e2265089ace5f9ac4289462a196215ebb3f29c`)
- [Machine-readable text](<After Approval.txt>) (page-labeled extraction; PDF controls visual layout, tables and diagrams)
- [Structured findings](findings.json)
- [Source register](sources.json)
- [Release verification](Public_Release_Verification.json)
- [Checksums](SHA256SUMS.txt) (excludes itself)

## Research question
Does the effective action remain within the reviewed authorization?

## Software and pinned sources
Google ADK Python; v2.15.1.
Upstream repository: https://github.com/google/adk-python
- baseline: [`4c66a009106cbb855a79f4dc7383712057212e1e`](https://github.com/google/adk-python/commit/4c66a009106cbb855a79f4dc7383712057212e1e)
- main: [`03725e8c67ca27b2c07569797a0c18e867e0b217`](https://github.com/google/adk-python/commit/03725e8c67ca27b2c07569797a0c18e867e0b217)
- stable: [`4798b7fe4c2a41134b3d9cea1e3986a7d04211b6`](https://github.com/google/adk-python/commit/4798b7fe4c2a41134b3d9cea1e3986a7d04211b6)

## Executive summary
The November Enum fix improves callable confirmation rules. The reviewed original-call history check and application callback ordering remain separate from final action fidelity.

## Material findings
- **NOV-01 — REMAINS:** The reviewed history check precedes application callbacks; the report identifies a separate effective-argument fidelity boundary. (PDF pp. 2, 3, 4, 9). Depends on application configuration; combined October scenarios not rerun.
- **NOV-02 — UPSTREAM_IMPROVEMENT:** The Enum patch restores expected underlying values for callable confirmation rules on the default validation path. (PDF pp. 5). Validation-enabled behavior differs; not a change to the separate approval-fidelity boundary.
- **NOV-04 — HISTORICAL:** October inert-tool and callback observations are historical evidence. (PDF pp. 4, 6). The combined October cases were not rerun end to end.
- **NOV-05 — UNRESOLVED:** Chronology documents the later Enum correction, without attribution to Grounded DI. (PDF pp. 7). No causal claim.
- **NOV-06 — UNVERIFIED:** Managed deployments and actual reviewer interfaces are outside scope. (PDF pp. 6). Local open-source SDK only.

## Favorable controls
- Upstream tests cover unchanged approval and rejection and original-call history mismatch controls. Component tests, not fresh combined scenario reproduction.

## Reported verification results
| Revision | Reported passes |
|---|---:|
| `4c66a00` | 162 |
| `03725e8` | 187 |

Python 3.12.14, pytest 9.2.0; zero failures or skips. Relevant code and tests at v2.15.1 match the main pin; stable was compared, not separately counted as a fresh run.
These are reported results in the source PDF, not tests rerun for publication.

## Upstream improvements and public chronology
October 28 publication; November 6 Enum patch and v2.14.0 release (November 7 UTC); November 26 follow-up. No attribution established.

## Remaining limitations
No independent production verification or new replay is established by this publication package. See the finding-specific limitations above. No vendor certification, exploitation finding or attribution of vendor changes is implied.

## Practical engineering implications
Bind approval to material effective inputs and obtain a fresh decision on material change.

## Source references
See [sources.json](sources.json) for the full extracted public hyperlink register and the PDF source register. HTTP reachability outcomes are recorded in sources.json; reachability does not verify substantive claims.

## Related Grounded DI research
- [October 2026 control audit](../../google/2026-10-control-audit/README.md) (related research; not necessarily the same control boundary).

## Artifact integrity
Original PDF bytes are preserved, including embedded metadata and content credentials if present. Checksums establish byte identity, not technical correctness, authorship or independent reproduction. The PDF governs visual layout; text extraction may alter table reading order and omit graphical content.

## Citation
Mark S. Weinstein. *After Approval: What Google ADK Confirms and What the Tool Receives.* Grounded DI LLC, 2026-11-26.
https://github.com/Grounded-DI/DI-External-Control-Audits

## Keywords and hashtags
GroundedDI, DeterministicIntelligence, ExecutionIntegrity, AgenticAI, AIGovernance, SoftwareEngineering, Reproducibility, IndependentResearch, GoogleADK, HumanInTheLoop, ToolConfirmation, Authorization
#GroundedDI #DeterministicIntelligence #ExecutionIntegrity #AgenticAI #AIGovernance #SoftwareEngineering #Reproducibility #IndependentResearch #GoogleADK #HumanInTheLoop #ToolConfirmation #Authorization
