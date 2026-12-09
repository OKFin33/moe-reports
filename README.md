# moe-reports

<img src="cast/assets/ensemble.webp" alt="DeepSeek、MiniMax、Claude、GPT 的 Q 版形象在书架前一起干活">

把前沿模型的技术报告做成二次元科普小书：报告里的那个模型自己讲，她是怎么被造出来的。

## 书架

| | |
|---|---|
| <a href="https://okfin33.github.io/moe-reports/books/minimax-m4/"><img src="books/minimax-m4/assets/key-00.webp" width="220" alt="我是怎么被训练出来的"></a> | **[我是怎么被训练出来的](https://okfin33.github.io/moe-reports/books/minimax-m4/)**<br>MiniMax M4 讲她从读书、实习、集训到毕业的一路。依据 MiniMax-M4 技术报告。<br>[在线读](https://okfin33.github.io/moe-reports/books/minimax-m4/)　｜　[离线版](https://github.com/OKFin33/moe-reports/releases/latest)　｜　[English](https://okfin33.github.io/moe-reports/books/minimax-m4/en/) |
| <a href="https://okfin33.github.io/moe-reports/books/deepseek-v4-1-flash/"><img src="books/deepseek-v4-1-flash/assets/key-00.webp" width="220" alt="890 字节的大肥鱼"></a> | **[890 字节的大肥鱼](https://okfin33.github.io/moe-reports/books/deepseek-v4-1-flash/)**<br>DeepSeek-V4.1-Flash 讲她怎样把一百万字的记忆压进每字 890 字节，又在百万个沙箱里练成干活的 agent。依据 DeepSeek-V4.1-Flash 技术报告。<br>[在线读](https://okfin33.github.io/moe-reports/books/deepseek-v4-1-flash/)　｜　[离线版](https://github.com/OKFin33/moe-reports/releases/latest) |

想让自己的 agent 读：每本书都有一份带标注的纯文本 `book.md`，网站的 [`llms.txt`](https://okfin33.github.io/moe-reports/llms.txt) 指向它们。

## 做一本

手里有一份模型技术报告，把这段话发给你的 agent（Claude Code、Codex、Antigravity 这类能读写文件、跑命令的都行）：

```text
克隆 https://github.com/OKFin33/moe-reports
按里面的 skills/moe-report/SKILL.md，
把〈报告 PDF 的链接〉做成一本书。
```

它会先读报告，拿几种结构、几个主角形象和故事框架给你挑，写出序章和第一章给你看，你点头了再写完全书，最后交合订本、离线版和发帖配图。你只做创作上的决定；读报告、核对出处、排版、出图、打包都由它做。做到一半停下、换会话或换模型，它读书目录里的 `plan.md` 就能接着做。

电脑上要有 uv 和 Chrome，agent 开场会检查，缺了先问你再装。有图像生成工具更好，没有也能做。

做法写在 [`method/`](method/)，流程在 [`skills/moe-report/`](skills/moe-report/)。

<sub>非官方二创 · 署名与许可见 [LICENSE](LICENSE)</sub>
