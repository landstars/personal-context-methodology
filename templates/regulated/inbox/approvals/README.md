# 批准记录

每个 L2/L3 变更一份，文件名 `<批准号>.md`。

## 格式

```markdown
# 执行记录：PROP-YYYY-MM-DD-NNN

- prop: PROP-YYYY-MM-DD-NNN
- level: L2
- basis: owner YYYY-MM-DD HH:MM 的批准原话或指示
- commit: <40 位 commit SHA>
- patch_sha256: <64 位十六进制>

## 变更

1. 改了哪个文件、哪一段。
2. 为什么改。

## 校验

- `python reference/check.py --root .` PASS
- 其他验证输出

## 回滚

`git revert <sha>`，或备份路径与覆盖步骤。
```

## 哈希怎么算

```bash
git show --format= --patch --no-color <commit> | sha256sum
```

Windows PowerShell：

```powershell
$sha = git rev-parse <commit>
$bytes = git show --format= --patch --no-color $sha | Out-String
# 用 Python 计算更稳妥：见 reference/check.py 的实现
```

> 关键：**记录与检查必须用同一条命令、同一份字节**，否则哈希永远对不上。

## 规则

- 有 `commit` 必须有 `patch_sha256`，反之亦然；缺一视为未批准。
- 批准号一次性、可过期；不能复用到第二个变更。
- 作者不得批准自己的提案；秘书自写一律 L2。
