# agent_skill

Personal Codex skill collection.

This repository contains the Codex skills currently installed under:

```bash
~/.codex/skills
```

## Layout

```text
skills/
  <skill-name>/
    SKILL.md
    ...
```

## Install Into Codex

Clone this repository and copy the skills into Codex's user skill directory:

```bash
git clone https://github.com/ztguoresearch/agent_skill.git
cd agent_skill
mkdir -p "$HOME/.codex/skills"
rsync -a skills/ "$HOME/.codex/skills/"
```

Restart Codex after installing.

## Verify

```bash
find "$HOME/.codex/skills" -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l
```

## Use

Ask Codex to use a skill by name:

```text
Use playwright to test this web app.
Use screenshot to inspect this UI.
Use security-threat-model to review this project.
Use vercel-react-best-practices to review this Next.js page.
```
