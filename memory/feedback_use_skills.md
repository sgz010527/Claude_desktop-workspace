---
name: feedback_use_skills
description: 用户要求新任务尽量使用已注册的 skill，skill 源码在 D:\.cloude code\skills\ 目录下
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 720d115b-90be-44e7-8a37-bedbad1fba5a
---

新任务尽量优先使用已注册的 skill，不要直接硬写。

**Why:** 用户在 `D:\.cloude code\skills\` 目录下安装了多个学术写作工具包，已注册到 `~/.claude/skills/`，涵盖文献搜索、论文阅读、论文写作、PPT生成、审稿回复、科研绘图等全流程。

**How to apply:** 接到新任务时，先检查系统提示中是否有匹配的 skill 触发条件，如有则通过 Skill tool 调用。主要 skill 包包括：
- **Aut_Sci_Write**: sci-search/sci-download/sci-extract/sci-figure/sci-html/sci-ppt/sci-review/sci-zotero
- **nature-skills**: nature-writing/nature-polishing/nature-reader/nature-figure/nature-paper2ppt 等
- **PaperSpine**: paper-spine 论文全流程写作
- **academic-skills**: paper-writing/paper-reading/paper-review/idea-generation/experiment-design 等
- **DeepPaperNote**: 深度阅读笔记
- **scientific-visualization**: 科研绘图
