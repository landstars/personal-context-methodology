# Personal Context Methodology (PCM)

[![ci](https://github.com/landstars/personal-context-methodology/actions/workflows/ci.yml/badge.svg)](https://github.com/landstars/personal-context-methodology/actions/workflows/ci.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[中文](README.md) · English · [SPEC](SPEC.md) · [SPEC (EN)](SPEC.en.md)

> Status: **v0.3.0-beta** (released); previous release **v0.2.0-beta**. CI covers ubuntu and windows. No external users yet.
> One line: a governance layer for personal context across devices and agents — **budgets, single writer, approvals, auditability**.

![PCM social preview](docs/screenshots/social-preview.png)

## 1. The problem

Every new device or agent needs to learn who you are again. Past project lessons get re-fed from scratch. The usual fix — one ever-growing prompt — leads to:

1. **Re-onboarding cost**: one copy per device and per tool, N devices × M agents.
2. **Lessons not inherited**: pitfalls stay in chat history and vanish with the next tool.
3. **Context eaten by history**: the longer the profile, the more expensive the first read, the less room left for actual work.
4. **Concurrent writers**: multiple agents editing the same files; conflicts, duplicates and privilege creep are hard to trace.

## 2. What it is / is not

| Is | Is not |
|---|---|
| A file structure + rules + executable checks | A memory database or vector retrieval service |
| A governance layer for multi-device, multi-agent setups | A model capability or prompt trick |
| A tiered spec (Lite / Standard / Regulated) | A security sandbox; same-account isolation is not provided |
| Verifiable: run the checker to judge compliance | A vendor-specific format |

## 3. Four layers

| Layer | Content | When loaded | Budget |
|---|---|---|---|
| L0 router | Entry rules + index | Every session | ≤2K tokens |
| L1 core | Identity, collaboration, red lines | On demand, one file | ≤3K per file |
| L2 topics | Projects, domain pitfalls, UI rules | Triggered, one file | ≤5K per file |
| L3 archive | Changelogs, old notes, raw records | Snippet retrieval only | ≤1.5K per lookup |

Principle: **the map is always present; the warehouse is on demand; the archive is never read whole.**

## 4. Three tiers

| Tier | Who | Required pieces | Setup |
|---|---|---|---|
| **Lite** | One person, one device, 1–2 agents | Entry + index + budgets + changelog | 10 minutes |
| **Standard** | Multiple devices or agents | Adds `hosts/`, `agents/`, `inbox/` | 1 hour |
| **Regulated** | High-value profile, multiple people | Adds lease, approval levels, hash binding | Half a day |

Do not start at Regulated. Most pain is solved by Lite or Standard.

## 5. Quickstart (Lite, ~10 minutes)

```bash
python reference/init.py --interactive
# or non-interactive:
python reference/init.py --target ./my-profile \
  --name "Backend engineer" --role "Tech lead" --stack "Go,PostgreSQL,Redis"
python reference/check.py --root ./my-profile
```

Without the script: `cp -r templates/lite my-profile`, then edit `AGENTS.md`, `profile/INDEX.md`, `profile/01-*.md`.

## 6. Repository layout

```text
README.md / README.en.md      entry docs
SPEC.md                       normative clauses (RFC 2119)
docs/                         rationale, failures, threat model, comparison,
                              migration, validation, case study, examples
templates/lite                complete minimal repo
templates/standard            overlay: hosts, agents, inbox
templates/regulated           overlay: lease, approvals, hash binding
reference/init.py             scaffold a Lite repo
reference/check.py            conformance checker (stdlib only)
conformance/                  positive and negative fixtures
rfcs/                         spec change proposals
```

## 7. Conformance

```bash
python reference/check.py --root templates/lite   # should pass
python reference/check.py --root ./repos          # several repos under a parent dir
python conformance/run.py                         # 9 fixtures
```

`SPEC.md` appendix A maps every machine-checkable clause to a check code. Clauses that need human judgement are marked explicitly.

## 8. Design principles

1. **Map always, warehouse on demand**: the entry holds rules and routing only.
2. **Budget as a gate**: every file declares a budget; over-budget is a failure, not a warning.
3. **Read-only by default**: non-secretary agents write to the inbox only.
4. **Author is not approver**: approvals bind to a content hash.
5. **Progressive adoption**: Lite stands alone; Standard and Regulated are increments.

## 9. Roadmap

- v0.2.0-beta (released): frozen clause IDs, three tiers, checker, 9 fixtures, CI, migration guide, case study.
- v0.3.0-beta (released): multi-root checking, interactive init, bilingual README and SPEC; no external trial yet.
- Next: measured case studies (first-read tokens, proposal cycle time), spec revision after external review.

## 10. License

Docs: CC BY 4.0. Code: MIT. Templates contain no personal data.
