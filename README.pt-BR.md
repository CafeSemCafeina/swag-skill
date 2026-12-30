# Swag

*[Read in English](README.md)*

Você sempre quis ser uma daquelas pessoas estilosas e bonitas do Pinterest. Tem até a pasta com todas aquelas refs de subcultura estranha que você salvou às 3 da manhã e nunca usou.

O estilo e o gosto você já tem. **Agora o Claude resolve a parte chata.**

Sabe aquelas 4 mil fotos paradas no seu celular? Dá pra fazer umas coisas bem legais com elas.

Essa é uma skill pro Claude que monta edits e colagens **junto com você**, usando as suas fotos, vídeos, prints e memes. São 32 estilos tirados das subculturas da internet, de webcore a cybersigilism.

| ![Um cara saindo de um rastro de janelas de computador antigo, com o título LOG OFF?](docs/log-off.jpg) | ![Quatro fotos com o rosto sempre escondido, com o título #FACEREVEAL](docs/facereveal.jpg) | ![Mão tatuada vindo na direção da câmera, com cruzes a nanquim, sigilos vermelhos e uma aranha](docs/mimi-numinum.jpg) |
|:---:|:---:|:---:|
| **Log off?**<br>webcore, janela de PC velho | **#FACEREVEAL**<br>#swag, internetcore | **mimi numinum**<br>cybersigilism no nanquim |

Essas três saíram de foto comum de celular. Janela, cruz, sigilo, smiley, renda, letra: tudo isso o Claude desenha com código. A aranha eu tenho tatuada, ele só passou o traço pra peça.

## Como funciona

Você manda as fotos, conta a ideia e diz o que tá bom e o que tá feio. O Claude cuida da direção de arte e da parte chata. Vai sempre nessa ordem: **fotos, elementos, textos e só então a peça**.

![Board de Log off?: fotos, elementos, textos e a peça completa](docs/board-log-off.png)

1. **Fotos.** Vocês escolhem as melhores e ele acerta luz, cor e nitidez. No seu rosto e no seu corpo ele não mexe.
2. **Elementos.** O que dá pra desenhar, ele desenha. O que é de domínio público, ele baixa. E o que só você tem, ele pede: o print da música que tá tocando, aquele frame de anime, um logo, um objeto com história.
3. **Textos.** Ele escreve a frase e te dá outras opções, com fontes diferentes.
4. **Peça completa.** Fica tudo em camadas, então dá pra mudar qualquer coisa depois sem refazer o resto.

![Board de #FACEREVEAL: fotos, elementos, textos e a peça completa](docs/board-facereveal.png)

Tudo no board tem um código. Você arrasta com o mouse ou só pede: "diminui a E3", "troca a F2", "bota a T1c". Ele muda aquilo e deixa o resto quieto.

![Board de mimi numinum: fotos, elementos, textos e a peça completa](docs/board-mimi-numinum.png)

No app do Claude você edita direto no board. Fora do app ele vira uma página só pra ver, e as mudanças você pede na conversa.

**Tá sem ideia?** Fala isso mesmo. Ele faz 3 versões com as suas fotos pra você escolher, ou te diz o que pesquisar e onde.

## Instalar

**No Claude Code**

```bash
git clone https://github.com/CafeSemCafeina/swag-skill ~/.claude/skills/swag-skill
pip install numpy opencv-python-headless pillow onnxruntime
```

**No app do Claude:** baixa o [`swag-skill.zip`](dist/swag-skill.zip) e sobe nas configurações de skills. Nem precisa descompactar.

Na primeira vez que for recortar uma foto, ele baixa um modelo de uns 170 MB. Depois não baixa mais.

## Como pedir

Manda as fotos e fala do seu jeito:

- "faz um edit com essas, vibe capa de jogo pirata"
- "quero um cybersigilism que apareça a minha tattoo"
- "não sei o que fazer, me dá 3 opções"

Vai uma peça de cada vez. Fica bem melhor do que pedir cinco de uma vez.

As frases dentro da arte saem em inglês, porque combina mais com a estética. Se quiser em português, é só falar.

## Estilos

- **Edit:** green diary, concrete flash, mall goth selfie, blur swag, crunch triptych, cyan cartridge, buffering eyes, vaporwave, liminal pool, breakcore, thorn garden
- **Colagem:** windows, photocopy zine, scribbled diary, mosaic cut, tribal desktop, blue night stack, CRT wall, dreamcore, kidcore, coquette
- **Swag:** HUD, digital gothic, chrome editorial, acid rot, bootleg cover, twin stare, webcam scene, seapunk, McBling, acid graphics, ink relic

Não é template de encaixar foto. Dá pra misturar dois, só deixa um deles mandar. No [`references/styles.md`](references/styles.md) tem o que cada um precisa pra funcionar (em inglês).

<details>
<summary><b>Ver tudo que ele sabe desenhar</b></summary>

![Janelas, TVs, sigilos, smileys e tribal](examples/swag-elements.png)

![Dreamcore, McBling e acid](examples/swag-elements-2.png)

![O básico](examples/elements.png)

![Nanquim: cruz de filigrana, joias, sigilo, ramos e letra ilegível](examples/ink-elements.png)

</details>

Logo, mascote e personagem que já existem, ele não desenha. Quer um na sua peça? Manda o arquivo que ele usa.

Se quiser garimpar referência, textura ou gravura que pode usar de graça, tem uma lista em [`references/sources.md`](references/sources.md), com o jeito de conferir a licença.

## Ele vai pegando o seu gosto

Se você deixar, ele guarda as suas melhores fotos e anota o que você curte e o que você odeia. Fica tudo na pasta `me/`, e a próxima peça já começa sabendo disso.

No Claude Code, a pasta fica no seu computador. No app, pede pra ele empacotar a skill no fim da conversa e salva por cima da antiga.

A pasta `me/` não vai pro GitHub, e as fotos são salvas sem local, data nem modelo do celular. Quer passar a sua versão pra alguém? Gera uma limpa, sem nada seu:

```bash
python3 scripts/stash.py pack swag-skill.zip --public
```

## O que tem em cada pasta

| Onde | O que é |
|---|---|
| `SKILL.md` | o passo a passo que o Claude segue |
| `scripts/collage.py`, `swag.py`, `ink.py` | tratamento de foto, recorte e tudo que é desenhado |
| `scripts/board.py` | as camadas e o board |
| `scripts/stash.py` | guarda as suas fotos e empacota a skill |
| `references/` | estilos, receitas, onde achar material, como tirar foto melhor |
| `me/` | a sua pasta, aqui vem vazia |

## Quer ajudar?

O que mais falta aqui é gosto, e pra isso você não precisa programar. Pediu um estilo e saiu errado? [Conta o que ficou estranho](../../issues/new?template=not-it.yml). Sentiu falta de algum? [Manda pra gente](../../issues/new?template=style.yml). O resto tá no [CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md).

## Licenças

Código e textos são [MIT](LICENSE), pode usar à vontade. Cada fonte tem a própria licença livre, listada em [`assets/fonts/LICENSES.txt`](assets/fonts/LICENSES.txt). O modelo de recorte vem do projeto [rembg](https://github.com/danielgatis/rembg).

Só as imagens da pasta `docs/` ficam de fora: ali é a minha cara e as minhas tattoos. Faz a sua, a graça é essa.
