# Third-party notices

This plugin redistributes third-party skills and, for Chrome DevTools MCP,
imported MCP launch configuration. The root repository `LICENSE` (MITNC-1.0)
covers original framework, configuration, and original skills only. Imported
materials stay under the licenses named below.

## Chrome DevTools MCP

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

## Other imported skills

| Skill | License | Notice |
| :--- | :--- | :--- |
| `grill-me` | MIT | [skills/grill-me/LICENSE](skills/grill-me/LICENSE) |
| `session-handoff` | MIT | [skills/session-handoff/LICENSE](skills/session-handoff/LICENSE) |
| `lieflat-less-ai-tone` | MIT | [skills/lieflat-less-ai-tone/LICENSE](skills/lieflat-less-ai-tone/LICENSE) |
| `motion-web` | CC BY-NC 4.0 | [skills/motion-web/LICENSE](skills/motion-web/LICENSE) |
| `renwei-writing` | Dual license: free for personal, educational, and open-source use; commercial license required for closed-source or paid deliverables | [skills/renwei-writing/LICENSE.md](skills/renwei-writing/LICENSE.md) |
| `nothing-design` | MIT | Skill directory currently has no LICENSE file. Upstream: [dominikmartn/nothing-design-skill](https://github.com/dominikmartn/nothing-design-skill) |
| `stop-that-shit` | MIT | Skill directory currently has no LICENSE file. `SKILL.md` declares `license: MIT`. Upstream: [lennney/stop-that-shit](https://github.com/lennney/stop-that-shit) |

`semver` is original to this repository and cites the SemVer 2.0.0 specification,
which is published under CC BY 3.0.
