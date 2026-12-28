# Canonical Spec v1 — Public Summary (Read-Only)

This file is a read-only public summary of the canonical design reference
for Project NAVEE. It contains only the public scope: naming, the two-tier
memory structure, and the public / non-public boundary.

## Naming

- English formal name: Rule-Governed Multi-Agent Architecture (RGMA)
- Japanese formal name: 共通ルール型マルチエージェント運用アーキテクチャ
- Nickname: NAVEE（ナビィ）

## Core structure

- Common Rule Layer (traffic rules) above transport protocols such as
  A2A / MCP: roles, canonical references, handoff contracts, and stop
  conditions are fixed in common rules so agents do not collide.
- Two-Tier Memory Architecture:
  - External Canonical DB: approved, human-auditable records only
    (read-only for workers; updated only via audited promotion).
  - Internal Working DB: isolated buffer for drafts, hypotheses, and
    intermediate transitions.
- Controlled Promotion: a record moves from the working tier to the
  canonical tier only when the version matches and audit approval is given.

## Public / non-public boundary

- Included in this public package: traffic-rule schema, two-tier memory
  reference implementation, output validation, and the paper draft.
- Excluded (non-public): upper meta-rule layers, free-region control
  logic, secrets, client data, and operational logs. These are never
  included in any file, comment, or commit message in this repository.

## Read-only rule

This summary does not replace the canonical design reference. Where this
file and the canonical reference differ, the canonical reference governs,
and this file is corrected to match it.
