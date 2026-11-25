# Malha (`malha`)

> Malha de gradiente quente no topo, display fino e cartões brancos. Infraestrutura com elegância.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Finanças |
| Tags | gradiente, claro, fino, pagamentos, b2b |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Inter Tight (display; pesos 300, 500); Inter (body; pesos 400, 600) |

## Caráter

Malha. Uma malha de gradiente quente inclinada no topo da página, display fino e cartões brancos de traço limpo. Sofisticação clara para fintechs, pagamentos, plataformas B2B e produtos que querem parecer infraestrutura.

- **Palavras-chave:** sofisticado, claro, técnico
- **Parece com:** plataforma de pagamentos, API financeira, software de gestão para empresas, relatório de produto
- **Nunca parece com:** banco tradicional, app infantil, gradiente roxo genérico de template, página escura de cripto

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | branco de verdade, porque a malha precisa de um papel neutro para brilhar. **surface `#F6F8FB`** alterna seções; **surface-2 `#ECF0F6`** em badges e campos de código. |
| surface | `--ds-surface` | `#F6F8FB` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#ECF0F6` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0E2238` | azul-tinta, 16,1:1. **text-muted `#4A5C72`**: 6,9:1 no branco. |
| text-muted | `--ds-text-muted` | `#4A5C72` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0B6B6C` | verde-petróleo, o complemento frio da malha quente. Botão com rótulo branco (6,3:1), links, o número em destaque. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0B6B6C` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0B6B6C` | Anel de foco do teclado. |
| line | `--ds-line` | `#E2E7EE` | fios de cartão e bordas de campo (3,6:1). |
| line-strong | `--ds-line-strong` | `#7A889B` | fios de cartão e bordas de campo (3,6:1). |
| success | `--ds-success` | `#1C7A4A` | Sucesso. |
| danger | `--ds-danger` | `#C42B3C` | Erro. |
| warning | `--ds-warning` | `#c68108` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0B6B6C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D2492A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2C4FB0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#A03A86` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8C6A00` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0A1626` | Fundo da página. |
| surface | `--ds-surface` | `#102136` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#182C44` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F1F4F8` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A6B4C6` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#47D1C8` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#04211F` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#5ADBD2` | Links e destaque em texto. |
| focus | `--ds-focus` | `#5ADBD2` | Anel de foco do teclado. |
| line | `--ds-line` | `#1F334D` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#62758F` | Bordas de campos e controles. |
| success | `--ds-success` | `#5FD39A` | Sucesso. |
| danger | `--ds-danger` | `#FF8597` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#47D1C8` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FF8E6E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#86A2FF` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F08ACB` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#E5C255` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter Tight | `clamp(3rem, 1.4rem + 6.4vw, 7rem)` | 300 | 0.98 | -0.035em | none |
| Título de seção (`headline`) | Inter Tight | `clamp(2.1rem, 1.4rem + 2.8vw, 3.75rem)` | 300 | 1.05 | -0.03em | none |
| Título (`title`) | Inter Tight | `clamp(1.2rem, 1.05rem + 0.6vw, 1.5rem)` | 500 | 1.25 | -0.015em | none |
| Corpo (`body`) | Inter | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.62 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Inter | `0.75rem` | 600 | 1.3 | 0.14em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `12px`, lg `20px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 2px 6px rgb(8 26 46 / .06), 0 30px 60px -30px rgb(8 26 46 / .3)`; sobreposição `0 4px 10px rgb(8 26 46 / .08), 0 50px 100px -20px rgb(8 26 46 / .32)`
- **Seção:** `128px` (no celular `76px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `13px 22px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 20px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 11px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .78)` | `var(--ds-text)` | - | `16px 0` | `1px solid var(--ds-line)` |

## Faça

- uma malha por página, no topo (e no máximo um eco pequeno no rodapé).
- mantenha o display fino e grande; o peso 300 só funciona acima de 40 px.
- deixe muito branco em volta dos cartões.

## Não faça

- texto secundário, botões ou links sobre a malha.
- gradiente roxo e azul saturado, gradiente em botão, texto em gradiente.
- display fino abaixo de 40 px ou em fundo escuro sem subir para 400.

## Tom de voz

Técnica e confiante, frases curtas, números verificáveis. CTAs: "Começar agora", "Falar com vendas", "Ler a documentação".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="malha" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;500&family=Inter:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=malha&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=malha&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
