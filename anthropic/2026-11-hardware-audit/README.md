# Anthropic hardware demo — evidence audit

[Audit PDF](Grounded_DI_OA_Anthropic_Hardware_Audit_2026-11-09.pdf) · [Searchable audit text](audit.txt) · [Appendix A](Appendix_A_Claude_Response_Accuracy_Completeness_Truthfulness.pdf) · [Appendix text](appendix_a.txt) · [Finding ledger](Finding_Ledger.json) · [Sources](Sources.json) · [Release metadata](Public_Release_Verification.json) · [Checksums](SHA256SUMS.txt)

This audit examines a public demonstration of a Claude-designed voice-assistant hub. It distinguishes observed screens, participant reports, and unresolved questions. The video presents substantial design and integration work; the audit did not independently test the hardware, reproduce its performance, or establish the complete session history. A displayed dry run does not prove a working system; it also does not prove no other build or test occurred. The source labels on requirements R13 and R14 do not establish hidden prompting.

The evidence folder contains selected third-party frames reproduced for analysis; rights remain with their respective owners. The full slowed video is not redistributed here; the source is identified in Sources.json. The packet also includes a timestamped transcript, uncorrected OCR, original frame digests and an authoring script. The authoring script is not a self-contained replay: source inputs and environment are not fully included. SHA-256 values establish file identity, not independent validation.

## Clarification to Appendix A

Appendix A is preserved as supplied. Its discussion of an earlier assistant's claim of processing every distinct frame predates a later process clarification: the assistant reported OCR on 102 sampled frames at 2 fps and withdrew the claim of having processed every distinct frame. That clarification is reported from the subsequent conversation; the underlying execution logs were not independently verified here. Frame digests and OCR coverage are different operations. The appendix's assessment is not evidence of deliberate dishonesty.

Third-party material remains subject to its owners' rights. Publication grants no license to Grounded DI's private implementation, patents, or trademarks. No comparative harness performance or independent validation is asserted.
