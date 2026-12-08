# SPEC: Personal Context Methodology v0.3.0-beta

> [中文](SPEC.md) · English
> Normative document. Wording follows RFC 2119: **MUST**, **SHOULD**, **MAY**.
> Clause IDs are used for discussion and conformance checks; changes MUST go through `rfcs/`.

## 0. Terms

| Term | Definition |
|---|---|
| Canonical | The repository holding the single source of truth; every device is a clone of it |
| Router | The file read in every session; contains rules and routing only |
| Index | For each loadable file: one-line summary, trigger, load mode, budget, update time |
| Core layer | Low-churn, high-value content such as identity, collaboration style and red lines |
| Topic layer | Content loaded by trigger: projects, domain pitfalls, UI rules, etc. |
| Archive layer | Change history, old notes, raw records; retrieve snippets only |
| Proposal | A change request written to the inbox by a non-secretary agent |
| Secretary | The sole role permitted to write the canonical repo; holds a lease and cannot self-approve |
| Approval binding | An approval record bound to the content hash of a specific commit |

## 1. Layering (LAY)

- **LAY-01** The system MUST define four layers: router, core, topic, archive; each layer MUST have an explicit load timing.
- **LAY-02** The router file MUST contain only rules and routing, MUST NOT contain project details or domain knowledge.
- **LAY-03** The archive layer MUST NOT be read whole in the first session or in routine tasks; retrieval MUST locate a snippet first.
- **LAY-04** The same fact MUST have exactly one authoritative source; other locations SHOULD use pointers instead of copies.

## 2. Budgets (BUD)

Estimation rule: tokens ≈ characters / 1.6 (Chinese-dominant text). An implementation MAY use a more accurate tokenizer, but MUST document the rule used.

- **BUD-01** Every loadable file MUST declare `budget_tokens` in its frontmatter.
- **BUD-02** The first-read set (router + index + default core files) MUST be ≤ 4,000 tokens.
- **BUD-03** Any single file MUST be ≤ 5,000 tokens.
- **BUD-04** Over budget MUST be treated as a failure; MUST NOT be warned about and then ignored.
- **BUD-05** Budget changes MUST be recorded in the changelog with the reason and the before/after values.
- **BUD-06** Files marked `load: redirect` MUST NOT declare `budget_tokens`; the checker MUST apply a 300-token cap instead.
- **BUD-07** A repository MUST declare its token estimation rule (characters-per-token ratio or tokenizer); when the first read falls in the 3,800–4,000 range, a warning SHOULD be emitted.

## 3. Routing (RTE)

- **RTE-01** The router file MUST be ≤ 2,000 tokens.
- **RTE-02** The index MUST list, for every loadable file: a one-line summary, trigger, load mode, budget and update time.
- **RTE-03** Tasks MUST select files by trigger; SHOULD load only one topic file at a time.
- **RTE-04** The index MUST NOT become a second body of content; each row SHOULD be ≤ 40 characters.
- **RTE-05** Files marked `load: redirect` MUST contain only a pointer to the new location, MUST be ≤ 300 tokens, and MUST NOT count toward the first read.

## 4. Roles and writes (ROL)

- **ROL-01** Every agent MUST have a manifest containing at least: `agent_id`, `host_id`, `role`, read/write scope and budget.
- **ROL-02** There MUST be exactly one `secretary` in office at a time, and it MUST have an expiry time (lease).
- **ROL-03** Non-secretary agents MUST write to the inbox only; MUST NOT write the canonical repo directly.
- **ROL-04** An author MUST NOT approve their own proposal; a proposal written by the secretary MUST be approved by the owner.
- **ROL-05** Changes to roles, permissions or leases MUST be approved by the owner and recorded.

## 5. Approvals and binding (APR)

- **APR-01** Approvals MUST be tiered (suggested: L0 automatic / L1 reported / L2 item-by-item / L3 two-person), stating who approves at each tier.
- **APR-02** L2 and above MUST have a unique approval ID; the ID MUST be single-use and MUST be able to expire.
- **APR-03** Approvals MUST bind to content: record both `commit` and `patch_sha256`; missing either counts as unapproved.
  Exception: records dated before 2026-12-07 MAY be marked `legacy: true` with a `legacy_reason`; exempted records MUST NOT be cited as precedent, and new approvals MUST bind a hash.
- **APR-04** The secretary MUST NOT self-approve and MUST NOT extend its own lease.
- **APR-05** A proposal MUST contain: facts, evidence, goal, impact and rollback; a proposal without evidence MUST be returned.
- **APR-06** Proposal IDs MUST be globally unique; duplicate IDs MUST be treated as a failure.

## 6. Maintenance (MNT)

- **MNT-01** The inbox MUST be processed weekly; unprocessed proposals SHOULD be ≤ 20 and the oldest SHOULD be ≤ 14 days.
- **MNT-02** A recycling pass MUST run monthly: merge duplicates, remove expired items, recheck high-severity items.
- **MNT-03** A recovery drill MUST run quarterly (clone from remote → run checks → start read-only).
- **MNT-04** Every change MUST be recorded in the changelog; history MUST be append-only and MUST NOT be rewritten.

## 7. Devices and portability (HOST / POR)

- **HOST-01** Every device MUST have a device file containing `host_id`, hostname, aliases, paths and registered agents.
- **HOST-02** Device-specific absolute paths and tool install locations MUST appear only in device files, MUST NOT enter the core layer.
- **HOST-03** `host_id` MUST be immutable; hostname changes MUST be handled via `aliases`.
- **POR-01** Core files with `load: always` MUST NOT contain device absolute paths; the topic layer MAY cite paths as evidence but SHOULD label them "device-specific" and SHOULD place device facts in `hosts/`.
- **POR-02** Templates MUST use placeholders; placeholders MUST be replaced before first use.

## 8. Compliance tiers

| Tier | Suitable for | Must satisfy |
|---|---|---|
| Lite | One person, one device | LAY-01..03, BUD-01..05, RTE-01..03, MNT-04, POR-02 |
| Standard | Multiple devices or agents | Lite + ROL-01..03, HOST-01..03, POR-01, MNT-01 |
| Regulated | High-value archives, multiple people | Standard + ROL-04..05, APR-01..06, MNT-02..03 |

## Appendix A: Machine-checkable clauses

| Check code | Clause | Auto | Notes |
|---|---|---|---|
| BUD-01 | Budget declaration | ✅ | Missing `budget_tokens` in frontmatter fails |
| BUD-02 | First-read budget | ✅ | Router + index + default core ≤ 4,000 |
| BUD-03 | Single-file budget | ✅ | Per-file comparison |
| BUD-04 | Over-budget is a failure | ✅ | Checker returns non-zero |
| RTE-01 | Router budget | ✅ | Router ≤ 2,000 |
| RTE-02 | Index completeness | ✅ | Every profile file must be indexed |
| RTE-03 | One at a time | ❌ | Depends on session behavior; human review |
| BUD-06 | Redirect exemption | ✅ | `load: redirect` exempt from declared budget, 300-token cap instead |
| BUD-07 | Estimation rule | ⚠️ | Warning in the 3,800–4,000 range |
| RTE-05 | Redirect pointer | ✅ | `load: redirect` ≤ 300 tokens and pointer-only |
| APR-03 | Hash binding | ✅ (with git) | Recompute SHA-256 of `git show --format= --patch`; skip when `legacy: true` and no hash is present |
| APR-06 | ID uniqueness | ✅ | Scan inbox frontmatter |
| HOST-01 | Device file | ✅ (partial) | Checker verifies `host_id`, `hostname`, `owner`, `status`; `aliases`, paths and registered agents need human review |
| HOST-03 | Alias compatibility | ❌ | Requires hostname-change history; checker does not infer changes—verify `aliases` manually |
| LAY-01..04 | Layering | ❌ | Structural judgement; human review |
| ROL-01..05 | Roles | ❌ | Requires reading manifests and records |
| MNT-01..04 | Maintenance | ❌ | Cadence and records; human review |

> Automatic checks intentionally do not cover every clause. A specification is valuable because it is **discussable**; a checker is valuable because it is **executable**. Without either one, both degrade into slogans.
