# Swag

*[Read in English](README.md)*

A sua galeria é uma bagunça. Ótimo. Esta é uma skill para o Claude que transforma tudo em edições e colagens **com você**: suas fotos, vídeos, prints e memes, em 32 estilos de subcultura da internet.

| ![Um cara saindo de um rastro de janelas de computador antigo, com o título LOG OFF?](docs/log-off.jpg) | ![Quatro fotos com o rosto sempre escondido, com o título #FACEREVEAL](docs/facereveal.jpg) | ![Mão tatuada vindo para a câmera entre cruzes a nanquim, sigilos vermelhos e uma aranha](docs/mimi-numinum.jpg) |
|:---:|:---:|:---:|
| **Log off?**<br>webcore, janelas antigas | **#FACEREVEAL**<br>#swag, internetcore | **mimi numinum**<br>cybersigilism a nanquim |

Entra foto de celular, sai isso. As janelas, cruzes, sigilos, smileys, rendas e letras são desenhados em código. A aranha foi traçada de uma tatuagem de verdade.

## Como uma peça é feita

Você traz o gosto, a história e a piada. O Claude traz direção de arte, técnica e acabamento. A ordem nunca muda: **fotos, elementos, textos, peça completa**.

![Board de Log off?: fotos, elementos, textos e a peça completa](docs/board-log-off.png)

1. **Fotos.** Escolhe as melhores com você e melhora luz, cor e nitidez. Nunca retoca rosto nem corpo.
2. **Elementos.** Desenha em código o que dá, baixa o que é de domínio público e pede o que só você tem: print da música, quadro de anime, logo, objeto com história.
3. **Textos.** Escreve a frase e algumas opções, em fontes diferentes.
4. **Peça completa.** Empilha tudo em camadas, para qualquer coisa ainda poder mudar de lugar.

![Board de #FACEREVEAL: fotos, elementos, textos e a peça completa](docs/board-facereveal.png)

Cada item ganha um código. Arraste você mesmo ou só fale: "E3 menor", "troca a F2", "usa a T1c". Só aquela camada muda.

![Board de mimi numinum: fotos, elementos, textos e a peça completa](docs/board-mimi-numinum.png)

No app do Claude, o board é um canvas editável. Fora dele, é uma página HTML para olhar, e as mudanças saem por pedido.

**Sem ideia?** Fale isso. Você recebe 3 versões feitas com as suas próprias fotos, ou uma lista curta do que procurar e onde.

## Instalar

**Claude Code**

```bash
git clone https://github.com/CafeSemCafeina/swag-skill ~/.claude/skills/swag-skill
pip install numpy opencv-python-headless pillow onnxruntime
```

**App do Claude:** baixe o [`swag-skill.zip`](dist/swag-skill.zip) e envie nas configurações de skills, sem descompactar.

O recorte baixa um modelo de cerca de 170 MB na primeira vez.

## Usar

Mande as fotos e fale normalmente:

- "faz uma edição com essas, clima de capa falsa de jogo"
- "quero algo cybersigilism com a minha tattoo aparecendo"
- "sem ideia, me surpreende com 3 versões"

Funciona melhor uma peça por vez: toda a atenção vai para uma imagem só.

O texto dentro das peças sai em inglês por padrão. Se quiser em português, é só pedir. A conversa acontece no seu idioma.

## Estilos

- **Edit:** green diary, concrete flash, mall goth selfie, blur swag, crunch triptych, cyan cartridge, buffering eyes, vaporwave, liminal pool, breakcore, thorn garden
- **Colagem:** windows, photocopy zine, scribbled diary, mosaic cut, tribal desktop, blue night stack, CRT wall, dreamcore, kidcore, coquette
- **Swag:** HUD, digital gothic, chrome editorial, acid rot, bootleg cover, twin stare, webcam scene, seapunk, McBling, acid graphics, ink relic

São linguagens visuais, não modelos prontos. Misture dois, com um mandando. [`references/styles.md`](references/styles.md) diz o que cada um pede.

<details>
<summary><b>Ver os elementos que ela desenha</b></summary>

![Kit de subcultura: janelas, TVs, sigilos, smileys, tribal](examples/swag-elements.png)

![Kit de sonho, brilho e ácido](examples/swag-elements-2.png)

![Elementos de base](examples/elements.png)

![Kit de nanquim: cruz de filigrana, joias, sigilo, ramos, escrita ilegível](examples/ink-elements.png)

</details>

Ela não desenha logo, mascote nem personagem real. Quer um logo ou um quadro de anime na sua? Traga o arquivo.

[`references/sources.md`](references/sources.md) lista onde estudar cada estilo e onde pegar gravuras, texturas e fotos de uso livre, e como conferir a licença.

## Ela aprende o seu gosto

Com o seu ok, as suas melhores fotos e o que você gosta ou odeia vão para `me/`, e a próxima peça já parte dali. No Claude Code a pasta fica no seu computador. No app, peça para o Claude empacotar a skill no final e salve o arquivo novo por cima do antigo.

`me/` está no `.gitignore`, e as fotos são gravadas sem local, data nem aparelho. Para compartilhar a sua cópia, use `python3 scripts/stash.py pack swag-skill.zip --public`: a pasta vai vazia.

## O que tem dentro

| Caminho | O que é |
|---|---|
| `SKILL.md` | o processo que o Claude segue |
| `scripts/collage.py`, `swag.py`, `ink.py` | tratamento de foto, recorte e todos os elementos desenhados |
| `scripts/board.py` | camadas e board |
| `scripts/stash.py` | as suas fotos e o empacotamento da skill |
| `references/` | estilos, receitas em código, fontes, como fotografar melhor |
| `me/` | sua. Aqui está vazia |

## Contribuir

A contribuição mais útil é gosto, e não precisa de código: conte [o que saiu errado](../../issues/new?template=not-it.yml) ou [qual estilo falta](../../issues/new?template=style.yml). Detalhes no [CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md).

## Licenças

Código e textos: [MIT](LICENSE). Fontes: cada uma mantém a própria licença livre, em [`assets/fonts/LICENSES.txt`](assets/fonts/LICENSES.txt). O modelo de recorte é baixado do projeto [rembg](https://github.com/danielgatis/rembg).

As imagens em `docs/` não estão sob a MIT: é a minha cara e são as minhas tatuagens. Faça a sua, essa é a graça.
