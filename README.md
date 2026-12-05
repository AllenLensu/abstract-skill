# abstract-skill

个人私用的 skill 插件仓库，用来在多台电脑上给 Cursor、OpenAI Codex、Google Antigravity 安装同一套技能。

**仅供自己使用，不要公开此仓库。**

## 目录结构

- `.cursor-plugin/marketplace.json`：Cursor 市场清单
- `.agents/plugins/marketplace.json`：Codex 市场清单
- `plugins/allen-skills/`：唯一插件包
  - `plugin.json`：Agent Plugins 标准清单（Cursor 与 Codex 共用）
  - `.cursor-plugin/plugin.json`：供 Cursor 市场解析
  - `.antigravity-plugin/plugin.json`：Antigravity 清单
  - `skills/<name>/SKILL.md`：三家共用的技能目录

## 在本机安装

先把本仓库 clone 或同步到本地。下面以仓库根目录为当前目录。

### Cursor

Cursor 需要在界面里导入市场，命令行无法完成：

1. 打开 Cursor，进入 Customize
2. 选择 From GitHub Repository，填入本仓库的 GitHub 地址（仓库需保持私有，本机 git 已登录即可）
3. 若使用 Teams / Enterprise，也可以在 Dashboard → Plugins & MCPs 里 Import from a repository
4. 在 Customize 中安装 `allen-skills` 插件
5. 在对话里问：「allen 的插件装好了吗」，应得到固定口令：`allen-skills OK`

本地临时验证也可以把 `plugins/allen-skills` **复制**（不要用指向仓库外的符号链接）到 `~/.cursor/plugins/local/allen-skills`，然后执行 Developer: Reload Window。

### Codex

在仓库根目录执行：

```powershell
codex plugin marketplace add .
codex plugin marketplace list
```

然后在 Codex 的 Plugins Directory 中安装 `allen-skills`。更新市场：

```powershell
codex plugin marketplace upgrade
```

也可用仓库的 GitHub 路径：`codex plugin marketplace add <owner>/<repo>`。

### Antigravity

Antigravity 没有自定义市场清单，直接安装插件目录：

```powershell
agy plugin validate .\plugins\allen-skills
agy plugin install .\plugins\allen-skills
agy plugin list
```

## 验收

三家安装成功后，问「allen 的插件装好了吗」，示例技能 `hello-allen` 应回复 `allen-skills OK`。
