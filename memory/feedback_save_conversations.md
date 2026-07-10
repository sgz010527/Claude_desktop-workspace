---
name: save-every-conversation
description: User requires every conversation/dialog to be saved
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 81e2f3f7-a567-47ff-bf42-69a55af04fa2
---

每次新建的对话框都要保存到 `D:\.cloude code\conversations` 中，且每个对话框对应一个文件夹，每次对话和回复都要实时记录。

**Why:** 用户明确要求保留所有对话记录，避免丢失对话内容，方便后续继续工作。

**How to apply:**
- 每个对话在 `D:\.cloude code\conversations\` 下创建独立文件夹
- 文件夹命名格式：`对话主题_随机ID`
- 每个文件夹包含：`info.md`（对话基本信息）、`conversation.md`（完整对话内容）、`raw.jsonl`（原始数据）
- 对话和回复要实时记录，不是结束后才保存
