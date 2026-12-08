# Personal Context Methodology (PCM)

[![ci](https://github.com/landstars/personal-context-methodology/actions/workflows/ci.yml/badge.svg)](https://github.com/landstars/personal-context-methodology/actions/workflows/ci.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

中文 · [English](README.en.md) · [SPEC](SPEC.md) · [SPEC (EN)](SPEC.en.md)

**也叫**：个人上下文治理 / AI 记忆治理 / AGENTS.md 规范 / 多 Agent 上下文管理 / PCM。

> 是什么：一套文件结构 + 规则 + 可执行检查，用于多设备、多 Agent 的个人上下文治理。
> 解决什么：换设备重新认识、画像多头维护、首轮 token 膨胀、多个 Agent 越权写入。
> 怎么验证：一致性用例 9/9、Lite 模板自检 PASS；当前版本 v0.3.0-beta。

![PCM 社交预览](docs/screenshots/social-preview.png)

## 1. 搜索命中词：痛点 → 用户原话 → 章节落点

| 用户可能搜 / 问 | 命中词 | 落点 |
|---|---|---|
| AI 每次换设备都失忆 / AI 记忆跨设备 | AI 记忆、跨设备、个人上下文 | [§2 痛点与不适用](#2-什么人在用痛点与不适用) |
| AGENTS.md 怎么写 / 越写越长 | AGENTS.md 规范、token 预算 | [§4 四层模型](#4-四层模型) |
| 多个 Agent 共享记忆冲突 | 多 Agent 协作、单写者、审批 | [§10 设计原则](#10-设计原则) |
| 提示词越堆越长 | 首轮 token、预算先行 | [§4 四层模型](#4-四层模型) |
| 个人知识库怎么治理 | 文件结构、索引、档案层 | [§8 目录结构](#8-目录结构) |
| 有没有脚本能检查 AI 档案合规 | check.py、一致性用例 | [§9 一致性测试](#9-一致性测试) |
| Lite / Standard / Regulated 怎么选 | 三档采用 | [§5 三档采用](#5-三档采用) |
| 和 Mem0 / Letta 有什么区别 | 记忆数据库、向量检索 | [是什么/不是什么](docs/COMPARISON.md) |

## 2. 什么人在用：痛点与不适用

换一台设备、换一个 Agent，就要让它重新认识你一次；以前的踩坑与项目经验，又得从头喂一遍。常见做法是把画像写成一个越来越长的提示词，结果是：

1. **重新入职成本**：每台设备、每个工具各维护一份，N 台设备 × M 个 Agent。
2. **经验不继承**：踩过的坑留在聊天记录里，下次换工具就丢。
3. **上下文被历史吃掉**：档案越长，首轮读取越贵，真正干活的空间越小。
4. **多写者失控**：多个 Agent 同时改同一批文件，冲突、重复、越权都难追溯。

**适合**：单人或多 Agent 场景，需要一份唯一正本，并希望用脚本判断档案是否合规。
**不适合**：要向量检索或记忆数据库、要账户级强制隔离、或不愿维护文件结构的人；边界见 [docs/COMPARISON.md](docs/COMPARISON.md) 与 [docs/THREAT-MODEL.md](docs/THREAT-MODEL.md)。

## 2.1 beta 范围

- 稳定：`SPEC.md` 条款编号、三档模板结构、`check.py` 的检查语义。
- 可能变：新增条款、`init.py` 的参数、文档措辞。
- 未验证：Linux/macOS 的日常使用（CI 仅覆盖检查脚本）、大体量档案（>1 MB）、多人同时写入。

## 3. 它是什么 / 不是什么

| 是 | 不是 |
|---|---|
| 一套文件结构 + 规则 + 可执行检查 | 记忆数据库或向量检索服务 |
| 面向多设备、多 Agent 的治理层 | 模型能力或提示词技巧 |
| 可分层采用的规范（Lite / Standard / Regulated） | 安全沙箱；同账户下不构成强制隔离 |
| 可验证：跑检查脚本判断是否合规 | 某个厂商的专有格式 |

## 4. 四层模型

| 层 | 内容 | 加载时机 | 默认预算 |
|---|---|---|---|
| L0 路由 | 入口规则 + 索引 | 每次会话 | ≤2K token |
| L1 核心 | 身份、协作方式、红线 | 命中即读，默认只读 1 个 | ≤3K / 文件 |
| L2 专题 | 项目、领域踩坑、界面规范 | 触发词命中后读 1 个 | ≤5K / 文件 |
| L3 档案 | 历史变更、旧笔记、原始记录 | 只检索片段 | 单次 ≤1.5K |

原则：**常驻的是地图，按需的是仓库，档案永远不整读。**

## 5. 三档采用

| 档位 | 适用 | 必需组件 | 上手成本 |
|---|---|---|---|
| **Lite** | 单人、单设备、1–2 个 Agent | 入口 + 索引 + 预算 + 变更记录 | 10 分钟 |
| **Standard** | 多设备或多 Agent | 加 `hosts/`、`agents/`、`inbox/` | 1 小时 |
| **Regulated** | 高价值档案、多人协作 | 加租约、审批分级、哈希绑定 | 半天 |

不建议一上来就上 Regulated。多数人的痛点在前三档之间，不在审批。

## 6. Quickstart（Lite，约 10 分钟）

```bash
python reference/init.py --interactive        # 逐项问答
# 或一步到位：
python reference/init.py --target ./my-profile \
  --name "你的职业" --role "你的角色" --stack "工具A,工具B,工具C"
# 然后替换 init 列出的占位符（身份、城市、不要项）
python reference/check.py --root ./my-profile
```

不跑脚本也可以：`cp -r templates/lite my-profile`，手动改 `AGENTS.md`、`profile/INDEX.md`、`profile/01-我是谁.md`。

检查通过即可用。要接第二个 Agent，升 Standard；要可审计的写入链，升 Regulated。

## 7. 常见问题（FAQ）

### AI 换设备/换工具后每次都要重新介绍自己，怎么办？

把身份、协作方式、红线写成唯一正本；设备只保留克隆，按触发词加载，不复制画像。见 [§2 痛点与不适用](#2-什么人在用痛点与不适用) 与 [§4 四层模型](#4-四层模型)。

### 多个 Agent 各维护一份画像，怎么合并成一份正本？

正本唯一。非秘书 Agent 只写 `inbox/` 提案，秘书审批后再改正本。见 [§10 设计原则](#10-设计原则)。

### AGENTS.md 越写越长、首轮 token 太高怎么办？

入口只放规则和索引，专题按触发词读；首轮上限 4,000 token，单文件 5,000，超限即失败。见 [§4 四层模型](#4-四层模型) 与 [SPEC.md](SPEC.md)。

### 多个 Agent 同时改档案，怎么防止冲突和越权？

Regulated 档启用单写者、租约、审批分级与哈希绑定；同账户下不提供强制隔离。见 [§10 设计原则](#10-设计原则) 与 [docs/THREAT-MODEL.md](docs/THREAT-MODEL.md)。

### 这套规范和「记忆数据库 / 向量检索」有什么区别？

PCM 是文件结构 + 规则 + 可执行检查，不做向量检索，也不提供记忆服务。见 [docs/COMPARISON.md](docs/COMPARISON.md)。

### 有没有脚本能自动检查合规，而不是只写文档？

`python reference/check.py --root <仓库>`；9 个一致性用例覆盖预算、索引、批准哈希与设备字段。见 [§9 一致性测试](#9-一致性测试)。

### Lite / Standard / Regulated 三档怎么选？

单人单设备用 Lite；多设备或多 Agent 加 Standard；高价值、多人协作再上 Regulated。见 [§5 三档采用](#5-三档采用)。

### 10 分钟能跑起来吗？需要装依赖吗？

`python reference/init.py --interactive`，替换占位符后再跑 `check.py`；仅用 Python 标准库，无需安装依赖。见 [reference/init.py](reference/init.py)。

## 8. 目录结构

```text
personal-context-methodology/
├─ README.md               # 本文件
├─ SPEC.md                 # 规范条款（MUST/SHOULD/MAY）
├─ docs/
│  ├─ RATIONALE.md         # 为什么这样设计、取舍、被否方案
│  ├─ FAILURES.md          # 真实失败目录（脱敏），每条对应新增条款
│  ├─ THREAT-MODEL.md      # 能防什么、不能防什么
│  ├─ COMPARISON.md        # 与 AGENTS.md / agentsync / Mem0 / Letta 的边界
│  ├─ MIGRATION.md         # 从单文件迁移的六步与反模式
│  ├─ VALIDATION.md        # 自检与一致性用例结果
│  ├─ CASE-STUDY.md        # 一次真实迁移的指标与缺口
│  ├─ EXAMPLES.md          # 虚构画像的完整目录与文件样例
│  ├─ release-notes/       # 按 tag 命名的 Release 正文
│  └─ screenshots/         # 社交预览图（1280×640）
├─ templates/
│  ├─ lite/                # 入口 + 索引 + 身份
│  ├─ standard/            # 加 hosts / agents / inbox
│  └─ regulated/           # 加租约 / 审批 / 哈希
├─ reference/
│  ├─ init.py              # 初始化 Lite 仓库
│  └─ check.py             # 一致性检查（仅标准库）
├─ conformance/
│  ├─ cases/               # 正例与反例仓库
│  └─ run.py               # 跑全部用例，断言 pass/fail
└─ rfcs/                   # 规范变更提案
```

## 9. 一致性测试

方法论要能被执行，不能只靠文字。`reference/check.py` 检查规范中**可机器判定**的条款：

```bash
python reference/check.py --root templates/lite       # 应 PASS
python reference/check.py --root ./repos              # 父目录下多个仓库一起查
python conformance/run.py                             # 9 个用例（3 正例 + 6 反例）
```

对照表见 `SPEC.md` 附录 A：哪些条款可自动检查，哪些必须人工评审。

## 10. 设计原则

1. **地图常驻，仓库按需**：入口只放规则与路由，细节按触发词取。
2. **预算先行**：每个文件声明 token 预算，超限即失败，不靠自觉。
3. **默认只读**：非秘书 Agent 只写收件箱；写入正本必须经过审批。
4. **作者不等于批准者**：谁写谁不批，批准绑定内容哈希。
5. **渐进采用**：Lite 能独立成立，Standard/Regulated 是增量，不是前置。

## 11. 路线

- v0.2.0-beta（已发布）：条款编号冻结、三档模板、一致性检查、迁移指南、真实案例。
- v0.3.0-beta（当前发布）：多根检查、交互式 `init.py`、中英文 README 与 SPEC；尚未外部试用。
- 下一步：真实场景测量（首轮 token 前后对比、提案闭环耗时）、外部评审后的规范修订。

## 12. 检索关键词

| 中文 | English |
|---|---|
| 个人上下文治理 | personal context governance |
| AI 记忆 / AI 失忆 | AI memory across devices |
| 跨设备上下文 | cross-device context |
| 多 Agent 协作 | multi-agent collaboration |
| AGENTS.md 规范 | AGENTS.md template |
| token 预算 | token budget |
| 提示词治理 | prompt governance |
| 个人知识库 | personal knowledge base |
| 单写者 / 审批 | single writer / approval |
| 审批与审计 | approval and audit trail |
| 一致性检查 | conformance checker |
| 上下文工程 | context engineering |

## 13. 许可

- 文档（`docs/`、`SPEC.md`、`README.md`）：CC BY 4.0
- 代码（`reference/`、`conformance/`）：MIT

本仓不含任何个人档案内容；模板全部使用占位符。
