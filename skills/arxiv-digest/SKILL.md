---
name: arxiv-digest
description: 每天从 arXiv 抓取指定研究领域的最新论文，用 AI 帮你筛选出最值得读的几篇，并整理成一份中文日报。当用户想"看看今天 arXiv 上某领域有什么新论文""生成 arXiv 日报""追踪某个方向的最新进展"时使用。
---

# arXiv 每日论文助手

这个 skill 帮科研人员每天自动追踪 arXiv 上的最新论文。它会调用一个 Python 脚本拉取真实数据，然后由你（Claude）来做最有价值的部分：**判断哪几篇值得读，并用人话讲清楚**。

## 工作流程

### 第 1 步：确认领域

如果用户没说清楚要看哪个领域，先问一句，或根据上下文推断。可选领域（传给脚本的代码）：

| 代码 | 领域 |
|------|------|
| `cv` | 计算机视觉 |
| `ml` | 机器学习 |
| `ai` | 人工智能 |
| `nlp` | 自然语言处理 / 大模型 |
| `robotics` | 机器人 |
| `stats` | 统计机器学习 |
| `image` | 图像与视频处理 |
| `bio` | 定量生物学 |
| `physics` | 医学物理 |
| `math` | 最优化 |

### 第 2 步：运行爬取脚本

用 Bash 工具执行（把 `cv` 换成用户要的领域）：

```bash
python3 ~/.codex/skills/arxiv-digest/scripts/fetch_arxiv.py --field cv --days 2 --max 30
```

参数说明：
- `--field`：领域代码（见上表）
- `--days`：只看最近几天（默认 2，周一可以设 3-4 把周末的也带上）
- `--max`：最多拉多少篇候选（默认 30）
- `--query`：可重复传入的关键词；多个关键词按 OR 组合，再与领域分类取交集

组合主题示例：

```bash
python3 ~/.codex/skills/arxiv-digest/scripts/fetch_arxiv.py \
  --field robotics --days 2 --max 80 \
  --query "embodied agent" --query "embodied AI" \
  --query "world model" --query "world action model" \
  --query "WAM" --query "MoMA" \
  --query "mobile manipulation" \
  --query "vision language action" --query "VLA"
```

脚本会输出一段 JSON，包含 `papers` 数组，每篇有标题、作者、摘要、链接。

如果输出里有 `"error"` 字段（比如 arXiv 限速 429），等 30-60 秒再重试一次。

### 第 3 步：AI 筛选与日报（这是你的核心任务）

读完 JSON 后，**不要把所有论文原样列出来**。要做真正的筛选：

1. **挑出最值得读的 5 篇左右**，标准：
   - 提出了新方法/新架构，而不是小改进
   - 在标准数据集上有明显提升，或解决了公认的难题
   - 有开源代码、或来自知名机构的，可以加分
2. **每篇用中文写**：
   - 一句话标题（中文，点明这篇做了什么）
   - 2-3 句话的"人话摘要"：解决什么问题、用了什么思路、结果如何
   - 原文链接
3. **开头给一句总览**：今天这个领域大致有什么趋势/热点
4. **被你筛掉的论文不用解释**，日报要精炼

### 第 4 步（可选）：保存日报

如果用户想存档，把日报写成 Markdown 文件，存到 `~/arxiv-digest/YYYY-MM-DD-领域.md`。

## 输出风格

读者是科研人员和学生，但日报要像同行帮你划重点，不要堆术语。多用"这篇解决了……""相比之前的方法，它……"这样的句式。一份日报控制在一屏能读完。

## 关于"每天自动"

运行一次 `setup_autorun.py`，它会自动检测操作系统并配置对应的定时任务：

```bash
# 每天早上 8:30 自动拉取 cv 领域（改 --field / --hour / --minute 即可）
python3 ~/.codex/skills/arxiv-digest/scripts/setup_autorun.py --field cv --hour 8 --minute 30
```

| 平台 | 底层机制 | 注意事项 |
|------|---------|---------|
| **macOS** | launchd（用户级 LaunchAgent） | 睡眠时不触发，唤醒后等下次整点 |
| **Linux** | crontab | 最稳定，服务器部署首选 |
| **Windows** | Task Scheduler | 第一次运行可能需要管理员权限 |

结果每天自动写入 `~/arxiv-digest/logs/output.json`，Claude 可直接读取并生成日报。

**删除定时任务：**
```bash
python3 ~/.codex/skills/arxiv-digest/scripts/setup_autorun.py --remove
```
