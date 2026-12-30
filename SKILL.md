---
name: swag-skill
description: Makes digital collages and edits together with the person from their own photos, videos, screenshots and memes, one piece at a time, in 32 internet-subculture styles (Y2K, scene, mall goth, webcore, cybersigilism, vaporwave, seapunk, dreamcore, liminal, McBling, kidcore, coquette, breakcore, acid graphics, bootleg game cover, blurry flash swag, CRT, zine, HUD, scrapbook, chrome). Separates photos, elements and texts, builds the piece in editable layers on a board, says what is missing and keeps a personal stash for next time. Use it whenever someone sends photos and asks for an edit, collage, montage, photo dump, carousel, cover, poster, swag or "an edit in this style" (in Portuguese, edição, colagem, montagem), even if they never say collage or the name of the skill.
---

# Swag

Collage made **with** the person, not for them. They bring taste, story and the joke; you bring art direction, technique and finish. What separates a good piece from a generic one is, in this order: **choice of photos, one single idea, clean edges**. Effects come last.

## Files

- `scripts/collage.py`: base elements and treatments, styles 1 to 7. Do not rewrite them from scratch.
- `scripts/swag.py`: the base plus the subculture kit (sigils, smileys, CRTs, fake covers, rhinestones, bows, pool rooms, liquid metal), styles 8 to 30.
- `scripts/ink.py`: pen and ink drawn in code (nib lines, filigree cross, jewels, sigils, unreadable old writing), style 32.
- `scripts/board.py`: the piece in layers and the board with photos, elements, texts and full piece.
- `scripts/stash.py`: keeps, lists and packs the person's material.
- `references/styles.md`: the 32 styles, what the internet calls them, and what to ask for in each. Read before proposing a direction.
- `references/recipes.md`: setup, functions and code for styles 1 to 7. Read before writing the script.
- `references/recipes-swag.md`: extra functions and code for styles 8 to 21. Read when the direction is one of these.
- `references/recipes-dream.md`: the same for styles 22 to 32.
- `references/board.md`: how to build the layers and the board. Read before composing.
- `references/sources.md`: where to look for references and for free material, and how to check a license. Read when searching for either.
- `references/shooting.md`: how to coach better phone photos. Read when good photos are missing.
- `me/`: the person's folder. `profile.md` (taste), `stash/` (photos and index), `ornaments/` (their own linework).

## Process

Talk to the person in their own language, whatever it is.

**One piece at a time.** Recommend it always, and say why: all the attention goes into one image, and they can judge every detail. If they ask for several, offer to finish the first and use it as the base for the next. Several at once only as quick drafts to pick a direction, or if they still want it after hearing this.

The order never changes: **photos, elements, texts, full piece**. Separate each layer before composing, because what is separate can be changed without redoing the rest.

### 1. Open the person's folder
Read `me/profile.md` (if missing, copy `assets/profile-template.md`) and run `stash.py list`. If there is material and taste on file, use it without asking again. If it is empty, fine: it grows with every collage.

### 2. Find the idea together
If they already said what they want, do not make them repeat it. If not, ask at most three short questions at once, such as:
- What should it feel like? (offer 3 or 4 concrete options)
- Do you have a reference you like, or should I build a base from your photos?
- Where are you posting it?

If you do not know the style they named, look it up first (`references/sources.md`): search, see 5 to 10 images, write down what repeats.

With a reference: say in one line what is essential about it (color, density, kind of edge, amount of text). A reference is a language: never copy anyone's composition, photo, logo, character or song lyrics.

**If they are undecided or out of ideas, never make them think from zero.** Reacting is easier than inventing, so stop asking open questions and do one of these:
- **Make 3 versions with what they already have**, on a single sheet (`compare_sheet`), and let them pick or mix. This is the default whenever there is at least one usable photo. Each version is a different idea with a name and one sentence of reason, not the same idea in another color. Spend no time on finish.
- **Point to references to look for**, when there is no usable photo or none of the 3 landed: 3 to 5 exact search terms and where to use them (`references/sources.md`), and what to notice in each. Ask for 2 or 3 images they like and one they hate.

This holds at every step, not only at the start: undecided about the photo, the line, the song or the logo, they get 3 options side by side. Say which one you would pick and why. After the choice, go back to one piece and finish it.

### 3. Photos
Make a `contact_sheet()` of the photos and `frames()` of every video, and really look. Video often has the best light and the loosest expression.

Choose one main photo, 1 to 4 supporting ones and a reserve for the main. For the main, prefer an intentional look, side light or backlight, and a sharp face. Avoid accidental grimaces, closed eyes, blurred faces. Personal taste (hair, angle, skin on show) is theirs: note the answer in the profile.

Run `assess()` on candidates and `develop()` on the chosen ones: it fixes exposure, color and sharpness without touching the face. Keep the untreated version to show before and after.

`cutout()` works for people, pets and objects. Check hair and edges with `zoom()`. It tends to take along whatever touches the subject (hammock, antenna, chair): erase it with `fix_mask(remove=...)`. Dark hair on a light background: `hair()`. If it is still rough, **own the edge** with `sticker()` or use a frame.

### 4. Elements
Make a short list for this piece (5 to 10 items) and get each one in this order:
1. **Draw it in code**, everything the library covers: sigils, stars, windows, smileys, textures. Best of all is the person's own linework (`trace()` of a tattoo, drawing or lace).
2. **Download it**, when a real thing looks better than a drawn one and it is free to use: public-domain engravings, old scientific plates, CC0 photos and textures (places in `references/sources.md`). Open the source page, confirm the license there and note it in the element's `origin`. A free look on a search result is not a license.
3. **Ask the person for it**: what makes a piece feel like the real internet is usually something only they can bring. Ask for 1 to 3 things, each with a concrete example and what it will become in the piece:
   - a **screenshot of the song** on Spotify, a chat line, a funny error, a meme from their current phase
   - a **frame of the anime, manga, film or game** they love
   - the **logo** of a band, brand or team
   - an **object** with a story, a pet, a landscape, a drawing, a ticket

If they do not know what to bring, suggest it: use the taste they stated (music, anime, films, tattoos, hobbies) and connect each suggestion to something already in the piece. Group the suggestions in 3 sets, each tied by one idea, and show them in place with stand-ins made from their own photos: `player()` for the song, `manga()` for the frame, their own linework as a patch for the logo. Say clearly that they are stand-ins, and give the exact thing to search and screenshot.

Third-party things (logos, frames, covers) come as a file from the person, for their own piece. Do not redraw them, do not go and take them from the web, and mention it once if the piece is going to sell something. Never stall waiting: leave the slot open on the board and go on without it.

### 5. Texts
Write the main line and 3 or 4 options, in different fonts, before composing.
- text inside the piece is in **English by default**, because it suits the aesthetic; use another language only if the person asks, or if the line, screenshot or meme is theirs
- short, original text, written in English rather than translated; no generic motivational quotes; a line the way they talk beats all of it

### 6. Full piece, in layers
Compose with `Piece` from `scripts/board.py` (how to in `references/board.md`): every photo, element and text is its own layer with a code (F1, E1, T1). Look at the flat image as often as you need.

Canvas 1440x1800 (4:5 feed) or 1440x2560 (story, keep 250 px free on top and 340 at the bottom). Order: background, ornament behind, main photo, supporting photos, text, small bits, texture.

- three clear sizes: main 40 to 60% of the height, support 15 to 30%, small bits under 8%
- one dominant color, one accent, and neutrals
- at least one area to breathe; if everything shouts, cut 20% of the elements
- overlap on purpose (15 to 30%) or separate for real; touching by 5 px looks like a mistake
- repeat a color or shape in three places to tie it together

Then look at it small, the way a feed shows it, and zoom into face, edges and text:
- text fits, reads well, has no typos, all in the same language
- nothing covers an eye or mouth by accident
- no leftover background in the hair
- no title or ornament hidden behind a photo

### 7. The board
Deliver a board with four sections side by side: **1 Photos, 2 Elements, 3 Texts, 4 Full piece**. Elements includes the open slots for what only the person can bring. In the full piece every layer moves, resizes and deletes on its own, and the text is retyped in place.

Send the board and the flat PNG. In a few lines: the idea, what would improve with something of theirs, and **one** question. Say how to change things: directly on the board, or by code ("E3 smaller", "swap F2", "use T1c").

### 8. Adjust by code
Change only the layer they named and leave the rest untouched. If they edited the board, read it again first: their version is the base. When it is approved, export the final PNG.

For a carousel: finish the cover this way, then make the other slides one by one in the same family.

### 9. Keep
With their OK the first time, keep what they sent (`stash.py add`) and write in `me/profile.md` only the taste they stated ("doesn't like X"), never a guess.

The folder only persists by itself where the skill is writable, as in Claude Code. In the app, the skill copy is not updated: at the end of the session, run `stash.py pack` and hand over the file for them to save over the current skill.

## Limits

- Never retouch face or body. Light, color, texture and cutouts, yes. Never place the person in a real place they were not in (invented rooms drawn in code are fine), or with someone who was not there.
- Warn when a piece exposes an address, license plate, document, chat, personal data or a child. Crop it by default and say you did.
- Someone else in the photo: confirm they are fine with it before using it.
- Never use a photo of a minor undressed or in a sensual context, in any style.
- Characters, logos, real age-rating marks and album covers are not redrawn or taken from the web: the kit has invented ones, and a file the person brings goes in as it came. No song lyrics.
- Crosshairs go on objects and corners, never on a face or chest. Splatter is paint, away from the body.
- `me/` is private. Before publishing or sharing the skill, build the package with `stash.py pack --public`, which ships that folder empty.
