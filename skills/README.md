# AI 产品评测 Skills

两个独立工具，适合已有模型输出和人工评审记录的团队。脚本只读取本地 CSV，无需 API Key 或第三方依赖。示例均为合成数据。

## 本地试跑

安装 Python 3.9 或更新版本，在终端执行：

```sh
git clone --depth 1 https://github.com/DarkHummingbird/DarkHummingbird.git
cd DarkHummingbird/skills
python3 model-pair-eval/scripts/compare.py model-pair-eval/example.csv
python3 prompt-regression/scripts/diff.py prompt-regression/example.csv
```

## 在 Codex 中使用

将需要的整个子目录复制到项目的 `.agents/skills/` 下，保留脚本和 CSV。打开新会话后试试下面的指令。

- [模型对比评测](model-pair-eval/SKILL.md) · “用 $model-pair-eval 分析我上传的盲评表。哪些镜头值得换模型？把证据不足的场景单列。”
- [Prompt 回归测试](prompt-regression/SKILL.md) · “用 $prompt-regression 对比两版提示词的验收结果，列出新出现的错误，建议下一轮只改一个变量。”

换成自己的数据时保留示例表头和 UTF-8 编码。两份脚本分别按配对试验和逐项验收统计，均不自动判定视频质量。
