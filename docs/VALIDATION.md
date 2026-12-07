# 验证记录（v0.3.0-draft）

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
- v0.3.0-draft 已具备可执行的检查与 9 个一致性用例；发布前仍需外部评审与真实场景测量。

## 6. 已知问题

1. `check.py` 的 token 估算用 `字符/1.6`，对英文与代码偏低；使用 `--ratio` 可调。
2. 索引检查只覆盖 `profile/*.md`，不含 `hosts/`、`agents/`。
3. 批准哈希校验依赖 `git`，无仓库时自动跳过。

## 7. 2026-12-07 维护复跑（台式·tzxst）

- `python conformance/run.py`：9/9 通过（Windows，Python 3.13）。
- `python reference/check.py --root templates/lite`：PASS。
- `python reference/check.py --root templates/lite --root conformance/cases/good-lite`：按仓库名分别输出，仓库数=2。
- `python reference/init.py --target <临时目录> --name ... --role ... --stack ...`：生成 Lite 仓库并通过自检，剩余占位符由 init 清单列出。
- `check.py` 与 `conformance/run.py` 调用 `git` 时关闭 `core.autocrlf`，Windows 下不再输出换行警告。
