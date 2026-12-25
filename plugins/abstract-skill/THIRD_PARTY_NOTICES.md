# Third-party notices

This plugin redistributes skills and MCP launch configuration from
[ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)
at commit `264c4c889c22aea63ea6f0b068f6f547ca756e43`.

Imported skills:

- `a11y-debugging`
- `chrome-devtools`
- `chrome-devtools-cli`
- `cookie-debugging`
- `debug-optimize-lcp`
- `inspect-in-devtools`
- `memory-leak-debugging`
- `troubleshooting`

Imported MCP configuration: `mcp.json` (Agent Plugins / Codex). Platform-specific
equivalents live in `.cursor-plugin/plugin.json`, `.claude-plugin/plugin.json`,
and `mcp_config.json` (Antigravity).

The upstream work is licensed under BSD-3-Clause. The copyright notice,
conditions, and disclaimer are retained in:

- [LICENSE.chrome-devtools-mcp](LICENSE.chrome-devtools-mcp)
- each imported skill directory's `LICENSE`

Local changes are limited to Chinese skill descriptions and trigger text, Codex
interface metadata, and platform-specific MCP wiring. Tool names, commands, and
reference snippets are otherwise unchanged.
