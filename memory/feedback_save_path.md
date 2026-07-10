---
name: feedback_save_path
description: 用户要求所有Claude Code数据必须存到D:\.cloude code，不要存到C盘
metadata: 
  node_type: memory
  type: feedback
  originSessionId: cd61f89e-be4d-4f37-9af0-cdcd195e14e7
---

所有 Claude Code 数据必须存到 `D:\.cloude code`，不要存到默认的 C 盘路径。

**Why:** 用户明确要求数据存储位置更改，之前犯了错误没有执行，用户很不满。

**How to apply:**
- 安装 skill、下载文件、保存任何数据时，目标路径必须是 `D:\.cloude code`
- 环境变量 `CLAUDE_CONFIG_DIR` 已设置为 `D:\.cloude code`
- 涉及 `~/.claude/` 的操作都要改成 `D:/.cloude code/`
