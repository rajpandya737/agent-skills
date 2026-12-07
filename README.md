# Agent skills

My personal Agent Skills collection. Each skill is a folder with a `SKILL.md` and any files it uses.

## Set up a new machine

With Git, Node.js 22.20 or later, and a GitHub SSH key that can read this private repo, run this from any folder.

```sh
npx skills@1.10.1 add git@github.com:rajpandya737/agent-skills.git -g -a codex claude-code antigravity -y
```

For HTTPS credentials, use `https://github.com/rajpandya737/agent-skills.git` as the source. The command installs the whole collection for your user. It can replace skills with the same names, so save any local edits you want to keep before running it.

| Client | Where it reads these skills |
| --- | --- |
| OpenAI Codex, Meta Muse Code, and Google Gemini CLI | The shared copy in `~/.agents/skills/` |
| Anthropic Claude Code | Links in `~/.claude/skills/` |
| Google Antigravity app and CLI | Links in `~/.gemini/config/skills/` |

Muse Code and Gemini CLI both read the directory populated by the `codex` target. On systems where directory links are unavailable, add `--copy` to install separate copies. [Installer reference](https://github.com/vercel-labs/skills/blob/v1.10.1/docs/commands.md)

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
| `figma-generate-design` and `figma-use` | Snapshots from the [OpenAI skills collection at the installed revision](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated), including the original Figma license files. Install both together. Figma workflows need the [Figma MCP server](https://developers.figma.com/docs/figma-mcp-server/). |

## Add or update skills

To edit the collection, clone the repo with its pinned Astra submodule.

```sh
git clone --recurse-submodules git@github.com:rajpandya737/agent-skills.git
```

Add a folder such as `skills/my-skill/` with a [`SKILL.md` that declares its name and description](https://agentskills.io/specification). Commit and push the folder. Rerun the install command above on each machine to pick up new and changed skills.

To install just one skill, add `--skill unslop` to the command. To preview the available skills, use `npx skills@1.10.1 add git@github.com:rajpandya737/agent-skills.git --list`.
