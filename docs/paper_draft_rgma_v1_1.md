# Rule-Governed Multi-Agent Architecture (RGMA): A Two-Tier Memory and Common Rule Layer for Project NAVEE
**日本語副題：共通ルール型マルチエージェント運用アーキテクチャ（愛称：NAVEE／ナビィ）の設計と公開仕様**


- Version: v1.1 (Audit-Revised Draft)
- Status: Grounded in read-only canonical spec (`00_設計の正本`)


## Abstract
While communication protocols such as A2A and MCP have lowered the barrier to connecting autonomous AI agents, multi-agent systems operating over direct messaging or a single shared database still suffer from state collisions, context drift, and loss of auditability. In this paper, I formulate the Rule-Governed Multi-Agent Architecture (RGMA)—共通ルール型マルチエージェント運用アーキテクチャ, informally NAVEE（ナビィ）—and examine how a common rule layer above transport protocols paired with a two-tier memory architecture constrains write conflicts while preserving auditability. Upper meta-rule layers governing free regions are intentionally excluded from this public specification.


## 要旨
A2AやMCPなどの通信プロトコルが整備されても、単一DB共有や直接通信のままでは「状態の衝突」「文脈のドリフト」「監査性の喪失」を十分に防げないと私は考える。本稿では、通信プロトコルの上位に交通ルール層を置く共通ルール型マルチエージェント運用アーキテクチャ（RGMA／愛称：NAVEE・ナビィ）と二層記憶アーキテクチャを提案し、その設計と限界を整理する。なお、悪用や意図しない改変を防ぐため、自由領域を制御する上位メタルール層は非公開とする。


## 3. Proposed Architecture: RGMA & NAVEE
1. **Common Rule Layer（交通ルール層）**: Fixes roles, canonical references, handoff contracts, and stop conditions above A2A/MCP.
2. **Two-Tier Memory Architecture（二層記憶アーキテクチャ）**:
   - **External Canonical DB（外部正本DB）**: 確定・承認済み（approved）レコードのみを保持する監査面（例：Notion、原則読み取り専用）。
   - **Internal Working DB（内部作業用DB）**: 仮説・下書き・中間遷移を隔離するバッファ。
3. **Controlled Promotion（昇格と検証）**: Promotes only deltas that satisfy version matching and audit approval.


### Figure Captions
- **Fig. 1**: Transport layer (A2A/MCP) vs. RGMA Common Rule Layer.
- **Fig. 2**: Two-tier memory flow separating External Canonical DB (確定・承認済み／監査) and Internal Working DB (隔離バッファ).
- **Fig. 3**: Public disclosure boundary vs. withheld meta-rule layer.


## 5. Limitations, Risks, and Evaluation Criteria
- Asynchronous promotion can introduce temporary staleness; explicit version checks are required.
- Dedicated verification adds latency compared to unconstrained calls.
- Metrics: (a) overwrite/collision rate, (b) specification-to-output drift rate, (c) provenance traceability, and (d) boundary-compliance pass rate.
