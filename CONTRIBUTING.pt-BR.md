# Como contribuir

*[Read in English](CONTRIBUTING.md)*

Esta skill é tão boa quanto o gosto que tem dentro dela, e o gosto de uma pessoa só é pequeno. Se você viveu um canto da internet, sabe coisas sobre ele que nenhuma busca conta. Essa é a contribuição que mais importa aqui, e **não precisa programar**.

Português ou inglês, tanto faz.

## Sem código

**"Não é isso."** Você pediu um estilo e saiu errado. [Abra uma issue](../../issues/new?template=not-it.yml) dizendo o que entregou: "ninguém da cena usava essa fonte", "limpo demais", "isso é McBling, não Y2K". Uma frase específica vale mais que um parágrafo.

**Um estilo que falta.** [Sugira](../../issues/new?template=style.yml). Weirdcore, goblincore, angelcore, solarpunk, dark academia e analog horror ainda estão em aberto. O que o seu grupo inventou semana passada também. O que ajuda:

- como se chama, e como quem é de fora chama errado
- 5 coisas que sempre se repetem: cor, textura, letra, objetos, tratamento da foto
- o erro que mata o estilo
- o que pedir para a pessoa trazer
- links para olhar

**Um exemplo de verdade.** Fez algo bom com ela? Poste a peça numa issue e conte o que pediu e o que precisou corrigir. O que precisou corrigir é a parte interessante.

## Com código

### Um estilo novo

1. `references/styles.md`: uma linha em "Find it by name" e outra na tabela "what to ask for". A última coluna tem que ser concreta: é ela que faz o estilo funcionar.
2. Uma receita em um dos arquivos `references/recipes-*.md`, curta, com as mesmas constantes de foto das outras (`SELFIE`, `HAND`, `PET`...). Tem que rodar sozinha.
3. O nome do estilo no `README.md`, no `README.pt-BR.md` e na descrição do `SKILL.md`, se for algo que as pessoas pediriam pelo nome. Atualize a contagem.

A skill é escrita em inglês por dentro, porque funciona para todo mundo. Se o seu inglês trava, mande em português no PR que a gente traduz.

### Um elemento novo

Uma função em `scripts/swag.py` (ou `scripts/ink.py`, para nanquim) que devolve uma máscara ou um card `(imagem, máscara)`, com uma linha de docstring. Coloque na tabela de funções das receitas e na folha de teste, e olhe a folha:

```bash
python3 scripts/collage.py --test base.png
python3 scripts/swag.py --test swag.png
python3 scripts/swag.py --test2 dream.png
python3 scripts/ink.py ink.png
```

### O pull request

Coloque a imagem resultante na descrição, feita com uma foto sua. Diga em uma linha o que você queria. Os pequenos são revisados mais rápido: um estilo ou um elemento por vez.

## Antes de dar por pronto

- Ainda se lê no tamanho de um feed no celular?
- Tem uma ideia, ou cinco brigando?
- Alguma coisa cobre olho ou boca sem querer?
- Alguém daquela cena sentiria vergonha alheia?

Se não tem certeza da última, diga no PR. Alguém vai saber.

## O que não entra

- **Trabalho dos outros.** Referência é linguagem: mande o link, aprenda com ela, nunca decalque, recorte ou copie. Nada de logo, personagem, capa de disco, selo de classificação ou letra de música reais.
- **Cara dos outros.** Só poste foto sua ou de quem topou. Nada de menores de idade.
- **Arquivo sem licença clara.** Fonte, textura e gravura precisam de link para uma licença que permita compartilhar.
- **Retoque de corpo ou rosto**, e nada sexual, de ódio, ou que incentive automutilação ou transtorno alimentar. Algumas dessas cenas têm um lado pesado. A gente fica com o visual, não com isso.
- **A sua pasta `me/`.** O git ignora. Não force.

## Licença

Código e texto que você mandar entram sob a [licença MIT](LICENSE) do projeto. Peças e fotos que você postar continuam suas, e só entram no repositório se você disser que sim.
