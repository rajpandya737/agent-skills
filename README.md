# Agent skills

My personal Agent Skills collection. Each skill is a folder with a `SKILL.md` and any files it uses.

## Set up a new machine

Install Git and Python 3.9 or later. Use a GitHub SSH key or HTTPS credentials that already have access to this private repo.

```sh
git clone git@github.com:rajpandya737/agent-skills.git
cd agent-skills
python3 install.py
```

If you use HTTPS, clone with `git clone https://github.com/rajpandya737/agent-skills.git`.

On Windows, use `py -3 install.py` in PowerShell. The installer fetches the pinned upstream skills as needed and copies them into the following folders.

| Client | Personal skills folder |
| --- | --- |
| OpenAI Codex, Meta Muse Code, and Google Gemini CLI | `~/.agents/skills/` |
| Anthropic Claude Code | `~/.claude/skills/` or `$CLAUDE_CONFIG_DIR/skills/` |
| Google Antigravity app and CLI | `~/.gemini/config/skills/` |

Start a new session after installing. In Codex, select `$unslop`. In Claude Code, Muse Code, or Antigravity, use `/unslop`. In Gemini CLI, check `/skills list` and ask Gemini to use the `unslop` skill.

These paths install skills for local clients. Cloud sessions and API integrations load skills through their own setup. For a standing writing rule, add this line to the client's global instructions.

> Apply the `unslop` skill before sending natural-language output.

[Codex](https://learn.chatgpt.com/docs/build-skills) · [Claude Code](https://code.claude.com/docs/en/skills) · [Muse Code](https://meta-models.github.io/muse-code-sdk/next/guides/extend/skills/) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [Antigravity](https://antigravity.google/docs/customization-discovery/)

## What's installed

| Skill | Source and requirements |
| --- | --- |
| `unslop` | The local writing skill, kept in this repo. |
| `astra-frontend-design` | The pinned [upstream frontend skill](https://github.com/Enixes/astra-frontend-design). It was written for Codex and Astra. Browser checks and image work depend on the tools available in the client. |
| `reverse-engineer-anything` | The installed REA 6.7.0 skill, kept here with its [MIT license](skills/reverse-engineer-anything/LICENSE). Workflows that call REA need its separate CLI or MCP server and, for some formats, an analysis provider. [REA](https://github.com/morluto/rea) |
| `figma-generate-design` | The pinned [OpenAI skills copy](https://github.com/openai/skills/tree/main/skills/.curated/figma-generate-design), matching the local installation. The installer also adds `figma-use`, which it references. Figma workflows need a client with the [Figma MCP server](https://developers.figma.com/docs/figma-mcp-server/). |

Install specific skills or target specific clients when needed.

```sh
python3 install.py --list
python3 install.py --client claude muse --skill unslop astra-frontend-design
```

## Add or update skills

Add a folder like `skills/my-skill/` with a [`SKILL.md` that declares its name and description](https://agentskills.io/specification). Keep any scripts, references, or assets it needs inside that folder. Commit and push the folder. The installer picks up new folders automatically.

On another machine, pull and reinstall.

```sh
git pull --ff-only
python3 install.py --update
```

A normal install skips identical copies and reports differing ones. `--update` saves a differing copy in a `skill-backups/` folder next to that client's `skills/` folder before replacing it. The installer reports the backup path. If a skill appears twice, check for an earlier install in a client-specific folder such as `~/.codex/skills/`.

To update a pinned upstream version, check out the desired commit in its submodule and commit the changed submodule pointer here.
