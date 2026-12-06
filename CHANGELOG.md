# 变更日志

## 0.2.0-draft（2026-12-07）

- RFC-0002 接受并实施：新增 BUD-06、BUD-07、RTE-05，修订 APR-03（legacy 豁免）与 POR-01（只约束核心层）。
- `reference/check.py`：支持 `load: redirect` 的 300 token 上限、3,800–4,000 缓冲 warning、`legacy: true` 哈希豁免。
- 一致性用例 6→9：新增 `good-redirect`、`bad-redirect`、`legacy-approval`。
- `docs/CASE-STUDY.md` 补 RFC 处置说明。

## 0.1.1-draft（2026-12-07）

- 新增 `reference/init.py`：一条命令生成 Lite 仓库并自检。
- 新增 `docs/MIGRATION.md`：从单文件迁移的六步、验收与反模式。
- 新增 `docs/CASE-STUDY.md`：一次真实迁移的指标、自动检查结果与四个规范缺口。
- 一致性用例从 4 个增至 6 个：新增首轮超预算、设备字段缺失两个反例。
- `README` 更新快速开始与目录结构。

## 0.1.0-draft（2026-12-07）

- 初始版本：`SPEC.md` 30 条规范、三档模板、`reference/check.py`、4 个一致性用例、CI 配置。
