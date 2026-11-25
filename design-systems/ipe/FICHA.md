# Ipê (`ipe`)

> Cerrado na seca e ipê em flor. Calor de terra para marcas que vendem pela origem.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Brasil |
| Tags | serifa, terroso, cerrado, quente, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Marca-texto |
| Fontes | Hedvig Letters Serif (display; pesos 400); Rethink Sans (body; pesos 400, 600) |

## Caráter

Ipê. Cerrado na seca, ipê-amarelo em flor sobre terra vermelha. Calor de chão batido para marcas de origem, café, turismo, alimentos e negócios do interior que vendem pela raiz.

- **Palavras-chave:** terroso, luminoso, de origem
- **Parece com:** rótulo de café especial com nome da fazenda, guia de ecoturismo de chapada, catálogo de cerâmica do interior, cardápio de restaurante de ingrediente brasileiro
- **Nunca parece com:** cartão-postal verde e amarelo, souvenir de folclore, rústico de madeira envernizada, papagaio, tucano ou onça de banco de imagem

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F6ECD8` | areia de chapada. Um creme mais quente e mais amarelado que papel; nunca branco. |
| surface | `--ds-surface` | `#EEE0C4` | palha clara e palha seca. Cartões, tabelas e citações; sempre com fio de 1 px em `line` (`#DCC8A4`), sem sombra. |
| surface-2 | `--ds-surface-2` | `#E4D2B0` | palha clara e palha seca. Cartões, tabelas e citações; sempre com fio de 1 px em `line` (`#DCC8A4`), sem sombra. |
| text | `--ds-text` | `#2B1A10` | terra queimada. 14,2:1 na areia. Todo texto corrido usa essa cor, nunca preto. |
| text-muted | `--ds-text-muted` | `#66503D` | barro. Legendas, metadados, notas; 6,4:1 na areia e 5,8:1 na palha. |
| accent | `--ds-accent` | `#E6A50F` | amarelo-ipê. Preenchimento de botão, a faixa do marca-texto, o pino do mapa, o realce do gráfico. O rótulo sobre ele é `#2B1A10` (7,8:1). **O amarelo nunca vira texto**: na areia mede 1,8:1. |
| on-accent | `--ds-on-accent` | `#2B1A10` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#7F5100` | o mesmo amarelo escurecido até virar ocre, para links e palavras em destaque (5,8:1 na areia). |
| focus | `--ds-focus` | `#2D6788` | céu seco de agosto. Anel de foco, porque o amarelo não marca foco na areia. |
| line | `--ds-line` | `#DCC8A4` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8C7253` | Bordas de campos e controles. |
| success | `--ds-success` | `#4F7A22` | Sucesso. |
| danger | `--ds-danger` | `#B0361F` | Erro. |
| warning | `--ds-warning` | `#b07207` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#9E6400` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B0472A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#56702A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#2F6A8C` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8A3F7A` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#1D140D` | Fundo da página. |
| surface | `--ds-surface` | `#281C13` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#34261A` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F3E7CF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#C2AC8C` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#F0B020` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#1D140D` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#F0B020` | Links e destaque em texto. |
| focus | `--ds-focus` | `#7FB8D8` | Anel de foco do teclado. |
| line | `--ds-line` | `#3E2F21` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8A7257` | Bordas de campos e controles. |
| success | `--ds-success` | `#A3BF5A` | Sucesso. |
| danger | `--ds-danger` | `#E8775A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#F0B020` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E07A55` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#A3BF5A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#6FB0D6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#D08AC4` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Hedvig Letters Serif | `clamp(2.75rem, 1.45rem + 5.4vw, 6rem)` | 400 | 1 | -0.03em | none |
| Título de seção (`headline`) | Hedvig Letters Serif | `clamp(2rem, 1.35rem + 2.6vw, 3.5rem)` | 400 | 1.06 | -0.02em | none |
| Título (`title`) | Hedvig Letters Serif | `clamp(1.3rem, 1.12rem + 0.7vw, 1.75rem)` | 400 | 1.2 | -0.01em | none |
| Corpo (`body`) | Rethink Sans | `clamp(1rem, 0.96rem + 0.22vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Rethink Sans | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Rethink Sans | `0.75rem` | 600 | 1.3 | 0.14em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `10px`, lg `18px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 0 var(--ds-line), 0 20px 44px -20px rgb(74 42 18 / .28)`; sobreposição `0 32px 80px -24px rgb(46 26 10 / .36)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `28px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `240ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 26px` | `1.5px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- use o amarelo uma vez por seção, como uma árvore florida no meio do campo seco.
- fotografe produto e lugar com luz rasante de fim de tarde; mostre gente real e mãos que trabalham.
- escreva nomes de lugar e de produtor; o sistema vende origem.

## Não faça

- amarelo como texto ou como fundo de seção inteira; dois botões amarelos lado a lado.
- verde e amarelo de bandeira, bichos de cartão-postal, madeira falsa, letra manuscrita "rústica".
- preto puro, cinza frio, gradiente de pôr do sol saturado.

## Tom de voz

Calorosa e concreta, com nome e sobrenome das coisas: a fazenda, a safra, a cidade. Frases curtas, sem exclamação, sem regionalismo encenado. Exemplos de CTA: "Quero provar a safra", "Conhecer a origem", "Reservar minha visita".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="ipe" data-mw-mode="light" data-mw-material="paper" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Hedvig+Letters+Serif:wght@400&family=Rethink+Sans:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=ipe&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=ipe&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
