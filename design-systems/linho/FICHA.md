# Linho (`linho`)

> Folhas brancas sobre linho morno, violeta-lavanda nas ações e marca-texto no que importa.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Minimalista |
| Tags | sans, linho, calmo, produtividade, lavanda, claro, escuro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Marca-texto |
| Fontes | Albert Sans (body; pesos 400, 500, 600); Fragment Mono (mono; pesos 400) |

## Caráter

Linho. Espaço de trabalho calmo. Folhas brancas sobre um fundo de linho morno, grotesca amigável, violeta-lavanda nas ações e marca-texto nas palavras que importam; para produtividade, educação online, ferramentas de equipe e produtos de software tranquilos.

- **Palavras-chave:** organizado, acolhedor, sereno
- **Parece com:** aplicativo de notas e tarefas bem cuidado, plataforma de curso com boa leitura, ferramenta de equipe que não grita
- **Nunca parece com:** painel escuro de dados, revista, página de oferta agressiva

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F7F5F0` | linho cru, morno e claro. As folhas brancas se destacam dele sem precisar de sombra grande. |
| surface | `--ds-surface` | `#FFFFFF` | a folha. **surface-2 `#EFECE5`**: estados de hover e seleção, rodapé e áreas de apoio. |
| surface-2 | `--ds-surface-2` | `#EFECE5` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#1F1E1B` | carvão, 15,3:1 no linho e 16,7:1 na folha. **text-muted `#6B665D`**: 5,2:1 no linho e 5,7:1 na folha. |
| text-muted | `--ds-text-muted` | `#6B665D` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#6A58A8` | violeta-lavanda. Botão com rótulo branco (5,9:1), link (5,4:1 no linho), foco e caixas marcadas. Hover escurece para `#5B4A96`. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#6A58A8` | Links e destaque em texto. |
| focus | `--ds-focus` | `#6A58A8` | Anel de foco do teclado. |
| line | `--ds-line` | `#E6E2D9` | o fio das folhas. **line-strong `#857F73`**: borda de campo, 3,7:1. |
| line-strong | `--ds-line-strong` | `#857F73` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E8A5A` | tarefa concluída e prazo vencido. |
| danger | `--ds-danger` | `#C8402F` | tarefa concluída e prazo vencido. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#6A58A8` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#C26A3D` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2E8A7A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#A07A10` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C2527A` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#191817` | Fundo da página. |
| surface | `--ds-surface` | `#22211F` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#2C2A27` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#ECE9E2` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A39E94` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#6E5DC0` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#B4A8F0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#B4A8F0` | Anel de foco do teclado. |
| line | `--ds-line` | `#33312D` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#77726A` | Bordas de campos e controles. |
| success | `--ds-success` | `#6CC48E` | Sucesso. |
| danger | `--ds-danger` | `#F07A6A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#ADA2EE` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#E8946A` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5CC4B0` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#DDB75A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#E883A6` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Albert Sans | `clamp(2.5rem, 1.5rem + 4.2vw, 5rem)` | 600 | 1.02 | -0.035em | none |
| Título de seção (`headline`) | Albert Sans | `clamp(1.875rem, 1.35rem + 2.1vw, 3rem)` | 600 | 1.08 | -0.028em | none |
| Título (`title`) | Albert Sans | `clamp(1.0625rem, 1rem + 0.3vw, 1.25rem)` | 600 | 1.35 | -0.012em | none |
| Corpo (`body`) | Albert Sans | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Albert Sans | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Albert Sans | `0.8125rem` | 600 | 1.3 | 0em | none |
| Mono (`mono`) | Fragment Mono | `0.8125rem` | 400 | 1.55 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `10px`, lg `16px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 2px rgb(28 26 22 / .06), 0 8px 24px -8px rgb(28 26 22 / .12)`; sobreposição `0 0 0 1px rgb(28 26 22 / .06), 0 24px 60px -12px rgb(28 26 22 / .22)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1160px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `700ms`, entrada `950ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `12px 20px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `11px 19px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `11px 13px` | `1px solid var(--ds-line-strong)` |
| Selo | `rgb(var(--ds-accent-rgb) / .12)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `14px 0` | `1px solid var(--ds-line)` |

## Faça

- mostre o produto em folhas brancas; use listas de tarefas e atalhos como linguagem.
- um marca-texto por título; violeta só em ação, foco e seleção.
- ilustrações a traço com manchas de lavanda.

## Não faça

- sombras grandes, gradientes coloridos, fundos escuros no modo claro.
- caixa alta inteira, selos em várias cores ao mesmo tempo, cantos acima de 16 px.

## Tom de voz

Prestativa e calma, em segunda pessoa, com frases curtas e concretas sobre o que a pessoa vai conseguir organizar. CTAs: "Começar grátis", "Ver como funciona", "Importar minhas notas".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="linho" data-mw-mode="light" data-mw-material="flat" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Albert+Sans:wght@400;500;600&family=Fragment+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=linho&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=linho&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
