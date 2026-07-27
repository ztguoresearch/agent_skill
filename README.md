# agent_skill

Personal Codex skill collection, research workflows, and archived upstream tools.

See [RESEARCH_SKILLS.md](RESEARCH_SKILLS.md) for the research-skill invocation catalog, dependency matrix, and upstream project notes.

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
external-tools/
  <standalone-research-project>/
upstream-sources/
  <complete-upstream-repository-or-skill>/
local-research-skills/
  科研Skills/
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

## GitHub 提交流程

本仓库用于保存当前 Codex 的 skill 文件。仓库路径：

```bash
/Users/ztguoresearch/Desktop/Agent_skills/agent_skill
```

### 进入仓库

每次提交前，先进入仓库目录：

```bash
cd /Users/ztguoresearch/Desktop/Agent_skills/agent_skill
```

### 查看当前状态

```bash
git status
```

常用状态含义：

```text
modified: 文件被修改了，还没有提交
untracked: 新文件，还没有加入 git
nothing to commit, working tree clean: 没有需要提交的改动
```

### 日常更新并提交

如果只是修改了 README 或 skill 文件，常用这几步：

```bash
cd /Users/ztguoresearch/Desktop/Agent_skills/agent_skill

git status
git add .
git commit -m "update skills documentation"
git push
```

提交信息可以换成你自己的说明，例如：

```bash
git commit -m "add github workflow notes"
git commit -m "update codex skills"
git commit -m "refresh skill collection"
```

### 第一次创建仓库时使用的命令

如果以后要从零创建一个新的 GitHub 仓库，可以参考这一套：

```bash
cd /Users/ztguoresearch/Desktop/Agent_skills

mkdir -p agent_skill/skills
rsync -a "$HOME/.codex/skills/" agent_skill/skills/

cd agent_skill

git init
git config user.name ztguoresearch
git config user.email ztguoresearch@users.noreply.github.com

git add .
git commit -m "first commit"

git branch -M main
git remote add origin git@github.com:ztguoresearch/agent_skill.git
git push -u origin main
```

如果使用 HTTPS remote，则 remote 命令是：

```bash
git remote add origin https://ztguoresearch@github.com/ztguoresearch/agent_skill.git
```

GitHub HTTPS 推送不能使用 GitHub 登录密码，需要使用 Personal Access Token。

### 查看远程仓库地址

```bash
git remote -v
```

当前推荐使用 SSH 地址：

```bash
git@github.com:ztguoresearch/agent_skill.git
```

如需改成 SSH：

```bash
git remote set-url origin git@github.com:ztguoresearch/agent_skill.git
```

如需改成 HTTPS：

```bash
git remote set-url origin https://ztguoresearch@github.com/ztguoresearch/agent_skill.git
```

### 拉取 GitHub 最新内容

如果你在 GitHub 网页上改过文件，或者换了一台电脑，提交前先拉取：

```bash
git pull --rebase origin main
```

然后再提交和推送：

```bash
git add .
git commit -m "update files"
git push
```

### 查看提交历史

```bash
git log --oneline --max-count=10
```

### 常见问题

如果 push 时出现：

```text
Password authentication is not supported for Git operations.
```

说明你正在用 HTTPS，并且输入了 GitHub 登录密码。解决方式有两种：

```bash
# 推荐：改用 SSH
git remote set-url origin git@github.com:ztguoresearch/agent_skill.git
git push
```

或者继续使用 HTTPS，但密码位置需要输入 GitHub Personal Access Token。

如果远程仓库已经存在，执行 `git remote add origin ...` 报错：

```text
remote origin already exists
```

改用：

```bash
git remote set-url origin git@github.com:ztguoresearch/agent_skill.git
```
