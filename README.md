# Grounded DI — External Software Audit Registry

**December 26, 2026**

Grounded DI has completed 25 independent external software studies involving the following publicly available software components and repositories.

| # | Organization / Project | Software |
|---:|---|---|
| 01 | Adobe | [Content Authenticity Initiative — C2PA](https://github.com/contentauth/c2pa-python) |
| 02 | Adobe | [XMP Core for Java](https://repo.maven.apache.org/maven2/com/adobe/xmp/xmpcore/6.1.11/) |
| 03 | Alibaba | [fastjson2](https://github.com/alibaba/fastjson2) |
| 04 | Amazon Web Services | [AWS CLI](https://github.com/aws/aws-cli) |
| 05 | Apple | [Foundation Calendar](https://developer.apple.com/documentation/foundation/calendar) |
| 06 | Delta Lake | [delta-rs](https://github.com/delta-io/delta-rs) |
| 07 | Elastic | [Elasticsearch Python Client](https://github.com/elastic/elasticsearch-py) |
| 08 | GitHub | [Actions — Upload Artifact](https://github.com/actions/upload-artifact) |
| 09 | Google | [Gen AI Python SDK](https://github.com/googleapis/python-genai) |
| 10 | Google | [Protocol Buffers](https://github.com/protocolbuffers/protobuf) |
| 11 | Meta Research | [xFormers](https://github.com/facebookresearch/xformers) / [PyTorch](https://github.com/pytorch/pytorch) |
| 12 | Microsoft | [AutoGen](https://github.com/microsoft/autogen) |
| 13 | Microsoft | [PowerShell](https://github.com/PowerShell/PowerShell) |
| 14 | MongoDB | [PyMongo](https://github.com/mongodb/mongo-python-driver) |
| 15 | Oracle OpenJDK | [Java Collections](https://github.com/openjdk/jdk) |
| 16 | React Foundation | [React DOM](https://github.com/react/react) |
| 17 | Salesforce | [Tableau Hyper API](https://tableau.github.io/hyper-db/) |
| 18 | Shopify | [Liquid](https://github.com/Shopify/liquid) |
| 19 | Slack | [Python SDK](https://github.com/slackapi/python-slack-sdk) |
| 20 | Snowflake | [Python Connector](https://github.com/snowflakedb/drivers) |
| 21 | Stripe | [Python SDK](https://github.com/stripe/stripe-python) |
| 22 | Twilio | [SMS Segment Calculator](https://github.com/TwilioDevEd/message-segment-calculator) |
| 23 | Uber | [H3](https://github.com/uber/h3-py) |
| 24 | Unicode Consortium | [ICU4J](https://github.com/unicode-org/icu) |
| 25 | Vercel | [Next.js](https://github.com/vercel/next.js) |

## Inquiries

Relevant parties, project maintainers and organizational representatives are welcome to contact Grounded DI regarding the corresponding research.

**[di2bot@groundeddi.com](mailto:di2bot@groundeddi.com)**

*Inclusion in this registry does not imply a software defect, affiliation or endorsement.*

---

# DI-External-Control-Audits
Nine Grounded DI engineering audits examine how AI control systems authorize actions and preserve evidence. Browse the source analysis, local tests, findings, and release records below. 

[External Software Audit Registry · 25 studies · December 26, 2026](registry/2026-12-26/README.md)

## Public research

- [Databricks control audit — October 2026](databricks/2026-10-control-audit/README.md): public research book, machine-readable text, and release verification. The book describes bounded local tests and historical results; the complete underlying replay materials remain private.
- [GoDaddy DNS control audit — October 2026](godaddy/2026-10-control-audit/README.md): public research book, machine-readable text, and release verification. The book describes bounded local tests and historical results; the complete underlying replay materials remain private.
- [Microsoft control audit and harness hardening — October 2026](microsoft/2026-10-control-audit/README.md): public research book, machine-readable text, and release verification; related research records are linked separately.
- [Salesforce Agent Fabric control audit — October 2026](salesforce/2026-10-control-audit/README.md): public research book, machine-readable text, and release verification; historical local results and hosted-service limits are distinguished.
- [Google ADK confirmation control audit — October 2026](google/2026-10-control-audit/README.md): public research book and release verification covering bounded local callback and confirmation tests.

- [AWS AgentCore Gateway and Policy audit — October 2026](aws/2026-10-control-audit/README.md): public research book, machine-readable text, and release verification covering documented policy boundaries, Cedar source analysis, and local synthetic controls.

- [LangChain human approval control audit — October 2026](langchain/2026-10-control-audit/README.md): public research book, machine-readable text, and release verification examining documented predicate stability and local controls.

- [OpenAI Agents SDK approval audit — October 2026](openai/2026-10-control-audit/README.md): public research book, machine-readable text, and release verification examining documented approval scope and local synthetic handoff controls.

- [Anthropic hardware demo evidence audit — November 2026](anthropic/2026-11-hardware-audit/README.md): source analysis, selected evidence, machine-readable findings, and Appendix A.

Grounded DI LLC

## December 2026 — Related research

- [Mathematical Correctness Is Not Operational Reproducibility — OpenAI tensor geometry](openai/2026-12-mathematical-correctness/README.md): public research release v1.1. The finite counterexample rejects a geometric-mean flattening-rank surrogate, not OpenAI's theorem; reported replay results and evidence limits are stated in the publication record.
- [Two Zeros — NVIDIA Megatron-LM](nvidia/2026-12-two-zeros/README.md) — What a verification verdict actually establishes. Mark S. Weinstein, Grounded DI LLC. December 13, 2026. Public Research Edition. External Architecture Research / 004-NV. The findings do not establish a demonstrated training failure.
- [Machine-readable December publication index](december-2026-publications.json).

## November 2026 — External Control Audit Research

- [After the Write — GoDaddy](godaddy/2026-11-after-the-write/README.md): v0.2.38; November 26 main. The November changes improve replacement and success-path readback. Separate record actions and the early return after action failure leave a distinct recovery boundary. Rust 1.100.0; zero failures and ignored tests. Separate DI² quickstart: 158 manifest entries verified, 99 core passes, six expected reproductions in deliberately defective fixtures and 135 unit passes; these are not GoDaddy results.
- [After Approval — Google](google/2026-11-after-approval/README.md): v2.15.1. The November Enum fix improves callable confirmation rules. The reviewed original-call history check and application callback ordering remain separate from final action fidelity. Python 3.12.14, pytest 9.2.0; zero failures or skips. Relevant code and tests at v2.15.1 match the main pin; stable was compared, not separately counted as a fresh run.
- [After Handoff — OpenAI](openai/2026-11-after-handoff/README.md): v0.26.0. The report distinguishes local native-tool approval scope from ordinary function tools and documents November improvements to nested-run resume and evidence retention. Python 3.12.14, pytest 9.2.0; exit 0 on each run; scripted models and inert executors, network and subprocesses blocked.
- [When Policy Evaluation Fails — AWS / Cedar](aws/2026-11-when-policy-evaluation-fails/README.md): Cedar v4.15.0. Cedar decision and diagnostics are distinct. The reviewed AWS documentation does not establish the managed Gateway behavior for every applicable policy evaluation error. One upstream test covered four decision cases, exit 0. Assertions covered decisions, not managed tool invocation. Diagnostics established by source review.
- [After the Job Was Sent — LangChain / LangGraph](langchain/2026-11-after-the-job-was-sent/README.md): 1.2.24. Saved node and task results support normal continuation. A downstream effect and its recorded workflow result are separate events; a missing result is not proof the effect did not occur. Seven upstream cases passed; in-memory fixtures for node/task result reuse and simulated saver failure. No live downstream test.

[Machine-readable November publication index](november-2026-publications.json).

#Grounded-DI
