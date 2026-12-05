# Session Handoff

把当前对话整理成供下一个智能体接续的交接文档。

工作流程见 [SKILL.md](SKILL.md)，插件市场总览见仓库根目录 [README.md](../../../README.md)。

## 快速开始

```bash
# 首次配置（询问交接文档保存在哪里）
python3 scripts/setup.py

# 为下一轮会话生成交接文档骨架
python3 scripts/handoff_template_generator.py --goal "your next-session goal"

# 保存前扫描草稿中的密钥和个人信息
python3 scripts/redaction_linter.py /path/to/draft.md
```

## Windows 上的 Codex

使用 `$session-handoff`，或按 [SKILL.md](SKILL.md#output-path) 中的 PowerShell / Python 生成命令执行。独立技能不会安装钩子。刷新时只匹配当前项目或 worktree；更早且无匹配元数据的文件仍可按路径手动打开。

## 本目录内容

- `SKILL.md` — 技能说明、触发词和五段交接模板。
- `scripts/` — 6 个仅用标准库的 Python 工具（setup、模板生成、检查、推荐、清理、配置加载）。
- `references/` — 5 份参考文档：必做清单、结构、去重原则、脱敏清单、配置说明。
- `assets/` — 交接文档示例。
- `agents/openai.yaml` — Codex / ChatGPT 展示名称。

## 灵感来源

[Matt Pocock 的 handoff 技能](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff)（MIT）。`SKILL.md` 开头的七句正文是 Matt 的原文，按原文保留。其余为包装层。
