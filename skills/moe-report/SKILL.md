---
name: moe-report
description: Turn a frontier-model technical report (a PDF such as a model's tech report or system card) into an illustrated popular-science memoir told by the model itself, in Chinese or English, in the moe-reports format — story-level main text, folded cards with linked citations, a consistent anime cast. Use when the user wants to make a "moe report" / 萌化技术报告 / 把技术报告做成二次元科普书, or asks to continue or translate a book under books/ in this repository.
license: MIT
compatibility: Works inside a clone of https://github.com/OKFin33/moe-reports. Needs uv (it fetches the Python packages the build tools use) and Google Chrome or Chromium; an image-generation tool is optional.
---

# 做一本 moe report

你要带着用户，把一份技术报告做成一本书。用户做创作上的决定，其余的你做完：读报告、核对出处、写、排版、构建、检查。

这个 skill 在 moe-reports 仓库里运行。不在仓库里，先 `git clone https://github.com/OKFin33/moe-reports` 再进去。下文路径都从仓库根目录算。

## 先读

- `method/README.md`：这种书是什么、给谁看、甜区（正文只讲到「原来如此」，机制和数字进卡片）、每章结构、写作流程。
- `method/world-building.md`：主角、对手、视角、对照表怎么设计。
- `method/checks.md`：读稿清单。只给你自己读稿用，不塞进写正文时的提示里。
- 示范：`books/minimax-m4/`，一本做完的书。只从它学三样：一章页面怎么搭、卡片和出处怎么写、正文讲到多深。它的故事框架（毕业那天回看成长档案）、场景、比喻、反派的造型和出场方式、插图构图，都是那一本自己的选择，新书不沿用；新书的框架在第 3 站和用户一起定。`books/minimax-m4/production/prompts/` 是那本书的出图提示词，不是模板，出图照 `templates/prompt-character.md`。读全书的文字，看 `book.md`（带标注的文本版）比读 HTML 省事；看页面长什么样，看各章 HTML 或 `shots` 截图。

## 怎么带用户

- 每个决定点：先给 2 到 3 个具体候选，每个一句取舍，标出你推荐哪个。用户一句「你定」，就按推荐走。候选怎么写，见 `references/candidates.md`。
- 用户只管创作上的决定：篇幅、结构、角色、语气、尺度。核对、出处、排版、构建不拿去问。
- 每到一站都交能看的东西：页面截图、候选图、做好的章节，不只交文字汇报。截图用 `build.py` 的 `shots`（命令见文末）。
- 所有决定和进度写进 `books/<书>/plan.md`（从 `templates/plan.md` 复制）。每一站结束先更新它，再回复用户。换会话、换模型的人，读它就能接着做。

**必须停下来等用户的只有三处：** 结构（第 2 站）、主角（第 3 站）、样章（第 4 站）。其余按推荐往下做，交付时一起给用户看。

**快速模式：** 用户开场说「全交给你」，就在开场问完后一路做到样章，三处决定都按推荐，写进 `plan.md`，在样章那里一次给用户看、一次改。

## 五站

### 1. 开场（几分钟）

问清楚，没说的给默认值：
- 报告的链接或文件。
- 给谁看。默认：用过 AI agent、没读过训练论文的人。
- 想做多大：三章小册子、五到七章标准版、按报告铺开的完整版。默认标准版。
- 用什么语言写：中文或英文。默认中文。英文书的 `source.json` 写 `"lang": "en"`，样式用 `templates/book.en.css`（字体和界面文字跟着换），写法照 `references/translation.md` 里「英文」的几条。
- 手上有没有能用的图像生成工具。没有也能做，见「没有图像工具时」。

然后：
1. `tools/doctor.sh`：检查环境。缺 uv 或 Chrome，告诉用户要装什么、为什么，经用户同意再装。
2. 起一个书目录：`books/<名字>/`，名字用小写字母和连字符。从 `templates/` 复制 `book.css`、`outline.md`、`world.md`、`plan.md`、`social.html`；`chapter.html` 是每一章的起点，写到哪章复制成哪章（`00.html`、`01.html`……），不留原名。再写 `source.json`：`{"report": "<报告页面的网址>", "description": "<一句话简介>"}`，网站地址等发布时再加。
3. `tools/fetch-report.sh books/<名字> <报告 PDF 地址>`：下载报告、抽出文字，只在本地读，不入库。再跑一次 `tools/fetch-fonts.sh`（下载完整字体，之后每次构建按用字裁剪）。

### 2. 读报告，定结构（停下来等用户）

1. 读完报告，写一份「报告地图」交给用户，五到十行：报告讲了什么；哪几处最能让读者说「原来如此」，尤其是用 agent 的人平时会碰到的现象；哪几处报告写得特别薄或特别厚。
2. 给 2 到 3 个结构候选，每个写清：怎么排（按模型长大的顺序／按读者会问的问题／只挑一两个最热的点）、几章、每章一句话、这个结构的卖点和代价。章数跟着报告和用户要的篇幅走，没有固定章数。
3. 用户选定后，写 `outline.md`：每章的故事、正文的「原来如此」、至多一个数字、对手出场的那一拍、要哪些图、卡片问什么，以及这一章能用的事实和报告节号。

### 3. 选角和语气（停下来等用户）

给候选，用户选定后写 `world.md`：
- **主角：** 报告里的那个模型，第一人称。形象按这个顺序找：官方形象；圈里已经成型的二创形象（署名原作者，照原作者给的条件用）；按品牌的公开元素新设计。每个候选写明出处和许可，有图就附图。本书的许可跟着主角形象走，写进 `plan.md`。
- **对手：** 给主角制造问题的人。候选例如：借创始人的梗（脸永远藏起来）、严格的导师、竞品模型、不要对手。
- **语气和尺度：** 玩梗玩到什么程度；哪些不碰。
- **故事框架：** 她从什么时刻、在什么地方讲起，读者在哪听她讲。从这份报告的主题里找，给候选，不从示范书里搬。
- **她怎么说话：** 按 `method/world-building.md`「她怎么说话」写进 `world.md`：她的性格怎么从说话方式里出来，以及哪些话不是她的（公司口吻、自报人设、硬凹的玩笑）。
- **比喻：** 先用大白话，必要时才比喻，比喻用日常经验，不换成另一个专业领域的说法；对照表只记真正用到的几个（见 `method/world-building.md`「比喻和对照表」）。

有图像工具的话，这时先出主角的全身立绘和几张表情差分，给用户看。

### 4. 样章（停下来等用户）

1. 按 `method/README.md` 的写作流程，写序章和第一章：先把要用的事实整理成中文笔记，再写正文和台词，正文定稿后另写卡片。
2. 卡片标题下的小字只写定位，以「报告」开头（「报告引言、6.2.3，图 16」「报告 4.1、表 2、附录 C」），然后跑 `cite`，它会把小字变成带页码的链接；认不出的节号会让它停下并说出是哪一条。报告以外的来源写进卡片的 `data-also`（见 `method/checks.md` 第 14、15 条）。
3. 读稿：自己按 `method/checks.md` 查一遍。再开一个不带上下文的子 agent 冷读：跑过 `book` 后，`books/<书>/book.md` 是全书的带标注文本，把这一章去掉 `[卡片]` 到 `[卡片完]` 之间的行交给它，问它哪里读不懂、哪个词没交代、学到了哪两件事，以及哪句听着不像她在跟你聊天（像公司在表态、像旁白在夸报告、像在介绍自己的人设、像硬凹的玩笑）；它说不清或挑出来的地方整块重写。另外自己按 `method/checks.md`「声音」几条查一遍。没有子 agent，就自己按「合上卡片也读得懂」一条逐句查。
4. `fonts`、`book`、`shots`，把截图和页面路径交给用户。用户的意见改完，文风就定了，记进 `plan.md`。

### 5. 量产和交付

1. 其余各章分批写，每批两三章，写完给用户看截图；用户没意见就继续。
2. 全书写完：通读一遍查前后说法是否一致，再跑 `cite`、`fonts`、`book`、`single`（离线单文件版），`social`（发帖配图和链接预览图，改 `books/<书>/social.html` 选画面）。
3. 问用户要不要发成网页。要发的话，网址写进 `source.json`，跑 `meta`，再按用户的 GitHub 账号说明怎么开 Pages。推送、公开、发帖都先问用户。
4. 把书加进书架：网站首页（根目录的 `index.html`）加一张书目卡片，README 的「书架」表格加一行；书的 `source.json` 里 `home` 写网站首页的地址。

## 把一本已有的书翻成另一种语言

用户说「把 books/<书> 翻成英文」时走这一条，不重做五站。照 `references/translation.md` 做：先冻结底本，写译本的 `world.md`（称呼、对照表、口吻），按节拍表重写样章，三路验收（对照核对、只给译文的回译、冷读），用户读回译定了文风再分批翻完。译本放进书目录下以语言代码命名的子目录（`books/<书>/en/`），图和报告用上一级的；两种语言都在时，合订本右上角会出现切换。示范：`books/minimax-m4/en/`。

## 构建命令

在仓库根目录跑，uv 会按脚本头自己装好要用的 Python 包：

```sh
uv run tools/build.py books/<名字> cite     # 卡片出处变成带页码的链接
uv run tools/build.py books/<名字> fonts    # 按用字裁剪字体（先跑过一次 tools/fetch-fonts.sh）
uv run tools/build.py books/<名字> book     # 装订成一页翻页的 index.html，同时写出给 agent 读的 book.md 和网站根目录的 llms.txt
uv run tools/build.py books/<名字> shots    # 截图，电脑和手机各一张
uv run tools/build.py books/<名字> single   # 离线单文件版
uv run tools/build.py books/<名字> social   # 发帖配图和链接预览图（按 social.html）
uv run tools/build.py books/<名字> meta     # 链接预览标签（需要 source.json 里的网址）
uv run tools/build.py books/<名字> art <名字> [--cutout]   # 生成的图转成 webp；--cutout 抠掉白底
# 译本照样跑，书目录换成 books/<名字>/en
```

正文改过之后，依次跑 `cite`、`fonts`、`book`，再 `shots` 看一眼。

## 没有图像工具时

书照样能做。头像和立绘的位置先不放图，台词照写；情景图的位置空着。每张图的提示词写进 `plan.md` 的「待出图」（照 `templates/prompt-character.md` 写），用户自己出图后放进 `books/<书>/production/out/`，用 `art` 转成 webp 放回。不要拿别的书的角色图顶替。

## 规矩

- 事实只来自报告，每条都能指出节号；数字是报告方自报的。属于解读的，写明是主角的理解。
- 借用真人的公开言论要有一手出处；正文不标哪句是原话，页尾统一说明（见 `method/world-building.md`）。没有明显贬义的玩笑可以，有贬义的不写。
- 正文不放链接、不放节号；出处只在卡片标题下那一行。
- 非官方二创：页尾写明，不替报告方说话，不暗示官方出品。
- 不删、不改 `books/` 下别人的书。
