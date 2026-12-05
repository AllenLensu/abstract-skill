# abstract-skill

个人私用的 skill 插件仓库，用来在多台电脑上给 Cursor、OpenAI Codex、Google Antigravity 安装同一套技能。

**仅供自己使用，不要公开此仓库。**

## 目录结构

- `.cursor-plugin/marketplace.json`：Cursor 市场清单
- `.agents/plugins/marketplace.json`：Codex 市场清单
- `plugins/abstract-skill/`：唯一插件包
  - `plugin.json`：Agent Plugins 标准清单（Cursor 与 Codex 共用）
  - `.cursor-plugin/plugin.json`：供 Cursor 市场解析
  - `.antigravity-plugin/plugin.json`：Antigravity 清单
  - `skills/<name>/SKILL.md`：三家共用的技能目录

## 在本机安装

先把本仓库 clone 或同步到本地。下面以仓库根目录为当前目录。

### Cursor

Cursor 需要在界面里导入市场，命令行无法完成：

1. 打开 Cursor，进入 Customize
2. 选择 From GitHub Repository，填入：`https://github.com/AllenLensu/abstract-skill`
3. 若使用 Teams / Enterprise，也可以在 Dashboard → Plugins & MCPs 里 Import from a repository
4. 在 Customize 中安装 `abstract-skill` 插件
5. 在对话里明确输入：「abstract-skill 自检」，应得到固定口令：`abstract-skill OK`

本地临时验证也可以把 `plugins/abstract-skill` **复制**（不要用指向仓库外的符号链接）到 `~/.cursor/plugins/local/abstract-skill`，然后执行 Developer: Reload Window。

### Codex

```powershell
codex plugin marketplace add AllenLensu/abstract-skill
codex plugin marketplace list
codex plugin add abstract-skill@abstract-skill
```

更新市场：

```powershell
codex plugin marketplace upgrade abstract-skill
```

也可用本地路径：`codex plugin marketplace add .`

### Antigravity

Antigravity 没有自定义市场清单，直接安装插件目录：

```powershell
agy plugin validate .\plugins\abstract-skill
agy plugin install .\plugins\abstract-skill
agy plugin list
```

## 验收

三家安装成功后，明确输入「abstract-skill 自检」，示例技能 `abstract-skill-selftest` 应回复 `abstract-skill OK`。其他问题不应触发该技能。
