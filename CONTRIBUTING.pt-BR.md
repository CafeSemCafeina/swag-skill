# Quer ajudar?

*[Read in English](CONTRIBUTING.md)*

Essa skill só é boa se o gosto que tem dentro dela for bom, e sozinho eu não dou conta. Se você viveu alguma dessas cenas, você sabe coisa que não aparece em busca nenhuma. É isso que eu mais quero aqui, e **não precisa saber programar**.

Pode escrever em português ou em inglês.

## Sem código

**"Não é isso."** Pediu um estilo e saiu estranho? [Conta pra gente](../../issues/new?template=not-it.yml) o que entregou. Tipo "ninguém usava essa fonte", "tá limpo demais", "isso aí é McBling, não Y2K". Uma frase certeira já ajuda muito.

**Faltou um estilo.** [Manda aqui](../../issues/new?template=style.yml). Ainda não tem weirdcore, goblincore, angelcore, solarpunk, dark academia nem analog horror. E se o seu grupo inventou um semana passada, melhor ainda. Ajuda bastante se você contar:

- como chama, e com o que o pessoal de fora confunde
- 5 coisas que sempre aparecem (cor, textura, fonte, objeto, jeito de tratar a foto)
- o erro que estraga tudo
- o que a pessoa precisa trazer
- uns links pra ver

**Mostra o que você fez.** Saiu uma peça boa? Posta numa issue e conta o que você pediu e o que teve que consertar. O conserto é a parte que mais ensina.

## Com código

### Estilo novo

1. No `references/styles.md`, põe uma linha na tabela "Find it by name" e outra na "what to ask for". Capricha na última coluna, porque é ela que explica o que faz o estilo funcionar.
2. Escreve a receita em um dos `references/recipes-*.md`. Curta, usando os mesmos nomes de foto das outras (`SELFIE`, `HAND`, `PET`...) e rodando sozinha.
3. Atualiza o nome e a contagem de estilos no `README.md`, no `README.pt-BR.md` e, se for um nome que o pessoal pediria, na descrição do `SKILL.md`.

Por dentro a skill é toda em inglês. Se isso te trava, manda em português mesmo que a gente traduz no PR.

### Elemento novo

É uma função no `scripts/swag.py` (ou no `scripts/ink.py`, se for nanquim) que devolve uma máscara ou um par `(imagem, máscara)`, com uma linha explicando o que faz. Põe ela na tabela de funções das receitas e na folha de teste. Depois roda e olha se ficou bom:

```bash
python3 scripts/collage.py --test base.png
python3 scripts/swag.py --test swag.png
python3 scripts/swag.py --test2 dream.png
python3 scripts/ink.py ink.png
```

### Na hora do PR

Bota a imagem que saiu na descrição, feita com uma foto sua, e diz em uma linha onde você queria chegar. Manda um estilo ou um elemento por vez, que aí a revisão anda rápido.

## Antes de mandar

- Dá pra entender no tamanho que aparece no feed?
- Tem uma ideia só, ou tem cinco brigando?
- Alguma coisa tampou um olho ou uma boca sem querer?
- Quem é da cena ia achar cringe?

Ficou na dúvida na última? Fala no PR. Alguém vai saber.

## O que não rola

- **Copiar o trabalho dos outros.** Referência é pra aprender com ela. Manda o link, mas não decalca, não recorta e não copia. Também não entra logo, personagem, capa de disco, selo de classificação nem letra de música que já existe.
- **Usar a cara dos outros.** Só foto sua ou de quem deixou. De menor de idade, nunca.
- **Arquivo sem licença.** Fonte, textura e gravura só entram com o link da licença que deixa compartilhar.
- **Mexer em rosto ou corpo.** Nada disso, e nada sexual, de ódio ou que incentive automutilação ou transtorno alimentar. Algumas dessas cenas têm um lado bem pesado. A gente pega o visual e deixa isso pra lá.
- **Mandar a sua pasta `me/`.** O git já ignora, então não força.

## Licença

O código e o texto que você mandar entram na [licença MIT](LICENSE) do projeto. As suas peças e fotos continuam suas, e só entram no repositório se você deixar.
