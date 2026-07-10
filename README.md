# Claude Code 工作区

**默认工作区路径**: `D:\.cloude code`

## 目录结构

```
D:\.cloude code\
├── README.md              # 工作区说明
├── skills/                # 技能文件夹（存放所有科研相关skill）
├── conversations/         # 对话历史文件夹
└── memory/                # 记忆文件夹
```

## 技能 (Skills)

所有科研相关技能存放在 `skills/` 文件夹中，包含以下 11 个从 GitHub 克隆的仓库：

1. **academic-skills** - 学术技能集合
2. **AcademicForge** - 学术研究工具集
3. **Aut_Sci_Write** - 自动化科学写作工具
4. **codex-claude-academic-skills** - 学术技能包
5. **DeepPaperNote** - 深度论文笔记工具
6. **nature-skills** - Nature期刊写作技能
7. **paper2ppt** - 论文转PPT工具
8. **ralph-loop-agent** - Ralph循环代理
9. **skill-creator** - Skill创建工具
10. **scipilot-figure-skill** - 科研绘图技能
11. **PaperSpine** - 论文写作技能套件（motivation驱动）

## 对话历史 (Conversations)

共 7 个对话历史记录，存放在 `conversations/` 文件夹中：

| 序号 | 标题 | 开始时间 | 消息数 |
|------|------|----------|--------|
| 1 | 检查账号设备信息 | 2026-06-15 06:23 | 31 |
| 2 | Rewrite paper per Word template | 2026-06-15 08:59 | 23 |
| 3 | 学术润色与精简中文摘要 | 2026-06-15 09:33 | 6 |
| 4 | Add paper reading requirement to memory | 2026-06-15 08:46 | 3 |
| 5 | New text document assistance | 2026-06-15 06:42 | 8 |
| 6 | 对话_ce7f9938 | 2026-06-16 04:20 | 2 |
| 7 | 导入配置并设置对话保存规则 | 2026-06-16 13:20 | 进行中 |

每个对话文件夹包含：
- `info.md` - 对话基本信息
- `conversation.md` - 完整对话内容
- `raw.jsonl` - 原始对话数据

## 记忆 (Memory)

存放在 `memory/` 文件夹中，包含：
- `MEMORY.md` - 记忆索引
- `workspace-preference.md` - 工作区偏好设置
- `research-skills-created.md` - 已创建的skills记录
- `feedback_read_papers_fully.md` - 论文阅读要求

## 使用说明

1. 所有新文件默认保存到 `D:\.cloude code\` 目录
2. 技能存放在 `skills/` 文件夹中
3. 对话历史存放在 `conversations/` 文件夹中
4. 记忆文件存放在 `memory/` 文件夹中
