<img src="./assets/flight.svg" width="100%" alt="贾东霖 Jia Donglin · AI 产品经理与开发者，关注 Agent 工作流、模型评测和 AIGC" />

你好，我是**贾东霖**，一名 AI 产品经理和独立开发者，计算机技术硕士。曾在爱奇艺参与海外 AIGC 短剧生产平台「引幕 InReel」的建设，后来独立设计并开发了 AI 电商内容运营平台「拾光 Studio」。

我对 AI 的能力边界一直很好奇。从模型评测、Prompt 实验到多 Agent 协作，我喜欢亲自验证一个想法，再通过产品设计和代码把它实现。这里记录着我做过的产品、正在探索的问题，以及一些从好奇心出发的实验。

## 精选作品

<table>
<tr>
<td width="50%" valign="top"><a href="https://darkhummingbird.github.io/inreel-short-film-workbench/"><img src="./assets/inreel.png" width="100%" alt="引幕 · 短片制作台项目工作区"></a><br>
<a href="https://darkhummingbird.github.io/inreel-short-film-workbench/"><strong>引幕 InReel · AI 短剧创作</strong></a><br>
把剧本拆成分镜，让角色设定和参考图随镜头流转。某一镜动作不连贯时，编导可以单独重做并对比版本。<br>
<code>Multi-Agent</code> <code>视频生成</code><br>
<a href="https://darkhummingbird.github.io/inreel-short-film-workbench/"><strong>在线演示</strong></a> · <a href="https://github.com/DarkHummingbird/inreel-short-film-workbench">源码</a></td>
<td width="50%" valign="top"><a href="https://darkhummingbird.github.io/shiguang-studio/"><img src="./assets/shiguang-studio.png" width="100%" alt="拾光 · 运营工作台今日简报"></a><br>
<strong>拾光 Studio · 电商内容运营</strong><br>
从热点和竞品中找选题，运营确认卖点后生成抖音分镜和小红书图文。发布后可追溯到选题依据和成稿版本。<br>
<code>AI 选题</code> <code>内容复盘</code><br>
<a href="https://darkhummingbird.github.io/shiguang-studio/"><strong>在线演示</strong></a> · <a href="https://github.com/DarkHummingbird/ai-pm-skills/tree/main/projects/shiguang">Skills</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://darkhummingbird.github.io/tiktok-shop-workbench/"><img src="./assets/tiktok-shop-workbench.png" width="100%" alt="TikTok Shop · 商品视频分镜与口播编辑器"></a><br>
<a href="https://darkhummingbird.github.io/tiktok-shop-workbench/"><strong>TikTok Shop · 商品视频工作台</strong></a><br>
一套商品图，分别为多个账号制作开箱、演示或对话视频。逐镜调整构图、时长和口播，保留已送审的版本。<br>
<code>图生视频</code> <code>镜头编辑</code><br>
<a href="https://darkhummingbird.github.io/tiktok-shop-workbench/"><strong>在线演示</strong></a> · <a href="https://github.com/DarkHummingbird/tiktok-shop-workbench">源码</a></td>
<td width="50%" valign="top"><a href="https://darkhummingbird.github.io/showcase/replay/"><img src="./assets/replay-game-studio.png" width="100%" alt="一录即玩 · 从录屏创建可试玩的游戏"></a><br>
<strong>一录即玩 · 游戏制作 Agent</strong><br>
从录屏提取操作和胜负规则，先生成两关让玩家试手感。玩家能用自然语言改玩法，确认后再扩展整组关卡。<br>
<code>多模态理解</code> <code>Coding Agent</code><br>
<a href="https://darkhummingbird.github.io/showcase/replay/"><strong>两关试玩</strong></a> · <a href="https://darkhummingbird.github.io/showcase/replay/#app">流程</a></td>
</tr>
</table>

<sub>引幕公开仓库为个人重制版，不含爱奇艺内部代码。</sub>

## 正在探索

- **多 Agent 协作**　编导已经改了分镜，上一版的生成结果才返回。怎样让各个 Agent 接着正确的版本工作？
- **模型评测**　一个模型总分更高，另一个在双人互动上更稳。什么时候值得为一类镜头单独选模型？
- **Skills 与 MCP**　哪些经验适合写成可复用的步骤，哪些信息需要实时调用工具核实？
- **多模态生成**　商品图决定外观，参考视频提供运镜。怎样避免把参考视频里的商品也带进成片？
- **检索增强生成**　论文更新后，哪些笔记还能沿用，哪些结论需要重新核对证据？

## AI 产品工具箱 · Skills

[**AI PM Skills ↗**](https://github.com/DarkHummingbird/ai-pm-skills)　把产品评测与视频创作中的常见任务整理成 8 个可独立使用的 Skill。

| 使用场景 | 可以直接试的工具 |
| :--- | :--- |
| 选模型、改提示词 | [模型对比评测](https://github.com/DarkHummingbird/ai-pm-skills/tree/main/skills/model-pair-eval) · [Prompt 回归测试](https://github.com/DarkHummingbird/ai-pm-skills/tree/main/skills/prompt-regression) |
| 检查协作流程 | [Agent 工作流审查](https://github.com/DarkHummingbird/ai-pm-skills/tree/main/skills/agent-handoff-review) |
| 制作商品视频 | [卖点转分镜](https://github.com/DarkHummingbird/ai-pm-skills/tree/main/skills/claim-to-shot) · [参考图分工](https://github.com/DarkHummingbird/ai-pm-skills/tree/main/skills/reference-image-brief) · [接镜检查](https://github.com/DarkHummingbird/ai-pm-skills/tree/main/skills/shot-continuity) |
| 分析发布表现 | [开场对照](https://github.com/DarkHummingbird/ai-pm-skills/tree/main/skills/hook-pair-test) · [内容复盘](https://github.com/DarkHummingbird/ai-pm-skills/tree/main/skills/release-review) |

两项评测工具附 Python 脚本与 CSV 样例，其余六项附工作步骤和示例。另有独立维护的 [AI 产品拆解](https://github.com/DarkHummingbird/ai-product-teardown)。

## 更多作品

- [**科研星舰**](https://github.com/DarkHummingbird/research-starship)　把回答关联到论文版本、章节和原文。资料更新后，标出需要复核的笔记与结论。
- [**续章工坊**](https://github.com/DarkHummingbird/novelflow-studio)　从滚动录屏识别前文，梳理人物关系、故事主线与未解冲突，再生成下一章。

## 写作 · AI 研究与产品思考

我在公众号 **天琴 LyraX** 记录产品拆解和模型实验。

- [DeepSeek 这套新架构，把 Agent 的"聊天框"彻底拆了](https://mp.weixin.qq.com/s/vsU_FOaKF6AV80KqGMbpTw) — 从多窗口协作的问题切入 Agent 架构
- 国内做 Personal Agent，Today 选择从哪里开始？ — 从"为什么还需要一个 AI 助理"看产品切入点
- Gemini 又拿了第一，可这一次大多数人还用不了 — 模型排名与实际可用性之间的距离

## 交互实验

[**星穹铁道 · 银河漫游 ↗**](https://darkhummingbird.github.io/star-rail-galactic-journal/)　一次关于镜头运动与网页交互的实验，建议在电脑上体验。

## 联系我

欢迎交流 AI 产品、Agent 与生成式内容方向的工作机会。 [1194867321@qq.com](mailto:1194867321@qq.com)

<p align="center"><img src="./assets/activity-14w.svg" width="240" alt="贪吃蛇沿最近 14 周的 GitHub 贡献日历移动" /><br><sub>GitHub · 最近 14 周</sub></p>
