# Café (`cafe`)

> Crema, caramelo e papel kraft com etiqueta de saca. O aconchego de uma torrefação de bairro.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Orgânico |
| Tags | café, quente, kraft, aconchego, artesanal |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Elástico |
| Destaque nos títulos | Itálico |
| Fontes | DM Serif Display (display; pesos 400; itálico); DM Sans (body; pesos 400, 600); DM Mono (mono; pesos 400) |

## Caráter

Café. Torrefação de bairro, crema e papel kraft. Aconchego com ofício para cafeterias, padarias, chocolates, cervejarias artesanais e produtos de origem.

- **Palavras-chave:** aconchegante, artesanal, rastreável
- **Parece com:** rótulo de café especial, cardápio de padaria de fermentação natural, caderno de degustação
- **Nunca parece com:** rede de cafeteria em série, embalagem de supermercado, marca de energético

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F4EADD` | leite vaporizado, um creme com fundo marrom. |
| surface | `--ds-surface` | `#FBF5EC` | guardanapo de papel, para cartões. **surface-2 `#EBDDCB`**: kraft claro, para faixas, tabelas e badges cheios. |
| surface-2 | `--ds-surface-2` | `#EBDDCB` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#2B1B12` | espresso, 13,9:1. |
| text-muted | `--ds-text-muted` | `#6A5446` | 6,0:1 no fundo. |
| accent | `--ds-accent` | `#C6824A` | caramelo de crema. O botão é caramelo com rótulo espresso (5,3:1), como a espuma sobre o café. Como texto, o caramelo escurece para `accent-text #8A4C1E` (5,6:1). |
| on-accent | `--ds-on-accent` | `#2B1B12` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#8A4C1E` | Links e destaque em texto. |
| focus | `--ds-focus` | `#4F6D85` | azul de esmalte de xícara, 4,6:1. |
| line | `--ds-line` | `#E2D3C0` | fios suaves. **line-strong `#8A7262`**: borda de campos, 3,8:1. |
| line-strong | `--ds-line-strong` | `#8A7262` | Bordas de campos e controles. |
| success | `--ds-success` | `#4F7A45` | Sucesso. |
| danger | `--ds-danger` | `#A8323A` | Erro. |
| warning | `--ds-warning` | `#ba7908` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#4A2C1C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#A8682E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#A33A4A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#5E7A4E` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#4F6D85` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#1A120D` | Fundo da página. |
| surface | `--ds-surface` | `#241912` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#2F2219` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F1E4D2` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B9A38E` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#D9A066` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#1A120D` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#E0AE78` | Links e destaque em texto. |
| focus | `--ds-focus` | `#F0C890` | Anel de foco do teclado. |
| line | `--ds-line` | `#3A2B20` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#86705E` | Bordas de campos e controles. |
| success | `--ds-success` | `#9DB884` | Sucesso. |
| danger | `--ds-danger` | `#E07A7A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#E8C58F` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D08A4E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#D8707B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#9DB884` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8FB0CC` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | DM Serif Display | `clamp(2.8rem, 1.4rem + 5.6vw, 6.5rem)` | 400 | 0.98 | -0.02em | none |
| Título de seção (`headline`) | DM Serif Display | `clamp(2rem, 1.35rem + 2.6vw, 3.5rem)` | 400 | 1.05 | -0.01em | none |
| Título (`title`) | DM Serif Display | `clamp(1.3rem, 1.12rem + 0.7vw, 1.7rem)` | 400 | 1.2 | 0em | none |
| Corpo (`body`) | DM Sans | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | DM Sans | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | DM Mono | `0.75rem` | 400 | 1.35 | 0.08em | uppercase |
| Mono (`mono`) | DM Mono | `0.8125rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `14px`, lg `24px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 14px 36px -18px rgb(var(--ds-text-rgb) / .25)`; sobreposição `0 30px 72px -24px rgb(var(--ds-text-rgb) / .32)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1180px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `750ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 27px` | `1.5px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `30px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `4px 10px` | `1px solid var(--ds-text)` |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- mostre origem, processo e torra; o cliente de café especial quer detalhe.
- fotografia de cima (flat lay) e de perto, com vapor e textura.

## Não faça

- marrom chapado em grandes áreas, grão de café como ícone em tudo, fonte manuscrita.
- caramelo como cor de texto (use `accent-text`).
- mais de um selo de anel por seção.

## Tom de voz

Próxima, de balcão, com conhecimento sem pedantismo. CTAs: "Quero meu café da semana", "Assinar e receber em casa", "Ver as origens".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="cafe" data-mw-mode="light" data-mw-material="paper" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital,wght@0,400;1,400&family=DM+Sans:wght@400;600&family=DM+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=cafe&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=cafe&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
