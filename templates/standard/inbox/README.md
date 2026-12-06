# inbox：提案收件箱

非秘书 Agent 只能写这里；正本由秘书在批准后写。

## 命名

`YYYY-MM-DD-<host_id>-<agent>-<topic>.md`

## 格式

```markdown
---
id: PROP-YYYY-MM-DD-NNN
date: YYYY-MM-DD
host: <host_id>
agent: <tool>
role: proposer
type: new-fact | correction | question
confidence: verified | unverified
status: open
target: <要改的文件>
---

## 事实

一句话写清。

## 证据

命令输出、文档页码、文件路径或实测时间；没有证据写「待确认」。

## 建议改动

改哪个文件、加/删哪一段；不要贴整篇。

## 影响

是否改变规则、结论或红线；是否与已有条目冲突。

## 回滚

怎么撤回。
```

## 规则

- ID 唯一：先查 `inbox/INDEX.md`，取当日最大号 +1；重号由秘书改号并记录。
- 同类合并：一次会话的多个疑问写成一条，不逐问开文件。
- 不自证：不写「已获批准」「owner 授权」；授权由 owner 或秘书记录。
- 提问不代答：`type: question` 保持 open，等 owner 回复。
