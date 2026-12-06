# Regulated 档：可审计写入

> 在 **Standard** 之上叠加。适用于高价值档案、多人协作，或需要对每笔写入追责的场景。

新增：

- `agents/secretary.yaml`：唯一在任秘书 + 租约；同一时刻只能一个。
- `inbox/approvals/`：批准记录，绑定 `commit` 与 `patch_sha256`。
- 审批分级：L0 自动、L1 报备、L2 逐条、L3 双人。

## 写入链

```text
Agent 写 inbox 提案
  → 秘书 triage（定级、核对证据）
  → L0/L1：秘书执行并记录
  → L2/L3：owner 给批准号
  → 秘书提交，commit message 带 Approval: <id>
  → 写批准记录（commit + patch_sha256）
  → check.py 重算哈希，不一致即失败
```

## 必须知道的限制

- 哈希绑定防「批 A 改 B」，**不防**有写权限的人重写批准记录并重算哈希。
- 同一操作系统账户下，无法阻止其他 Agent 读写同一批文件；真正的隔离要独立账户或容器。
- 分支保护、签名提交属于托管平台能力，不在本档范围内。

## 检查

```bash
python reference/check.py --root <你的仓库>
```

有 `.git` 时，会重算批准记录指向提交的 `patch_sha256`；Git 仓库不存在时跳过该项。
