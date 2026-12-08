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

## 0.3.0-draft（2026-12-07）

- `check.py` 支持多根：`--root` 可重复，也可传包含多个仓库的父目录；多仓时错误前缀仓库名。
- `init.py` 新增 `--interactive`：无参数时逐项询问目录、职业、角色、技术栈。
- 新增 `README.en.md`；中英文顶部互链；README 加 CI 与 license 徽章。
- 仓库设置 6 个 topics（agents / context-engineering / personal-knowledge-base / governance / token-budget / agents-md）。

## 0.2.0-beta（2026-12-07）

- 状态从 draft 升为 beta：规范条款冻结编号，允许新增但不再重排。
- 新增 `docs/EXAMPLES.md`：一个虚构画像的 Lite + Standard 目录与文件样例。
- 许可作者占位已填；仓库以私有 beta 形式发布。
- 已知边界：外部用户未试用；CI 仅验证检查脚本，不覆盖真实日常使用。

## 0.3.0-draft 维护（2026-12-07）

- 版本引用对齐：`SPEC.md`、`reference/check.py`、`docs/VALIDATION.md` 统一为 v0.3.0-draft。
- README 中英文路线图更新：v0.2.0-beta 已发布，v0.3.0-draft 为当前主线。
- `conformance/README.md` 补齐 `good-redirect` / `bad-redirect` / `legacy-approval` 三个用例。
- `check.py` 与 `conformance/run.py` 调用 `git` 时关闭 `core.autocrlf`，消除 Windows 用例的换行警告。
- 复跑：一致性用例 9/9；Lite 模板与 `init.py` 生成仓库均通过自检；多根检查按预期输出 2 个仓库。

## 0.3.0-beta（2026-12-07）

- 版本升 beta：条款编号不变；`VERSION`、README、SPEC、检查器与验证记录同步。
- 新增 `SPEC.en.md`：英文规范与中文版 53 个条款/检查码编号逐条一致。
- 新增 `docs/screenshots/social-preview.png`（1280×640）与 `docs/release-notes/v0.3.0-beta.md`。
- 新增 tag 触发的 Release 工作流：按 tag 名读取对应 release notes，`-` 后缀自动标记 prerelease。
- 复跑：一致性用例 9/9；Lite 模板与 `init.py` 生成仓库自检通过。

## 0.3.0-beta 维护（2026-12-08）

- 接管复核：本地与远端同步、工作区干净、无开放 issue / PR；一致性用例 9/9、Lite 模板自检 PASS。
- 修正 SPEC 中英文附录 A：HOST-01 标注为部分自动（仅校验 `host_id` / `hostname` / `owner` / `status`），HOST-03 由自动改为人工评审；条款编号与检查语义不变。
- `docs/VALIDATION.md` 追加已知边界与复核记录；`reference/init.py` 用法补 `--interactive`。
- 剩余人工事项：GitHub 社交预览图需手动上传（见 `docs/release-notes/v0.3.0-beta.md`）。

## README 可发现性改造（2026-12-08）

- 中英文 README 同步：新增同义词行、3 句事实锚点、痛点→搜索词表、8 条 FAQ、检索关键词表；原章节顺延，补齐「适合 / 不适合」边界。
- 只改文档，不动 `SPEC.md`、`VERSION`、`reference/`、`templates/`；条款编号与检查语义不变。
- 验证：16 个中文与 16 个英文目标词全覆盖（中文旧版覆盖 12/16 → 新版 16/16）；章节锚点 14/14 有效、文件链接 12/12 存在；一致性用例 9/9、Lite 模板自检 PASS。
- 未做：改动前未采集 GitHub 搜索快照，AI 平台引用率无直接可测指标；本地关键词覆盖与结构检查仅作代理指标。
