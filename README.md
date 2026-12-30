# Swag

*[Leia em português](README.pt-BR.md)*

You always wanted to be one of those stylish, pretty people on Pinterest. You even have the board, full of weird subculture refs you saved at 3 a.m. and never used.

The style and the taste were already yours. **Now Claude does the boring part.**

Your camera roll is a mess. Good. This is a Claude skill that turns it into edits and collages **with you**: your photos, videos, screenshots and memes, in 32 internet-subculture styles.

| ![A guy stepping out of a trail of old computer windows, titled LOG OFF?](docs/log-off.jpg) | ![Four photos with the face always hidden, titled #FACEREVEAL](docs/facereveal.jpg) | ![A tattooed hand reaching for the camera among ink crosses, red sigils and a spider](docs/mimi-numinum.jpg) |
|:---:|:---:|:---:|
| **Log off?**<br>webcore, old windows | **#FACEREVEAL**<br>#swag, internetcore | **mimi numinum**<br>cybersigilism in ink |

Phone photos in, these out. The windows, crosses, sigils, smileys, lace and handwriting are drawn in code. The spider is traced from a real tattoo.

## How a piece is made

You bring taste, story and the joke. Claude brings art direction, technique and finish. The order never changes: **photos, elements, texts, full piece**.

![Board of Log off?: photos, elements, texts and the full piece](docs/board-log-off.png)

1. **Photos.** Picks the best ones with you and improves light, color and sharpness. Never retouches face or body.
2. **Elements.** Draws what it can in code, downloads what is public domain, and asks you for what only you have: a song screenshot, an anime frame, a logo, an object with a story.
3. **Texts.** Writes the line and a few options, in different fonts.
4. **Full piece.** Stacks everything in layers, so any single thing can still move.

![Board of #FACEREVEAL: photos, elements, texts and the full piece](docs/board-facereveal.png)

Every item gets a code. Drag it yourself or just say it: "E3 smaller", "swap F2", "use T1c". Only that layer changes.

![Board of mimi numinum: photos, elements, texts and the full piece](docs/board-mimi-numinum.png)

These boards have Portuguese labels because that is the language I was talking in. Yours can be in English too. In the Claude app the board is an editable canvas. Anywhere else it is an HTML page you look at, and changes come by asking.

**No idea yet?** Say so. You get 3 versions made with your own photos, or a short list of what to search and where.

## Install

**Claude Code**

```bash
git clone https://github.com/CafeSemCafeina/swag-skill ~/.claude/skills/swag-skill
pip install numpy opencv-python-headless pillow onnxruntime
```

**Claude app:** download [`swag-skill.zip`](dist/swag-skill.zip) and upload it in your skills settings, with no need to unzip.

The cutout downloads a ~170 MB model on first use.

## Use it

Send your photos and talk normally:

- "make an edit with these, bootleg game cover mood"
- "I want something cybersigilism with my tattoo in it"
- "no idea, surprise me with 3 versions"

It works best one piece at a time: all the attention goes into one image.

## Styles

- **Edit:** green diary, concrete flash, mall goth selfie, blur swag, crunch triptych, cyan cartridge, buffering eyes, vaporwave, liminal pool, breakcore, thorn garden
- **Collage:** windows, photocopy zine, scribbled diary, mosaic cut, tribal desktop, blue night stack, CRT wall, dreamcore, kidcore, coquette
- **Swag:** HUD, digital gothic, chrome editorial, acid rot, bootleg cover, twin stare, webcam scene, seapunk, McBling, acid graphics, ink relic

They are visual languages, not templates. Mix two, with one clearly in charge. [`references/styles.md`](references/styles.md) says what each one asks for.

<details>
<summary><b>See the elements it draws</b></summary>

![Subculture kit: windows, CRTs, sigils, smileys, tribal](examples/swag-elements.png)

![Dream, bling and acid kit](examples/swag-elements-2.png)

![Base elements](examples/elements.png)

![Pen and ink kit: filigree cross, jewels, sigil, vines, unreadable writing](examples/ink-elements.png)

</details>

No real logos, mascots or characters are drawn. Want a logo or an anime frame in yours? Bring the file.

[`references/sources.md`](references/sources.md) lists where to study each style and where to get engravings, textures and photos that are free to use, with how to check the license.

## It learns your taste

With your OK, your best photos and what you like or hate go into `me/`, and the next piece starts from there. In Claude Code the folder stays on your computer. In the app, ask Claude to pack the skill at the end and save the new file over the old one.

`me/` is in `.gitignore`, and photos are saved without location, date or device. To share your copy, use `python3 scripts/stash.py pack swag-skill.zip --public`: that folder ships empty.

## What is inside

| Path | What |
|---|---|
| `SKILL.md` | the process Claude follows |
| `scripts/collage.py`, `swag.py`, `ink.py` | photo treatment, cutout and every drawn element |
| `scripts/board.py` | layers and the board |
| `scripts/stash.py` | your photos, and packing the skill |
| `references/` | styles, code recipes, sources, how to shoot better |
| `me/` | yours. Empty here |

## Contributing

The most useful contribution is taste, and it needs no code: tell us [what came out wrong](../../issues/new?template=not-it.yml), or [which style is missing](../../issues/new?template=style.yml). Details in [CONTRIBUTING.md](CONTRIBUTING.md).

## Licenses

Code and text: [MIT](LICENSE). Fonts: each keeps its own free license, in [`assets/fonts/LICENSES.txt`](assets/fonts/LICENSES.txt). The cutout model is downloaded from the [rembg](https://github.com/danielgatis/rembg) project.

The images in `docs/` are not under MIT: that is my face and my tattoos. Make your own, that is the whole point.
