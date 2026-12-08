# 验证记录（v0.3.0-beta）

日期：2026-12-07（本地，Windows）
对象：本仓库 `templates/lite`、`conformance/cases/*`，以及一套真实运行中的个人档案仓库（只读）。

## 1. 模板自检

```text
ROOT=.../templates/lite
RATIO=1.6 首轮上限=4000 单文件上限=5000
PASS: 预算 / 索引 / 提案 / 设备字段检查通过
```

结论：Lite 模板在自身规则下合规，可作为起点。

## 2. 一致性用例

| 用例 | 期望 | 实际 | 结果 |
|---|---|---|---|
| good-lite | PASS | PASS | ✅ |
| bad-budget | FAIL `BUD-03` | FAIL `BUD-03` | ✅ |
| bad-index | FAIL `RTE-02` | FAIL `RTE-02` | ✅ |
| bad-duplicate-id | FAIL `APR-06` | FAIL `APR-06` | ✅ |
| bad-first-read | FAIL `BUD-02` | FAIL `BUD-02` | ✅ |
| bad-host | FAIL `HOST-01` | FAIL `HOST-01` | ✅ |
| good-redirect | PASS | PASS | ✅ |
| bad-redirect | FAIL `RTE-05` | FAIL `RTE-05` | ✅ |
| legacy-approval | PASS | PASS | ✅ |

9/9 通过。反例都能命中预期条款，说明检查器不是“永远 PASS”的装饰。

## 3. 对真实档案的试跑（只读）

```text
PASS: 预算 / 索引 / 提案 / 设备字段检查通过
```

（2026-12-07 复跑。此前有一处 `BUD-03`：`05` 重定向页 658 token > 声明预算 500；已按 B 方案压到 286 token，并启用 `load: redirect` 的 300 token 上限。该失败本身是有效发现：

- 该文件是“重定向页”，内容很短，但 frontmatter 声明预算 500，实际 658；
- 说明**预算声明会随内容变化而失真**，需要例行检查；
- 也说明真实系统的结构已经接近本规范，差距不在架构，在细节维护。

本仓库未修改那套档案；修正发生在档案仓库，本仓库只记录结果。

## 4. 覆盖范围

自动检查覆盖：预算、索引完整性、提案 ID 唯一、批准哈希、设备字段、核心层路径。
未覆盖（需人工评审）：分层是否合理、角色是否匹配、维护节奏是否执行、证据质量。

## 5. 结论

- 方法论的核心主张（预算可执行、索引可校验、写入可追溯）**可以被脚本验证**。
- v0.3.0-beta 已具备可执行的检查与 9 个一致性用例；发布后仍需外部评审与真实场景测量。

## 6. 已知问题

1. `check.py` 的 token 估算用 `字符/1.6`，对英文与代码偏低；使用 `--ratio` 可调。
2. 索引检查只覆盖 `profile/*.md`，不含 `hosts/`、`agents/`。
3. 批准哈希校验依赖 `git`，无仓库时自动跳过。
4. `HOST-01` 自动检查当前只覆盖 `host_id` / `hostname` / `owner` / `status` 四个字段；`aliases`、路径与已登记 Agent 未机器校验。`HOST-03`（主机名变更须进入 `aliases`）依赖变更历史，附录 A 已改为人工评审。v0.3.0-beta 承诺检查语义稳定，本次只修正文档口径，未改 `check.py`。

## 7. 2026-12-07 维护复跑（台式·tzxst）

- `python conformance/run.py`：9/9 通过（Windows，Python 3.13）。
- `python reference/check.py --root templates/lite`：PASS。
- `python reference/check.py --root templates/lite --root conformance/cases/good-lite`：按仓库名分别输出，仓库数=2。
- `python reference/init.py --target <临时目录> --name ... --role ... --stack ...`：生成 Lite 仓库并通过自检，剩余占位符由 init 清单列出。
- `check.py` 与 `conformance/run.py` 调用 `git` 时关闭 `core.autocrlf`，Windows 下不再输出换行警告。

## 8. 2026-12-08 接管复核（台式·tzxst）

- 基线：`main` 与 `origin/main` 同步（左右 0/0），工作区干净；远端无开放 issue / PR；CI 共 11 次运行，1 次为早期失败，最新 10 次均成功；`v0.2.0-beta`、`v0.3.0-beta` 两个 Release 均已发布（prerelease）。
- 复跑：`python conformance/run.py` 9/9 通过；`python reference/check.py --root templates/lite` PASS（Python 3.13）。
- 一致性：中英文 SPEC 的 36 个条款/检查码编号集合完全一致；`VERSION`、README、SPEC、检查器、验证记录均为 `0.3.0-beta`。
- 发现：SPEC 附录 A 对 HOST-01 覆盖范围与 HOST-03 自动判定的描述超出检查器实现；已修正为「HOST-01 部分自动 / HOST-03 人工」，未改检查语义。
- 回滚：`git checkout fa82742 -- SPEC.md SPEC.en.md docs/VALIDATION.md CHANGELOG.md reference/init.py`（基线提交 2026-12-07）。

## 9. 2026-12-08 README 可发现性改造验证（台式·tzxst）

- 目标词覆盖：中文 16/16、英文 16/16；同一组中文词在改造前 README 为 12/16（从 `git show fa82742:README.md` 取旧文本）。
- 首屏覆盖：两份 README 各有 15/16 个目标词出现在前 40 行；唯一例外是文末关键词表里的「上下文工程 / context engineering」，属预期。
- 结构检查：14 个章节内链锚点全部可解析；12 个文件链接全部存在；代码围栏成对。
- 回归：`python conformance/run.py` 9/9；`python reference/check.py --root templates/lite` PASS。
- 限制：GitHub 搜索索引与 AI 平台引用率未在改动前取快照，不能给出前后对比数值；以上为本地可验证的代理指标。
