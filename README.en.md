# Personal Context Methodology (PCM)

[![ci](https://github.com/landstars/personal-context-methodology/actions/workflows/ci.yml/badge.svg)](https://github.com/landstars/personal-context-methodology/actions/workflows/ci.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[中文](README.md) · English · [SPEC](SPEC.md) · [SPEC (EN)](SPEC.en.md)

**Also known as**: personal context governance / AI memory governance / AGENTS.md spec / multi-agent context management / PCM.

> What it is: a file structure + rules + executable checks for personal context governance across devices and agents.
> What it solves: re-onboarding on every device, duplicated profiles, first-read token bloat, and unauthorized writes by multiple agents.
> How to verify: 9/9 conformance fixtures, Lite template self-check PASS; current version v0.3.0-beta.

![PCM social preview](docs/screenshots/social-preview.png)

## 1. Search terms: pain → user phrasing → where to look

| User may search / ask | Hit terms | Where to look |
|---|---|---|
| AI forgets me on every new device / AI memory across devices | AI memory, cross-device, personal context | [§2 Who it is for](#2-who-it-is-for-pain-points-and-limits) |
| How to write AGENTS.md / it keeps growing | AGENTS.md spec, token budget | [§4 Four layers](#4-four-layers) |
| Multiple agents conflict over shared memory | multi-agent context, single writer, approval | [§10 Design principles](#10-design-principles) |
| Prompt keeps getting longer | first-read tokens, budget first | [§4 Four layers](#4-four-layers) |
| How to govern a personal knowledge base | file structure, index, archive layer | [§8 Repository layout](#8-repository-layout) |
| Is there a script to check AI profile compliance | check.py, conformance fixtures | [§9 Conformance](#9-conformance) |
| Lite / Standard / Regulated: which one | three tiers | [§5 Three tiers](#5-three-tiers) |
| How is this different from Mem0 / Letta | memory database, vector retrieval | [What it is / is not](docs/COMPARISON.md) |

## 2. Who it is for: pain points and limits

Every new device or agent needs to learn who you are again. Past project lessons get re-fed from scratch. The usual fix — one ever-growing prompt — leads to:

1. **Re-onboarding cost**: one copy per device and per tool, N devices × M agents.
2. **Lessons not inherited**: pitfalls stay in chat history and vanish with the next tool.
3. **Context eaten by history**: the longer the profile, the more expensive the first read, the less room left for actual work.
4. **Concurrent writers**: multiple agents editing the same files; conflicts, duplicates and privilege creep are hard to trace.

**Good fit**: one person or a small set of agents needing one canonical profile and script-based compliance checks.
**Not a fit**: if you need vector retrieval or a memory database, account-level isolation, or zero file maintenance. See [docs/COMPARISON.md](docs/COMPARISON.md) and [docs/THREAT-MODEL.md](docs/THREAT-MODEL.md).

## 2.1 Beta scope

- Stable: `SPEC.md` clause IDs, the three-tier template structure, and `check.py` semantics.
- May change: new clauses, `init.py` arguments, wording.
- Unverified: daily use on Linux/macOS (CI only covers the checkers), large profiles (>1 MB), simultaneous writes by several people.

## 3. What it is / is not

| Is | Is not |
|---|---|
| A file structure + rules + executable checks | A memory database or vector retrieval service |
| A governance layer for multi-device, multi-agent setups | A model capability or prompt trick |
| A tiered spec (Lite / Standard / Regulated) | A security sandbox; same-account isolation is not provided |
| Verifiable: run the checker to judge compliance | A vendor-specific format |

## 4. Four layers

| Layer | Content | When loaded | Budget |
|---|---|---|---|
| L0 router | Entry rules + index | Every session | ≤2K tokens |
| L1 core | Identity, collaboration, red lines | On demand, one file | ≤3K per file |
| L2 topics | Projects, domain pitfalls, UI rules | Triggered, one file | ≤5K per file |
| L3 archive | Changelogs, old notes, raw records | Snippet retrieval only | ≤1.5K per lookup |

Principle: **the map is always present; the warehouse is on demand; the archive is never read whole.**

## 5. Three tiers

| Tier | Who | Required pieces | Setup |
|---|---|---|---|
| **Lite** | One person, one device, 1–2 agents | Entry + index + budgets + changelog | 10 minutes |
| **Standard** | Multiple devices or agents | Adds `hosts/`, `agents/`, `inbox/` | 1 hour |
| **Regulated** | High-value profile, multiple people | Adds lease, approval levels, hash binding | Half a day |

Do not start at Regulated. Most pain is solved by Lite or Standard.

## 6. Quickstart (Lite, ~10 minutes)

```bash
python reference/init.py --interactive
# or non-interactive:
python reference/init.py --target ./my-profile \
  --name "Backend engineer" --role "Tech lead" --stack "Go,PostgreSQL,Redis"
python reference/check.py --root ./my-profile
```

Without the script: `cp -r templates/lite my-profile`, then edit `AGENTS.md`, `profile/INDEX.md`, `profile/01-*.md`.

## 7. FAQ

### How do I stop re-introducing myself to AI on every new device?

Keep identity, collaboration rules and red lines in one canonical profile; devices hold clones and load by trigger, not copies. See [§2](#2-who-it-is-for-pain-points-and-limits) and [§4](#4-four-layers).

### Several agents each keep their own profile. How do I merge them into one source of truth?

There is one canonical profile. Non-secretary agents write proposals to `inbox/` only; the secretary applies approved changes. See [§10](#10-design-principles).

### AGENTS.md keeps growing and the first read is too expensive. What now?

The router holds rules and routing only; topics load on trigger. First read ≤ 4,000 tokens and per-file ≤ 5,000; over budget fails. See [§4](#4-four-layers) and [SPEC.md](SPEC.md).

### How do I prevent conflicts and unauthorized writes when several agents edit the same profile?

Regulated tier adds a single writer, lease, approval levels and hash binding. Same-account isolation is not provided. See [§10](#10-design-principles) and [docs/THREAT-MODEL.md](docs/THREAT-MODEL.md).

### How is this different from a memory database or vector retrieval?

PCM is a file structure + rules + executable checks. It is not a vector store or a memory service. See [docs/COMPARISON.md](docs/COMPARISON.md).

### Is there a script that checks compliance instead of just writing rules?

`python reference/check.py --root <repo>`; 9 fixtures cover budgets, indexes, approval hashes and host fields. See [§9](#9-conformance).

### Lite, Standard or Regulated — which tier should I pick?

Lite for one person and one device; Standard for multiple devices or agents; Regulated for high-value profiles with multiple people. See [§5](#5-three-tiers).

### Can I get started in 10 minutes? Any dependencies to install?

Run `python reference/init.py --interactive`, replace the placeholders, then run `check.py`. Python standard library only. See [reference/init.py](reference/init.py).

## 8. Repository layout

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

## 9. Conformance

```bash
python reference/check.py --root templates/lite   # should pass
python reference/check.py --root ./repos          # several repos under a parent dir
python conformance/run.py                         # 9 fixtures
```

`SPEC.md` appendix A maps every machine-checkable clause to a check code. Clauses that need human judgement are marked explicitly.

## 10. Design principles

1. **Map always, warehouse on demand**: the entry holds rules and routing only.
2. **Budget as a gate**: every file declares a budget; over-budget is a failure, not a warning.
3. **Read-only by default**: non-secretary agents write to the inbox only.
4. **Author is not approver**: approvals bind to a content hash.
5. **Progressive adoption**: Lite stands alone; Standard and Regulated are increments.

## 11. Roadmap

- v0.2.0-beta (released): frozen clause IDs, three tiers, checker, 9 fixtures, CI, migration guide, case study.
- v0.3.0-beta (released): multi-root checking, interactive init, bilingual README and SPEC; no external trial yet.
- Next: measured case studies (first-read tokens, proposal cycle time), spec revision after external review.

## 12. Search keywords

| English | 中文 |
|---|---|
| personal context governance | 个人上下文治理 |
| AI memory across devices | AI 记忆 / AI 失忆 |
| cross-device context | 跨设备上下文 |
| multi-agent collaboration | 多 Agent 协作 |
| AGENTS.md template | AGENTS.md 规范 |
| token budget | token 预算 |
| prompt governance | 提示词治理 |
| personal knowledge base | 个人知识库 |
| single writer / approval | 单写者 / 审批 |
| approval and audit trail | 审批与审计 |
| conformance checker | 一致性检查 |
| context engineering | 上下文工程 |

## 13. License

Docs: CC BY 4.0. Code: MIT. Templates contain no personal data.
