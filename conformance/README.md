# 一致性用例

每个子目录是一个最小仓库，用来验证 `reference/check.py` 的判定是否正确。

| 用例 | 期望 | 覆盖条款 | 说明 |
|---|---|---|---|
| `good-lite` | PASS | Lite 全部可自动项 | 最小合规仓库 |
| `bad-budget` | FAIL `BUD-03` | 单文件预算 | 声明 10 token，正文远超 |
| `bad-index` | FAIL `RTE-02` | 索引完整性 | `02-协作.md` 存在但未入索引 |
| `bad-duplicate-id` | FAIL `APR-06` | 提案 ID 唯一 | 两条提案同号 |
| `bad-first-read` | FAIL `BUD-02` | 首轮预算 | 核心文件过大，首轮 4,108 token |
| `bad-host` | FAIL `HOST-01` | 设备字段 | 缺 `owner` |
| `good-redirect` | PASS | `BUD-06` / `RTE-05` | `load: redirect` 指针页 ≤300 token |
| `bad-redirect` | FAIL `RTE-05` | 重定向上限 | 指针页超过 300 token |
| `legacy-approval` | PASS | `APR-03` | 2026-12-07 前批准记录标 `legacy: true` 豁免哈希 |

运行：

```bash
python conformance/run.py
```

新增用例时：

1. 在 `cases/` 下建目录，放入最小文件；
2. 在 `run.py` 的 `CASES` 里加一行：`(目录名, 期望退出码, 期望命中检查码)`；
3. 确认正例不误报、反例命中正确条款。

> 用例只覆盖可机器判定的条款；分层、角色、维护节奏仍需人工评审。
