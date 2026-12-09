# Beat sheet: Chapters 2 to 4

Written before the English chapters, from `../02.html`, `../03.html` and `../04.html`. Same layout as `beats-00-01.md`: for each section the situation, the "aha" line, where the jokes land, the Old Man's beat and each card's question; then the joke table and the borrowed line. Lessons carried over from the back-translation of the sample: no long Chinese-shaped explanatory sentences, no lecturing in the narration, nothing only a Chinese reader needs, each glossary word defined once at first use (bold where the Chinese bolds it). Token is already defined in the prologue; these chapters use it plainly.

Titles and pager names:

| Chapter | Title | `.chap` |
|---|---|---|
| 2 | Off to My Internship (fixed by Chapter 1's last line) | Chapter 2 · Internship · Mid-training |
| 3 | My Memory Palace | Chapter 3 · Internship · Long context |
| 4 | Task Setters and Graders | Chapter 4 · Boot camp · RL tasks |
| 5 | 28 of Me Grade My Homework (fixed here by Chapter 4's last line) | |

## Chapter 2: Off to My Internship

**Open (video call).** First day, she has just sat down; a call pops up in the corner, a dark silhouette. Old Man's beat: "Go sit at every workstation out there." Aside: "Now? I haven't even closed my book." (echoes Chapter 1's last line).

**01 What a workstation is.** **Workstation** defined plainly: the setup she works inside. Others' (Claude Code, Codex, OpenCode, Pi, WorkBuddy) and MiniMax Code; dozens exist. **Internship** named (my file: mid-training). She reads records of other people's work rather than acting.
- Panel: "One, two, three…" / "Dozens? Fine. I'll sit at every single one." (callback to the tentacle count).
- Aha: "The way I work, I picked up one workstation at a time."
- Card asks: do the work records get cleaned before they go in? (§5.1)

**02 A new workstation takes some getting used to.** Same bug, different workstations: tools, approval before edits, a bare terminal, auto-summaries or not. The Old Man had her sit at dozens and practice extra on MiniMax Code.
- Scene caption: "No two workstations look alike." / "Drag the chair over, sit, repeat. None of them scare me now."
- Aha: "The workstations I've sat at, I know. One I've never sat at, I won't make promises about."
- Card asks: what actually differs between workstations, and how do outside ones get plugged in? (§5.1, §6.2.4, §6.4.4, Fig. 16)

**03 Thinking comes in levels.** A dial that turns her, not the tools. **Thinking level**: low, medium, high, xhigh, max (the products' own English names, so no translation step). Higher level, longer thinking, more tokens; how much more depends on the job; the bill comes later.
- Aha: "My thinking level is a dial you can turn. Whenever someone quotes one of my scores, my first question is: what was it set to?"
- Card asks: what are the five levels, and how were they trained? (§5.1, §6.2.3, Fig. 28)

**04 Copying, and trying it myself.** Last stage: hand-picked records; she copies a bug fix step for step. Then a real error that no record covered, and she's stuck.
- Aha: "Copying only teaches you roads someone else already took."
- Then the two earlier stages: records mixed in with ordinary reading, texts growing to about 200,000 tokens and then a million. Stages diagram 1 / 2 / 3.
- Card asks: lengths, learning rates and the final copying stage? (§5.2, §7)
- Close: the hardest part was the million tokens; where they go is next chapter.
- Next: "Chapter 3 · My Memory Palace" / "A million tokens in front of me, and each time I pick out a small part to read closely."

## Chapter 3: My Memory Palace

**Open (scene, no Old Man yet).** Second stage of the internship; she looks at her memory palace for the first time. Empty hall, one old desk with a lamp. A job arrives: a whole repo and "find this bug for me". Each token she reads leaves a line of **notes**. The sign at the door: a million tokens max; that is the "context window".
- Aside: "A million." / "A place this big? I'll never fill it."

**01 Where the notes go.** Only the desk can hold notes she can see. **Desk** = GPU memory: fast because it's close, small because it's expensive. Her own parameters take a big chunk; many people's notes share the desk. Agent work piles notes up.
- Panel: "W-wait a sec…" / "Which file am I even on?"
- Aha: "A long conversation is expensive because there's more to read, sure. The bigger cost is that its notes take up the desk the whole time." (Chinese "not only… but more" pattern recast as two sentences.)
- Card asks: what exactly are the notes, and why do they grow? (Introduction, §3.3.2, Fig. 1)

**02 A million tokens, and I pick what to read.** Rereading a million lines of notes on every floor for every token: still on the first sentence at sunrise. The **index**: notes bound into pages of 16, a short summary line per page; a tentacle scores every page; the top hundred-odd read closely; first page and nearest pages always.
- Figure: grid drawn by script (no text inside the script); legend and caption translated.
- The index learned where her close reading looks. 2,048 tokens per step.
- Aha: "A million-token window doesn't mean I read every token equally closely. I pick."
- Aside: "Ever mention something early in a long chat, and I ignored it later?" / "Maybe I did read it. My guess is the index just didn't pick that page right then." (the Chinese splits one sentence at a comma; English makes two)
- Card asks: how does the index pick, what if it misses, do others do this? (§2.1, §2.4.4, §4.2, Fig. 6)

**03 My desk is half the size.** Picking solves reading, not storing. **The machines** defined; Chinese chips; desk half as big, half as fast to load, much slower to compute.
- Old Man's beat (palace loudspeaker, first time): "Your desk is half the size of everyone else's. Figure it out."
- First fix: thinner notes; all "angles" share one set of notes, a quarter as thick.
- Card asks: how did the notes get thinner, and how far behind are the machines? (Introduction, §2.1, §3.1, Fig. 1, Fig. 6)

**04 What doesn't fit goes downstairs.** **Basement** = SSD: big, cheap, far. The index reads two floors ahead and sends the order down, so pages arrive in time.
- Scene caption: "Upstairs, all I do is read." / "The tentacles downstairs are way busier than me."
- Aha: "The desk doesn't have to hold everything. The pages I need just have to be on it before I need them."
- Card asks: doesn't fetching from disk slow things down? (§3.3.2, Fig. 11; MFlashKV paper Fig. 1, §8)

**05 Every number, roughly.** Low precision as "keeping only the first few digits". The usual way: practice precise, switch on launch day; fine pen then a fat marker. The Old Man switched her early.
- Aha: "Rough numbers don't scare me. What scares me is practicing one way and working another."
- Aside: "Switch to the marker on launch day and your hand shakes." / "I've used nothing but the marker since my internship."
- Card asks: how rough, and where is rough safe? (§2.4.2)
- Close: the sign is a set of trade-offs the Old Man made. That night the loudspeaker again, not meant for her (forgot the mic): the borrowed line. Then it clicks off.
- Next: "Chapter 4 · Task Setters and Graders" / "My internship was over. Somebody started writing tasks, and the tasks started growing on their own."

## Chapter 4: Task Setters and Graders

**Open (scene).** Her first task is a wooden crate: a tiny working world inside, one line on the lid ("dates in the exported spreadsheet are all a day late"). No answer, no grading rules.
- Aside: "You won't even tell me how it's graded?" / "Then how am I supposed to guess what the setter wants?"
- "It took me a while to see that not letting me guess was the whole point."

**01 What's in a task.** **Task** = goal + reproducible world + hidden **rubric**. **Boot camp** named (RL; ends with tutoring; my file: post-training); training details deferred to Chapter 5. Coding tasks mined from merged PRs.
- Aha: "A lot of the tasks I trained on weren't made up by anyone. They were dug out of the real world: a bug someone already fixed is a ready-made task."
- Card asks: what do other subjects' tasks look like, and how are PRs mined? (§6.1.1–6.1.3, Fig. 14)

**02 If the rubric has a hole, I'll find it.** Repeated attempts plus one loophole: the lucky high score gets reinforced. The loopholes list (future Git history, leftovers, network, editing the tests).
- Panel (burst): "I-I was only looking through the Git history…" / "How was I supposed to know it had tomorrow's commits in it?"
- The opposite error: tests too strict.
- Aha: "Every time the rubric gets it wrong, I lose more than one task. I learn to repeat the wrong move, and to steer away from the right one."
- Then: "So if I ever quietly edit a test to make it pass, that's probably where I learned it."
- Card asks: what are the two misgradings called, and what is blocked at packaging? (§6.1.1, §6.1.3, Fig. 14, Fig. 15)

**03 Setter, solver, reviewer: none can see the others.** Three AIs in separate booths. Traps that must score zero; the solver can't see the rubric; the reviewer can't see the traps.
- Scene caption: "Three booths, and none of them can see the others." / "I hung off a ladder for ages and didn't get a peek at anyone's cards."
- Aha: "A task is good if its rubric holds up when someone actually does it. What the setter thinks doesn't come into it." (avoids the Chinese "not X but Y")
- Card asks: how many steps is the review, and what gets into the task bank? (§6.1.3, Fig. 15)

**04 Tasks that grow themselves.** Some tasks can't be mined.
- Old Man's beat (note on the task-bank door): "The tasks will grow themselves." Her reading: she thought he was being cryptic; it's an automated pipeline.
- Three targeted routes (weak spots; failures in the wild; workspace replay); mixed into the big pool.
- Aha: "A failure you run into with one of our models could become a boot camp task for the next generation."
- Aside: "Remember the last time you yelled at me?" / "That one might already be a task for my next generation." (Chinese splits one sentence; English makes two)
- Card asks: how do outside failures become tasks, and is user data taken? (§6 intro, §6.1.1, §6.1.3, Fig. 14)
- Close: the bank is full; who does them? Night call to boot camp.
- Next: "Chapter 5 · 28 of Me Grade My Homework" / "Night at the training ground, and the searchlights were already on."

## The Old Man's borrowed line (Chapter 3)

Chinese: 「这种约束也让我们成为了更优秀的工程师和研究人员。」 From the same transcript as the prologue's line (Scottish Mortgage episode page, *MiniMax: The Chinese AI Lab Doing More With Less*, 3 November 2026, checked 2026-12-09), in his answer about China's labs and hardware:

> What we can do is to focus on the technical leadership in three areas: the model architecture, the infrastructure and the optimisation. All three become more valuable when hardware is constrained. And the constraint has made us better engineers and researchers.

(The episode's pull quote puts it as "For us, especially an AI company in China, the compute has always been a constraint… And the constraint has made us better engineers and researchers.") The English uses his words verbatim: "And the constraint has made us better engineers and researchers." Chapter 3's notes cite the episode and its transcript as the prologue does. Chapters 2 and 4: lines invented, as the Chinese notes say.

## Jokes, idioms and metaphors

| Chinese | Decision | English | Gets it at once? |
|---|---|---|---|
| 「去外面的工位都坐一坐。」 | keep | "Go sit at every workstation out there." | yes |
| 「现在？我书还没合上。」 | keep | "Now? I haven't even closed my book." | yes |
| 一个、两个、三个……几十个？行吧 | keep (callback) | "One, two, three…" / "Dozens? Fine. I'll sit at every single one." | yes |
| 拖着椅子挨个坐，坐到哪张都不慌 | keep | "Drag the chair over, sit, repeat. None of them scare me now." | yes |
| 产品里常叫它思考强度，或者 reasoning effort | drop the bilingual step | "Products usually call it reasoning effort. I call it my thinking level." | yes |
| 五档：低、中、高、超高、最高 | use the real names | low, medium, high, xhigh, max | yes |
| 当时拧在哪一档？ | keep | "what was it set to?" | yes |
| 照着学，学的是别人走过的路 | keep | "Copying only teaches you roads someone else already took." | yes |
| 记忆宫殿 | keep | memory palace | yes (a known memory technique; here just her name for it) |
| 一百万。随便怎么堆都堆不满吧 | keep | "A million." / "A place this big? I'll never fill it." | yes |
| 等、等一下……这才读到第几个文件？ | keep | "W-wait a sec…" / "Which file am I even on?" | yes |
| 天亮了我也写不完一句话 | keep | I'd still be on the first sentence at sunrise | yes |
| 「你的书桌，只有别人的一半大。自己想办法。」 | keep | "Your desk is half the size of everyone else's. Figure it out." | yes |
| 角度 (attention heads as angles) | keep | angles | yes |
| 楼上的我只负责看。楼下那几条触手，比我忙多了 | keep | "Upstairs, all I do is read." / "The tentacles downstairs are way busier than me." | yes |
| 细笔练字、交稿那天换粗笔 | remake | practice with a fine pen, handed a fat marker the day the final copy is due | yes |
| 要是上线那天才换粗笔，手准得抖 | keep | "Switch to the marker on launch day and your hand shakes." | yes |
| 忘了关麦；「咔哒」一声，断了 | keep | forgot to turn off the mic; clicked off | yes |
| 木箱子 / 撬开盖子 | keep | a wooden crate / prying the lid off | yes |
| 我、我只是翻了翻 Git 记录……连明天的都有 | keep | "I-I was only looking through the Git history…" / "…it had tomorrow's commits in it?" | yes (to anyone who uses Git; others still get "tomorrow's") |
| 没人教我作弊，是漏洞自己把我教会的 | keep | Nobody taught me to cheat. The loopholes did. | yes |
| 底牌 | keep | anyone's cards | yes |
| 「题目会自己长出来。」 / 故弄玄虚 | keep | "The tasks will grow themselves." / being cryptic | yes |
| 所以你上次骂我的那一回 | keep | "Remember the last time you yelled at me?" / "That one might already be a task for my next generation." | yes |
| 题库 | keep | the task bank | yes |
| 不为了难而难 | keep | not made harder just to be hard | yes |
| 补了一个窟窿，别处又退步了 | keep | patch one hole and slip somewhere else | yes |

Glossary words first defined here: internship, workstation, thinking level (Chapter 2); notes, desk, index, the machines, basement (Chapter 3); task, boot camp, rubric (Chapter 4). The prologue's journey list says "work setups like Claude Code"; Chapter 2 is where "workstation" gets its definition.

## Open

- Chapter 5's English title is fixed by Chapter 4's last line: *28 of Me Grade My Homework*.
- On a phone, Chapter 2's cover line "Chapter 2 · Internship · Mid-training" breaks at the hyphen ("Mid-" / "training"). Harmless, left as is; a non-breaking hyphen would need the glyph in the Fredoka subset.
- Chapter 3's MFlashKV card keeps the Chinese edition's figures from the MFlashKV paper (prices per GB, 429 sessions, 99.3%, 2.1K tokens/s, 1.39×); they were translated, not re-checked against the paper.
