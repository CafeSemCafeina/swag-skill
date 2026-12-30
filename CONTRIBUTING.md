# Contributing

*[Leia em português](CONTRIBUTING.pt-BR.md)*

This skill is only as good as the taste inside it, and one person's taste is small. If you lived in a corner of the internet, you know things about it that no search will tell. That is the contribution that matters most here, and **you do not need to code**.

English or Portuguese, both are fine.

## Without code

**"That's not it."** You asked for a style and it came out wrong. [Open an issue](../../issues/new?template=not-it.yml) saying what gave it away: "nobody in scene used that font", "too clean", "that is McBling, not Y2K". One specific sentence is worth more than a paragraph.

**A style that is missing.** [Suggest it](../../issues/new?template=style.yml). Weirdcore, goblincore, angelcore, solarpunk, dark academia and analog horror are still open. So is whatever your group chat invented last week. What helps:

- what it is called, and what outsiders wrongly call it
- 5 things that always repeat: color, texture, type, objects, how the photo is treated
- the mistake that kills it
- what to ask the person for
- links to look at

**A real example.** Made something good with it? Post the piece in an issue and say what you asked for and what you had to fix. What you had to fix is the interesting part.

## With code

### A new style

1. `references/styles.md`: one row in "Find it by name" and one in the "what to ask for" table. Keep the last column concrete: it is what makes the style work.
2. A recipe in a `references/recipes-*.md` file, short, using the same photo constants as the others (`SELFIE`, `HAND`, `PET`...). It has to run by itself.
3. The style name in `README.md`, `README.pt-BR.md` and in the description of `SKILL.md`, if it is something people would ask for by name. Update the count.

### A new element

A function in `scripts/swag.py` (or `scripts/ink.py` for pen and ink) that returns a mask or an `(image, mask)` card, with a one-line docstring. Add it to the function table of the recipes and to the test sheet, then look at the sheet:

```bash
python3 scripts/collage.py --test base.png
python3 scripts/swag.py --test swag.png
python3 scripts/swag.py --test2 dream.png
python3 scripts/ink.py ink.png
```

### The pull request

Put the resulting image in the description, made with your own photo. Say in one line what you were going for. Small ones get reviewed faster: one style or one element at a time.

## Before you call it done

- Does it still read at the size of a phone feed?
- Is there one idea, or five fighting?
- Is anything covering an eye or a mouth by accident?
- Would someone from that scene wince?

If you are not sure about the last one, say so in the PR. Someone will know.

## What does not get in

- **Someone else's work.** References are a language: link them, learn from them, never trace, crop or copy them. No real logos, characters, album covers, rating marks or lyrics.
- **Someone else's face.** Only post photos of yourself or of people who agreed. No minors.
- **Files without a clear license.** Fonts, textures and engravings need a link to a license that allows sharing.
- **Retouching bodies or faces**, and anything sexual, hateful, or that promotes self-harm or eating disorders. Some of these scenes have a dark side. We take the look, not that.
- **Your `me/` folder.** Git ignores it. Do not force it.

## License

Code and text you send go in under the [MIT license](LICENSE) of the project. Pieces and photos you post stay yours, and only go into the repository if you say so.
