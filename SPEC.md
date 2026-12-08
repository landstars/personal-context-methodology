# SPEC：Personal Context Methodology v0.3.0-beta

> 中文 · [English](SPEC.en.md)
> 规范性文档。措辞按 RFC 2119：**MUST** = 必须，**SHOULD** = 建议，**MAY** = 可选。
> 条款编号用于讨论与一致性检查；变更须走 `rfcs/`。

## 0. 术语

| 术语 | 定义 |
|---|---|
| 正本（canonical） | 唯一事实源所在的仓库；所有设备都是它的克隆 |
| 入口（router） | 每次会话必读的文件，只放规则与索引 |
| 索引（index） | 每个可加载文件的一句话、触发词、预算、更新时间 |
| 核心层 | 身份、协作方式、红线等低频变化、高价值内容 |
| 专题层 | 项目、领域踩坑、界面规范等按触发词加载的内容 |
| 档案层 | 历史变更、旧笔记、原始记录，只检索不整读 |
| 提案（proposal） | 非秘书 Agent 写入收件箱的变更请求 |
| 秘书（secretary） | 唯一有权写正本的角色，持租约、不能自批 |
| 批准绑定 | 批准记录与具体提交内容的哈希绑定 |

## 1. 分层（LAY）

- **LAY-01** 系统 MUST 划分四层：路由、核心、专题、档案；每层 MUST 有明确的加载时机。
- **LAY-02** 入口文件 MUST 只包含规则与路由，MUST NOT 包含项目细节或领域知识。
- **LAY-03** 档案层 MUST NOT 在首轮加载或常规任务中整读；检索 MUST 先定位片段。
- **LAY-04** 同一事实 MUST 只有一处权威来源；其他位置 SHOULD 使用指针而非副本。

## 2. 预算（BUD）

估算口径：token ≈ 字符数 / 1.6（中文为主）。实现 MAY 用更精确的分词器，但 MUST 在文档中写清口径。

- **BUD-01** 每个可加载文件 MUST 在 frontmatter 声明 `budget_tokens`。
- **BUD-02** 首轮加载集合（入口 + 索引 + 默认核心文件）MUST ≤ 4,000 token。
- **BUD-03** 任意单文件 MUST ≤ 5,000 token。
- **BUD-04** 超出预算 MUST 判定为失败；MUST NOT 只给警告后继续。
- **BUD-05** 预算变更 MUST 记入变更日志，并写明理由与前后数值。
- **BUD-06** 标记 `load: redirect` 的文件 MUST NOT 声明 `budget_tokens`；检查器 MUST 以 300 token 为上限替代。
- **BUD-07** 仓库 MUST 声明 token 估算口径（字符/token 比值或分词器）；首轮落在 3,800–4,000 区间时 SHOULD 给出 warning。

## 3. 路由（RTE）

- **RTE-01** 入口文件 MUST ≤ 2,000 token。
- **RTE-02** 索引 MUST 列出每个可加载文件的：一句话、触发词、加载方式、预算、更新时间。
- **RTE-03** 任务 MUST 按触发词选择文件；SHOULD 一次只加载 1 个专题文件。
- **RTE-04** 索引 MUST NOT 成为第二份正文；每行 SHOULD ≤ 40 字。
- **RTE-05** 标记 `load: redirect` 的文件 MUST 只包含指向新位置的指针，MUST ≤300 token，且 MUST NOT 计入首轮加载。

## 4. 角色与写入（ROL）

- **ROL-01** 每个 Agent MUST 有清单，至少含：`agent_id`、`host_id`、`role`、读写范围、预算。
- **ROL-02** 同一时刻 MUST 只有一个 `secretary` 在任，且 MUST 有到期时间（租约）。
- **ROL-03** 非秘书 Agent MUST 只写收件箱；MUST NOT 直接写正本。
- **ROL-04** 作者 MUST NOT 批准自己的提案；秘书自写的提案 MUST 由 owner 批准。
- **ROL-05** 角色、权限、租约的变更 MUST 由 owner 批准并留记录。

## 5. 审批与绑定（APR）

- **APR-01** 审批 MUST 分级（建议 L0 自动 / L1 报备 / L2 逐条 / L3 双人），并写明每级谁批。
- **APR-02** L2 及以上 MUST 有唯一批准号；批准号 MUST 一次性、MUST 可过期。
- **APR-03** 批准 MUST 绑定内容：记录 `commit` 与 `patch_sha256`，缺一视为未批准。
  例外：2026-12-07 之前的记录 MAY 标 `legacy: true` 并写 `legacy_reason`；豁免记录 MUST NOT 被引用为先例，新批准 MUST 绑定哈希。
- **APR-04** 秘书 MUST NOT 自批、MUST NOT 自行延长租约。
- **APR-05** 提案 MUST 含：事实、证据、目标、影响、回滚；缺证据的提案 MUST 退回。
- **APR-06** 提案 ID MUST 全局唯一；重复 ID MUST 判定为失败。

## 6. 维护（MNT）

- **MNT-01** 每周 MUST 处理收件箱；未处理提案 SHOULD ≤ 20 条，最老 SHOULD ≤ 14 天。
- **MNT-02** 每月 MUST 做一次回收：合并重复、删除过期、复核高严重度条目。
- **MNT-03** 每季度 MUST 做一次恢复演练（从远端克隆 → 检查 → 只读启动）。
- **MNT-04** 每次变更 MUST 记入变更日志；历史记录 MUST 只追加，不改写。

## 7. 设备与可移植（HOST / POR）

- **HOST-01** 每台设备 MUST 有一个设备文件，含 `host_id`、主机名、别名、路径、已登记 Agent。
- **HOST-02** 设备相关的绝对路径、工具安装位置 MUST 只写在设备文件中，MUST NOT 进核心层。
- **HOST-03** `host_id` MUST 不可变；主机名变化 MUST 通过 `aliases` 兼容。
- **POR-01** `load: always` 的核心文件 MUST NOT 含设备绝对路径；专题层 MAY 引用路径作为证据，但 SHOULD 标注“设备相关”并 SHOULD 将设备事实放入 `hosts/`。
- **POR-02** 模板 MUST 使用占位符；首次使用前 MUST 替换。

## 8. 合规档位

| 档位 | 适用 | 必须满足 |
|---|---|---|
| Lite | 单人、单设备 | LAY-01..03、BUD-01..05、RTE-01..03、MNT-04、POR-02 |
| Standard | 多设备或多 Agent | Lite + ROL-01..03、HOST-01..03、POR-01、MNT-01 |
| Regulated | 高价值、多人 | Standard + ROL-04..05、APR-01..06、MNT-02..03 |

## 附录 A：可机器判定的条款

| 检查码 | 条款 | 自动 | 说明 |
|---|---|---|---|
| BUD-01 | 预算声明 | ✅ | frontmatter 缺 `budget_tokens` 即失败 |
| BUD-02 | 首轮预算 | ✅ | 入口 + 索引 + 默认核心 ≤ 4,000 |
| BUD-03 | 单文件预算 | ✅ | 逐文件比较 |
| BUD-04 | 超限即失败 | ✅ | 检查脚本返回非零 |
| RTE-01 | 入口预算 | ✅ | 入口 ≤ 2,000 |
| RTE-02 | 索引完整性 | ✅ | 每个 profile 文件须被索引 |
| RTE-03 | 一次一个 | ❌ | 依赖会话行为，人工评审 |
| BUD-06 | 重定向豁免 | ✅ | `load: redirect` 免预算，改为 300 token 上限 |
| BUD-07 | 估算口径 | ⚠️ | 3,800–4,000 区间给 warning |
| RTE-05 | 重定向指针 | ✅ | `load: redirect` ≤300 token 且只含指针 |
| APR-03 | 哈希绑定 | ✅（有 git 时） | 重算 `git show --format= --patch` 的 SHA-256；`legacy: true` 且无哈希则跳过 |
| APR-06 | ID 唯一 | ✅ | 扫描收件箱 frontmatter |
| HOST-01 | 设备文件 | ✅（部分） | 当前校验 `host_id`、`hostname`、`owner`、`status`；`aliases`、路径、已登记 Agent 需人工评审 |
| HOST-03 | 别名兼容 | ❌ | 需主机名变更历史；当前检查器不推断变更，人工核对 `aliases` |
| LAY-01..04 | 分层 | ❌ | 结构判断，人工评审 |
| ROL-01..05 | 角色 | ❌ | 需读清单与记录 |
| MNT-01..04 | 维护 | ❌ | 节奏与记录，人工评审 |

> 自动检查覆盖不到全部条款，这是有意的：规范的价值在于**可讨论**，检查的价值在于**可执行**。两者缺一，都会退化成口号。
