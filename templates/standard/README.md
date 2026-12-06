# Standard 档：多设备 / 多 Agent 叠加层

> 在 **Lite** 之上叠加。先复制 `templates/lite` 成你的仓库，再把本目录内容合并进去。

新增三样：

- `hosts/<host_id>.yaml`：每台设备一个，只记设备事实（路径、工具、已登记 Agent）。
- `agents/<tool>@<host_id>.yaml`：每个 Agent 一个，只记权限（角色、读写范围、预算）。
- `inbox/`：非秘书 Agent 的提案入口；正本只由秘书写。

必须满足 SPEC 的 Standard 档条款：Lite 全部 + ROL-01..03、HOST-01..03、POR-01、MNT-01。

## 最小流程

1. 新设备：克隆正本 → 复制 `hosts/_template.yaml` → 填本机路径 → 跑 `reference/check.py`。
2. 新 Agent：复制 `agents/_template.yaml` → 角色先 `reader` → 在设备文件里登记。
3. 发现新事实：写 `inbox/YYYY-MM-DD-<host>-<agent>-<topic>.md`，不改正本。

## 不要做

- 不要给每台设备复制一份 `profile/`；设备只是执行环境。
- 不要在 `inbox/` 里放正文副本；提案只放结论、证据与建议改动。
