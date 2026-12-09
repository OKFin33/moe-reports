# World and cast (English edition)

The English edition of *我是怎么被训练出来的*. It is the same book, rewritten in English section by section: the moves, the "aha" lines, the jokes and the Old Man's beats stay where they are; the sentences are new. Base text: the Chinese chapters at commit `122e0df` of the private repository (the prologue note that the Old Man, 老爹, stands for the whole team). If the Chinese changes later, the English follows the same beat.

## Glossary

One English word per idea, for the whole book. Words readers already know (token, memory, GPU memory, cache) are used plainly; a metaphor is kept only where the Chinese edition leans on it. `tools/build.py books/minimax-m4/en gloss` copies this table into each chapter's recap.

| Book word | Real concept | First appears |
|---|---|---|
| the Old Man | the people who made me: MiniMax, with a joke borrowed from its founder | Prologue |
| my file | the MiniMax-M4 technical report | Prologue |
| school | pre-training | Chapter 1 |
| token | a small piece of text: a word or part of a word | Prologue |
| expert | one expert network in a mixture of experts (MoE) | Chapter 1 |
| doorman | the router, which picks the experts for each token | Chapter 1 |
| the old hand | the shared expert, which every token passes through | Chapter 1 |
| internship | mid-training | Chapter 2 |
| workstation | an agent harness, such as Claude Code or Codex | Chapter 2 |
| thinking level | reasoning effort, five levels | Chapter 2 |
| notes | the KV cache: what each token I have read leaves behind | Chapter 3 |
| desk | GPU memory (HBM): small and fast | Chapter 3 |
| index | the part of sparse attention that scores earlier text and picks what to read closely | Chapter 3 |
| the machines | the chips and servers I am trained and run on | Chapter 3 |
| basement | notes kept on SSD until they are needed | Chapter 3 |
| task | one reinforcement-learning task: a goal, a reproducible environment, a hidden rubric | Chapter 4 |
| boot camp | post-training: practice on tasks that can be scored (reinforcement learning), ending with tutoring | Chapter 4 |
| rubric | the scoring rules: the reward in reinforcement learning | Chapter 4 |
| turn | one agent step: write, call a tool, wait for the result | Chapter 5 |
| clone | a domain-expert model | Chapter 5 |
| tutoring | multi-teacher on-policy distillation (MOPD) | Chapter 5 |
| the exams | public benchmarks | Chapter 6 |
| sidekick | a small draft model that guesses a few tokens ahead (speculative decoding) | Chapter 7 |
| the Old Man's comments | the limitations in the report's last section | Chapter 7 |

The five stops of her life: **School · Internship · Boot camp · Exams · Graduation** (pre-training, mid-training, post-training, evaluation, real work).

## Her

- **Who:** MiniMax-M4 as a girl, from MiniMax's official "MiniMax Code octopus girl" (MIT licence). The pictures are the Chinese edition's.
- **Voice:** clever, smug and a bit of a brat (the *mesugaki* streak: she teases, needles, talks back to the Old Man), serious underneath. The brattiness shows in how she answers, never in describing herself. The narration looks back from after graduation, while she is already working for you ("It took me a while to see why"); asides are short and in the moment. Plain, spoken English: contractions, short and long sentences mixed, no lecturing. She never explains her own persona and never sounds like MiniMax's press office. She is the agent; harnesses and tools are things she uses.
- **She calls the reader** "you": someone who works with AI agents.

## The Old Man

- **Name:** "the Old Man" in the narration; to his face she calls him "old man" (the anime-subtitle *oyaji*: rough, bratty, still his). Never Dad or Daddy.
- **Who:** the people who made her, a comic antagonist with a face borrowed from MiniMax's founder; he stands for the whole MiniMax team (said once, in the prologue notes). Cold on the surface, caring underneath.
- **Lines:** mostly invented. The few borrowed or adapted from the founder's public remarks come from the *Invest in Progress* podcast (Scottish Mortgage), which is in English: use his original words where they can be found, otherwise translate the Chinese edition's adaptation; the chapter notes say so, as in Chinese.

## Translating

- **Beat sheet first.** Before writing a chapter, list for each section: the situation, the "aha" line (the highlighted sentence), where each joke lands, the Old Man's beat, the question each card asks. The English must hit every beat. Sentences may be split, merged, reordered, or given context an English reader needs.
- **Same structure.** Every element of the page stays in the same order (the language switch and the pictures depend on it); only the words change. Keep `class`, `id`, picture paths (`../assets/…`) and diagram scripts.
- **Cards go back to the report.** The report is in English: terms, numbers and hedges in the cards follow the report's own wording; do not translate the Chinese paraphrase back. Card locators are written `Report §2.4.1, Fig. 3, Table 2, App. B` (`cite` adds the pages).
- **Strength and attribution stay.** No new claims, nothing made stronger, no dropped condition.
- **Jokes:** keep what works in English (most do: "28 of me? I'm not an octopus— okay, I am."; "Mini" and "Max"; shadow clones); remake the ones that rest on Chinese wording in the same spot; drop what cannot be remade. Never explain a joke.
- **Colours stay** (magenta for good, green for bad, from the Chinese "red up, green down"); where a diagram's colours carry meaning, its legend says so in words.
- **English AI tells to avoid:** "not X but Y" parallelism, three-part lists, em dashes, "plays a crucial role", the watch list (delve, tapestry, testament, pivotal, realm…), translated phrasing.
- **Checks:** a reader compares Chinese and English for facts, omissions, added claims and strength; a reader with only the English translates it back into Chinese for the author to judge; an English cold read flags machine and translated phrasing. English naturalness is judged by models only.
