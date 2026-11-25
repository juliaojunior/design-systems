# Jornal (`jornal`)

> Primeira página de jornal, com colunas, fios e tinta preta. Densidade organizada para quem vende com fatos e números.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Editorial |
| Tags | serifa, colunas, denso, papel-jornal, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Libre Caslon Display (display; pesos 400); Libre Caslon Text (body; pesos 400, 700; itálico); Libre Franklin (label; pesos 400, 700) |

## Caráter

Jornal. Primeira página de jornal de formato grande. Colunas separadas por fios, manchete em serifa de alto contraste e tinta preta sobre papel-jornal; densidade organizada para quem vende com fatos, números e notícia.

- **Palavras-chave:** factual, denso, hierárquico
- **Parece com:** primeira página de jornal de referência, caderno de economia, edição especial com infográficos
- **Nunca parece com:** revista de luxo, página de SaaS, cartaz colorido. Também não é o Papel & Tinta: aqui não há creme quente nem vermelho de carimbo, e o corpo do texto é serifado

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#EFEDE6` | papel-jornal, um cinza levemente quente. Nunca branco e nunca creme: é o tom que separa este sistema dos outros editoriais. |
| surface | `--ds-surface` | `#E5E2D8` | as caixas de destaque (box lateral, ficha técnica, tabela), sempre com o fio de 3 px em `text` no topo. |
| surface-2 | `--ds-surface-2` | `#D9D5C9` | as caixas de destaque (box lateral, ficha técnica, tabela), sempre com o fio de 3 px em `text` no topo. |
| text | `--ds-text` | `#131313` | tinta preta, 15,9:1 no papel. |
| text-muted | `--ds-text-muted` | `#4E4A44` | linha fina, crédito de foto, data e legenda. 7,5:1 no papel. |
| accent | `--ds-accent` | `#141414` | a ação é tinta. Botão preto com rótulo cor de papel (15,7:1). O link também é tinta (`accent-text`), diferenciado pelo sublinhado. |
| on-accent | `--ds-on-accent` | `#EFEDE6` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#141414` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1F5FB0` | o azul do lápis de revisão, a única cor da interface; 5,4:1 no papel. |
| line | `--ds-line` | `#C2BCAE` | fio de coluna e separador entre notas. **line-strong `#6C675E`**: borda de campo. |
| line-strong | `--ds-line-strong` | `#6C675E` | Bordas de campos e controles. |
| success | `--ds-success` | `#3F6E2A` | alta e queda no placar de números. |
| danger | `--ds-danger` | `#B3261E` | alta e queda no placar de números. |
| warning | `--ds-warning` | `#b07207` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#1F4E79` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B3402A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8C6A00` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3F6E5A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#6A5A8C` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Libre Caslon Display | `clamp(3rem, 1.1rem + 7.4vw, 7.75rem)` | 400 | 0.94 | -0.02em | none |
| Título de seção (`headline`) | Libre Caslon Text | `clamp(1.875rem, 1.25rem + 2.4vw, 3.25rem)` | 700 | 1.06 | -0.015em | none |
| Título (`title`) | Libre Caslon Text | `clamp(1.1875rem, 1.08rem + 0.45vw, 1.4375rem)` | 700 | 1.22 | -0.005em | none |
| Corpo (`body`) | Libre Caslon Text | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Libre Franklin | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Libre Franklin | `0.75rem` | 700 | 1.3 | 0.12em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 0 var(--ds-line), 0 14px 30px -16px rgb(var(--ds-text-rgb) / .22)`; sobreposição `0 24px 60px -20px rgb(var(--ds-text-rgb) / .32)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 3.5vw, 40px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `14px 24px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 23px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `22px 22px 24px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-sm)` | `3px 8px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .96)` | `var(--ds-text)` | - | `14px 0` | `3px double var(--ds-text)` |

## Faça

- use fios para separar tudo; deixe a página densa, mas alinhada à grade.
- dê legenda e crédito a toda foto; ponha números no título.
- guarde a cor para gráficos, mapas e infográficos.

## Não faça

- cantos arredondados, sombra em caixas, gradientes, fundo colorido em seção.
- Caslon Display abaixo de 40 px, texto justificado na web, duas manchetes na mesma dobra.

## Tom de voz

Jornalística: o fato mais importante primeiro, números no título, verbos no presente. Sem exclamação e sem adjetivo vazio. CTAs: "Assinar agora", "Ler a matéria completa", "Receber a edição de amanhã".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="jornal" data-mw-mode="light" data-mw-material="paper" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Libre+Caslon+Display:wght@400&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&family=Libre+Franklin:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=jornal&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=jornal&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
