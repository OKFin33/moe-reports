# production

- `prompts/`：每张插图的生图提示词，以及官方章鱼娘的参考图（MIT，`LICENSE-minimax-pet.txt`）。`out/` 是本地生成目录，不入库；需要以已有立绘作参考时，直接用 `../assets/` 下的 webp。

出图用 Antigravity CLI，在仓库根目录运行：

```sh
agy -p "$(cat books/minimax-m4/production/prompts/<名字>.md)" --add-dir . --print-timeout 600s
uv run --with pillow python tools/build.py books/minimax-m4 art <名字> [--cutout]
```
