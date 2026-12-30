# Swag

*[Read in English](README.md)*

A sua galeria é uma bagunça. Ótimo. Esta é uma skill para o Claude que transforma tudo em edições e colagens **com você**: suas fotos, vídeos, prints e memes, em 31 estilos de subcultura da internet.

![Elementos da biblioteca](examples/swag-elements.png)

## O que ela faz

1. Acha a ideia com você, a partir de uma referência ou de 3 versões feitas com as suas fotos. Sem ideia? Ela diz o que procurar e onde.
2. Separa as suas **fotos** e melhora luz, cor e nitidez, sem retocar rosto nem corpo.
3. Reúne os **elementos**: desenha em código o que dá, baixa o que é de domínio público e pede o que só você tem (print da música, quadro de anime, logo, objeto).
4. Escreve os **textos**, com opções.
5. Monta a **peça completa em camadas**, em um dos 31 estilos, e mostra tudo em um board onde cada item tem um código. Mexa direto ou diga "E3 menor".
6. Guarda o seu material e os seus gostos em `me/`, para a próxima ficar melhor.

O texto dentro das peças sai em inglês por padrão. Se quiser em português, é só pedir. A conversa acontece no seu idioma.

## Instalar

- **Claude Code:** copie esta pasta para `~/.claude/skills/swag-skill`.
- **App do Claude:** baixe o [`swag-skill.zip`](dist/swag-skill.zip) e envie nas configurações de skills, sem descompactar.

Dependências: `pip install numpy opencv-python-headless pillow onnxruntime`. O recorte baixa um modelo de cerca de 170 MB na primeira vez.

Funciona melhor uma peça por vez. Mande as fotos e diga algo como: "faz uma edição com essas, clima de capa falsa de jogo".

## Referências e material livre

[`references/sources.md`](references/sources.md) lista onde estudar cada estilo e onde pegar gravuras, texturas e fotos de uso livre, e como conferir a licença.

## Privacidade

As suas fotos ficam em `me/`, que está no `.gitignore`, e são gravadas sem local, data nem aparelho. Para compartilhar a skill, use sempre `pack --public`: a pasta vai vazia.

## Licenças

Código e textos: MIT. Fontes: cada uma mantém a própria licença livre, em `assets/fonts/LICENSES.txt`. O modelo de recorte é baixado do projeto [rembg](https://github.com/danielgatis/rembg).
