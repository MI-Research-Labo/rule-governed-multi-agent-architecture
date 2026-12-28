# Rule-Governed Multi-Agent Architecture (RGMA) — Project NAVEE


**共通ルール型マルチエージェント運用アーキテクチャ（愛称：NAVEE／ナビィ）**


A governance-first reference package for multi-agent workflows built above transport layers (e.g., A2A / MCP).
It pairs a **Common Rule Layer (traffic rules)** with a **Two-Tier Memory Architecture**:
- **External Canonical DB** (e.g., Notion): approved, human-auditable records (read-only for workers; updated only via audited promotion).
- **Internal Working DB**: isolated buffer for drafts, hypotheses, and intermediate transitions.


## Repository Layout
- `docs/canonical_spec_v1.md` — Read-only canonical reference
- `docs/paper_draft_rgma_v1_1.md` — Bilingual paper draft (v1.1)
- `rules/traffic_rules_v1.json` — Traffic-rule schema and promotion policy
- `src/two_tier_memory.py` — Minimal two-tier memory and promotion check
- `src/validate_output.py` — Forbidden-term and boundary scanner
- `CITATION.cff` — Citation metadata (v1.1.0)
- `.zenodo.json` — Zenodo archive metadata
- `LICENSE` — MIT License


## Scope & Security Boundary
- **Included**: Traffic-rule schema, read-only canonical lock check, two-tier promotion reference, output validation.
- **Excluded (Non-Public)**: Upper meta-rule layers, free-region control logic, secrets, client data, operational logs.


## Quick Start
python src/two_tier_memory.py
python src/validate_output.py
