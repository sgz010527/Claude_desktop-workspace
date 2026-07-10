---
name: ""
description: 每次任务创建独立文件夹存放结果和临时文件，任务结束后给出输出文件地址
metadata: 
  node_type: memory
  type: feedback
  originSessionId: f62af0f3-3ee3-473c-870c-57aea5c2fa15
---

每次任务必须创建独立文件夹，格式：`D:/.cloude code/tasks/序号_任务名称/`

**Why:** 用户需要清晰的任务管理和文件组织，便于后续查找和追溯。

**How to apply:**
1. 接到新任务时，在 `D:/.cloude code/tasks/` 下创建序号文件夹
2. 所有输出文件、临时文件、脚本都存放在该任务文件夹中
3. 任务结束后必须给出输出文件的完整地址
4. 更新 `D:/.cloude code/tasks/任务索引.md`
