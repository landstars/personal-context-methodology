# 示例：一个虚构的档案仓库

> 下面的人物、项目、路径全部虚构，仅用于说明结构。可直接使用的骨架见 `templates/`。
> 规模：2 台设备、2 个 Agent、Lite + Standard 叠加，未启用审批链。

## 1. 目录树

```text
my-profile/
├─ AGENTS.md
├─ CHANGELOG.md
├─ profile/
│  ├─ INDEX.md
│  ├─ 01-我是谁.md
│  ├─ 02-我怎么工作.md
│  ├─ 03-偏好与禁忌.md
│  └─ pitfalls/
│     ├─ INDEX.md
│     └─ deploy.md
├─ hosts/
│  ├─ home-desktop-0.yaml
│  └─ work-laptop-0.yaml
├─ agents/
│  ├─ assistant@home-desktop-0.yaml
│  └─ editor@work-laptop-0.yaml
└─ inbox/
   ├─ README.md
   └─ 2026-12-07-work-laptop-0-editor-deploy-timeout.md
```

对应档位：`LAY-01..04`、`BUD-01..05`、`RTE-01..03`、`ROL-01..03`、`HOST-01..03`。

## 2. `AGENTS.md`（约 900 字符）

```markdown
# AGENTS.md

后端工程师，技术负责人，带 4 人团队；做订单与结算系统。

## 硬规则

1. 先读本文件与 `profile/INDEX.md`；按触发词读 1 个文件，不整读。
2. 结论先行；数字带口径；不确定写「待确认」。
3. 不编造版本、链接、接口字段；关键结论回文档或代码。
4. 不写密钥、token、客户数据。
5. 改生产相关文件前先备份，记回滚路径。

## 怎么加载

- 只读本文件 + 索引；首轮 ≤4K token。
```

## 3. `profile/INDEX.md`

| ID | 文件 | 一句话 | 触发词 | 加载 | 预算 | 更新 |
|---|---|---|---|---|---|---|
| P-01 | `01-我是谁.md` | 身份与技术栈 | 身份、技术栈 | always | 800 | 2026-12-07 |
| P-02 | `02-我怎么工作.md` | 协作与交付习惯 | 协作、交付 | on-demand | 1200 | 2026-12-07 |
| P-03 | `03-偏好与禁忌.md` | 红线与讨厌项 | 红线、禁忌 | on-demand | 800 | 2026-12-07 |
| P-KB | `pitfalls/INDEX.md` | 踩坑分域索引 | 报错、排障 | index | 500 | 2026-12-07 |

首轮合计约 `900 + 500 + 400 ≈ 1.8K token`，留足余量。

## 4. `profile/01-我是谁.md`

```markdown
---
title: 我是谁
summary: 身份、技术栈、协作偏好。
triggers: ["身份", "技术栈"]
load: always
budget_tokens: 800
updated: 2026-12-07
---

# 01 我是谁

- 后端工程师，技术负责人，带 4 人。
- 做订单、结算、对账；主语言 Go，数据库 PostgreSQL。
- 结论先行；不寒暄；不确定写「待确认」。
```

## 5. `profile/pitfalls/deploy.md`（专题示例）

```markdown
---
title: 部署与回滚
summary: 发布超时、灰度、回滚的判据。
triggers: ["部署", "发布", "回滚", "超时"]
load: on-demand
budget_tokens: 1500
updated: 2026-12-07
---

# 部署与回滚

- **发布超时先看连接池，不要先扩容**：症状是 P99 突增但 CPU 不高；判据：`pg_stat_activity` 等待数 > 连接池 80%；解法：调小单实例池、加超时；验证：灰度 10% 观察 10 分钟。
- **回滚必须回滚配置**：只回滚镜像会留下新配置；判据：回滚清单含配置项与开关。
```

## 6. 设备文件

```yaml
# hosts/work-laptop-0.yaml
host_id: work-laptop-0
hostname: WORK-LAPTOP-0
aliases: [old-laptop]
site: work
class: laptop
owner: demo
os: Windows 11
status: active
repos:
  profile: C:/Users/demo/my-profile
  projects: D:/projects
agents:
  - editor@work-laptop-0
notes: 移动办公；公司网络需代理。
```

## 7. Agent 清单

```yaml
# agents/editor@work-laptop-0.yaml
agent_id: editor@work-laptop-0
host_id: work-laptop-0
role: proposer
status: probation
tasks_done: 1
read: scoped
write_inbox: true
write_canonical: false
can_approve_self: false
can_change_own_lease: false
scope: [profile/, inbox/, hosts/]
budget_tokens: 8000
updated: 2026-12-07
```

## 8. 一条提案

```markdown
---
id: PROP-2026-12-07-001
date: 2026-12-07
host: work-laptop-0
agent: editor
role: proposer
type: new-fact
confidence: verified
status: open
target: profile/pitfalls/deploy.md
---

## 事实
发布超时的第一判据应看连接池等待，而不是 CPU。

## 证据
2026-12-07 灰度实例 `pg_stat_activity` 等待 37/40，CPU 21%。

## 建议改动
在 `deploy.md` 追加一条判据与验证方式。

## 影响
只增一条；不改红线。
```

## 9. 读法演示

| 任务 | 读什么 | 估算 |
|---|---|---|
| “帮我改个文案” | `AGENTS` + `INDEX` + `01` | ~1.8K token |
| “发布超时怎么查” | 上者 + `pitfalls/INDEX` + `deploy.md` | ~2.5K token |
| “上周改了什么” | `CHANGELOG` 片段 | ~0.3K token |

对比：把全部内容塞进一个文件，同样任务要 8–12K token，且随历史增长继续上涨。

## 10. 这个示例刻意没做的事

- 没有审批链：单人不需要；需要时叠加 `templates/regulated`。
- 没有向量检索：1 万字符以内，索引足够。
- 没有把项目进度写进档案：项目详情应在项目库，档案只留触发词与指针。
