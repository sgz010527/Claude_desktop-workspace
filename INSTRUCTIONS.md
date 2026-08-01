# Academic Research Skills (Trae Plugin)

This plugin bundles academic and scientific research skills converted from the
`Claude_desktop-workspace` repository into the Trae plugin format.

## Layout

```
/workspace
├── .trae-plugin/
│   └── plugin.json          # Trae plugin manifest
├── skills/                  # 62 top-level skills (each has SKILL.md)
│   ├── paper-reading/
│   ├── paper-writing/
│   ├── paper-review/
│   ├── sci-search/          # literature search (arXiv, PubMed, Scopus, ...)
│   ├── sci-download/
│   ├── sci-extract/
│   ├── sci-figure/
│   ├── sci-html/
│   ├── sci-ppt/
│   ├── sci-review/
│   ├── sci-zotero/
│   ├── nature-*/            # Nature journal writing skills
│   ├── paper-spine*/        # PaperSpine motivation-driven writing suite
│   ├── bader-charge-analysis*/
│   ├── scientific-visualization/
│   ├── scipilot-figure-skill/
│   ├── proof-writer/
│   ├── professor-fit-analyser/
│   ├── experiment-design/
│   ├── idea-generation/
│   ├── office-academic-skill/
│   ├── research-writing-skill/
│   ├── scientific-toolkit-skill/
│   ├── academic-skills/     # wrapper skill (collection index)
│   ├── DeepPaperNote/
│   ├── skill-creator-improvement/
│   └── sp-*/                # Anthropic engineering practice skills
├── memory/                  # workspace memory (not part of plugin)
├── package.json
├── INSTRUCTIONS.md
└── README.md
```

## Skill discovery

Trae scans `./skills/<skill-name>/SKILL.md`. Each `SKILL.md` uses YAML
frontmatter with at least `name` and `description` fields, matching the Trae
skill convention (same as the `lark-*` skills). All 62 top-level skill folders
are discoverable.

Folders that are installers, monorepos, or nested collections (e.g.
`AcademicForge/`, `Aut_Sci_Write/`, `codex-claude-academic-skills/`,
`nature-skills/`, `PaperSpine/`, `paper2ppt/`, `ralph-loop-agent/`,
`skill-creator/`) do not carry a top-level `SKILL.md` and are intentionally
left as source assets — their inner skills are already mirrored as top-level
folders where applicable.

## Triggering

Skills are invoked via the Skill tool using the fully-qualified name
`local:academic-research-skills:<skill-name>`, for example
`local:academic-research-skills:sci-search`. The `description` field in each
`SKILL.md` frontmatter drives automatic relevance matching.

## Notes

- No binaries or connectors are declared; pure prompt/script skills.
- Python scripts under individual skills (e.g. `sci_search.py`,
  `nature_citation.py`) require their own dependencies; see each skill's
  `requirements.txt` when present.
