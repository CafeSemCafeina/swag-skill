# Swag

*[Leia em português](README.pt-BR.md)*

Your camera roll is a mess. Good. This is a Claude skill that turns it into edits and collages **with you**: your photos, videos, screenshots and memes, in 31 internet-subculture styles.

![The subculture kit](examples/swag-elements.png)

## What it does

1. Finds the idea with you, from a reference you like or from 3 versions made with your photos. Out of ideas? It tells you what to search and where.
2. Separates your **photos** and improves light, color and sharpness, without retouching face or body.
3. Gathers the **elements**: draws what it can in code, downloads what is public domain, and asks you for what only you have (song screenshot, anime frame, logo, object).
4. Writes the **texts**, with options.
5. Builds the **full piece in layers**, in one of 31 styles, and shows everything on a board where each item has a code. Move it yourself or say "E3 smaller".
6. Keeps your material and taste in `me/`, so the next one is better.

## Styles

- **Edit:** green diary, concrete flash, mall goth selfie, blur swag, crunch triptych, cyan cartridge, buffering eyes, vaporwave, liminal pool, breakcore, thorn garden
- **Collage:** windows, photocopy zine, scribbled diary, mosaic cut, tribal desktop, blue night stack, CRT wall, dreamcore, kidcore, coquette
- **Swag:** HUD, digital gothic, chrome editorial, acid rot, bootleg cover, twin stare, webcam scene, seapunk, McBling, acid graphics

Every sigil, smiley, TV and rating box is drawn in code. No logos, no mascots. Want a logo or an anime frame in yours? Bring the file.

![Dream, bling and acid elements](examples/swag-elements-2.png)

![Base elements](examples/elements.png)

## Install

- **Claude Code:** copy this folder to `~/.claude/skills/swag-skill`.
- **Claude app:** download [`swag-skill.zip`](dist/swag-skill.zip) and upload it in your skills settings, with no need to unzip.

Dependencies: `pip install numpy opencv-python-headless pillow onnxruntime`. The cutout downloads a ~170 MB model on first use.

It works best one piece at a time. Send your photos and say something like: "make an edit with these, bootleg game cover mood".

## References and free material

[`references/sources.md`](references/sources.md) lists where to study each style and where to get engravings, textures and photos that are free to use, with how to check the license.

## Privacy

Your photos stay in `me/`, which is in `.gitignore`, and are saved without location, date or device. To share the skill, always use `pack --public`: that folder ships empty.

## Licenses

Code and text: MIT. Fonts: each keeps its own free license, in `assets/fonts/LICENSES.txt`. The cutout model is downloaded from the [rembg](https://github.com/danielgatis/rembg) project.
