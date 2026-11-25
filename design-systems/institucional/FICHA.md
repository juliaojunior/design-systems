# Institucional (`institucional`)

> Relatório anual bem diagramado. Azul-marinho, serifa nos títulos e números com fonte.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Institucional |
| Tags | corporativo, serifa, marinho, relatório, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Itálico |
| Fontes | Source Serif 4 (display; pesos 600; itálico); Source Sans 3 (body; pesos 400, 600) |

## Caráter

Institucional. Relatório anual bem diagramado. Azul-marinho medido, serifa nos títulos, números grandes com nota de fonte, para empresas, indústrias, cooperativas, fundações, órgãos de classe e consultorias que precisam parecer sólidas.

- **Palavras-chave:** sólido, medido, transparente
- **Parece com:** relatório anual, página de relações com investidores, indústria de base, fundação, associação de classe
- **Nunca parece com:** startup com gradiente, banco de investimento ostentoso, órgão público com brasão

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FCFCFA` | papel de relatório, quase branco e neutro. |
| surface | `--ds-surface` | `#F1F4F7` | quadros de destaque, tabelas e o fundo de gráficos, com fio em `line`. |
| surface-2 | `--ds-surface-2` | `#E3E9EF` | quadros de destaque, tabelas e o fundo de gráficos, com fio em `line`. |
| text | `--ds-text` | `#0B2545` | azul-marinho, 15,0:1. Texto em marinho é o que separa este sistema de um documento qualquer. |
| text-muted | `--ds-text-muted` | `#4A5A6E` | notas de fonte, legendas, 6,9:1. |
| accent | `--ds-accent` | `#13315C` | marinho de capa. Botão com rótulo branco (13,0:1); como texto, `accent-text` `#1B4683` (9,1:1), um pouco mais azul para o link se distinguir do corpo. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#1B4683` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1B4683` | Anel de foco do teclado. |
| line | `--ds-line` | `#D9E0E8` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#74859A` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E7D4F` | Sucesso. |
| danger | `--ds-danger` | `#B42A35` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#13315C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#4E79A8` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2E7D6B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#B5652A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7A5BA6` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0B2545` | Fundo da página. |
| surface | `--ds-surface` | `#102E52` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#16385F` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F3F6FA` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B3C2D5` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#A9C8EC` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0B2545` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#A9C8EC` | Links e destaque em texto. |
| focus | `--ds-focus` | `#E9C46A` | Anel de foco do teclado. |
| line | `--ds-line` | `#1F426B` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7290B5` | Bordas de campos e controles. |
| success | `--ds-success` | `#7ED3A0` | Sucesso. |
| danger | `--ds-danger` | `#FF9A9A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#A9C8EC` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#6FB7A5` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#E9A86A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C3A6E8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#E9D46A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Source Serif 4 | `clamp(2.5rem, 1.4rem + 4.4vw, 5rem)` | 600 | 1.04 | -0.02em | none |
| Título de seção (`headline`) | Source Serif 4 | `clamp(1.9rem, 1.3rem + 2.2vw, 3.1rem)` | 600 | 1.1 | -0.015em | none |
| Título (`title`) | Source Serif 4 | `clamp(1.2rem, 1.06rem + 0.5vw, 1.45rem)` | 600 | 1.25 | normal | none |
| Corpo (`body`) | Source Sans 3 | `clamp(1.0625rem, 1rem + 0.25vw, 1.1875rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Source Sans 3 | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Source Sans 3 | `0.75rem` | 600 | 1.3 | 0.12em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `4px`, lg `6px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 2px rgb(6 28 56 / .08), 0 12px 32px -12px rgb(6 28 56 / .18)`; sobreposição `0 24px 64px -16px rgb(6 28 56 / .3)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `32px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `14px 24px` | - |
| Botão secundário | `transparent` | `var(--ds-accent)` | `var(--ds-radius-md)` | `13px 23px` | `1px solid var(--ds-accent)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- todo número com fonte, ano e unidade.
- a marca de capítulo abrindo cada seção, sempre do mesmo tamanho.
- fotografia real da operação, com pessoas e lugares identificáveis.

## Não faça

- gradientes, ícones 3D, ilustração de bonequinho.
- azul-aço em texto ou em dado.
- mais de um botão marinho preenchido por seção.

## Tom de voz

Formal sem ser burocrática, frases completas, números em vez de adjetivos. CTAs: "Baixar o relatório", "Conhecer a empresa", "Falar com relações institucionais".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="institucional" data-mw-mode="light" data-mw-material="flat" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,wght@0,600;1,600&family=Source+Sans+3:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=institucional&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=institucional&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
