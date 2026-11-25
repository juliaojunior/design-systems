# Blueprint (`blueprint`)

> Traço branco sobre azul da Prússia, papel milimetrado e cotas. Engenharia que mostra como funciona.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Tecnologia |
| Tags | técnico, engenharia, azul, grade, desenho |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sublinhado |
| Fontes | Chivo (display; pesos 400, 700); Chivo Mono (mono; pesos 400, 500) |

## Caráter

Blueprint. Cópia heliográfica de engenharia, traço branco sobre azul da Prússia, papel milimetrado e linhas de cota. Para hardware, arquitetura, engenharia, indústria, produtos físicos e cursos técnicos.

- **Palavras-chave:** técnico, honesto, construído
- **Parece com:** desenho de patente, prancha de arquiteto, manual de montagem de uma bicicleta boa
- **Nunca parece com:** painel de SaaS azul genérico, terminal, ficção científica

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#123A64` | azul da Prússia de cópia heliográfica. É a cor de assinatura do sistema; nunca clarear para azul de interface. |
| surface | `--ds-surface` | `#164372` | pranchas e tabelas, um degrau mais claras, sempre com fio branco a 32 %. |
| surface-2 | `--ds-surface-2` | `#1B4E83` | pranchas e tabelas, um degrau mais claras, sempre com fio branco a 32 %. |
| text | `--ds-text` | `#DCE9F8` | branco azulado de papel copiado, 9,4:1 no fundo e 6,9:1 na surface-2. Branco puro fica para o accent. |
| text-muted | `--ds-text-muted` | `#BCD3EE` | anotações e legendas; 7,5:1 no fundo, 6,6:1 na surface e 5,3:1 sobre o cruzamento de uma linha forte com uma fina da grade, medido em pixels. |
| accent | `--ds-accent` | `#FFFFFF` | o traço. Botão principal branco com rótulo azul `#123A64` (11,6:1); links em branco puro (11,6:1) com sublinhado, o que os separa do texto azulado. |
| on-accent | `--ds-on-accent` | `#123A64` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFFFFF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFD25E` | amarelo de marca-texto, 8,1:1. Também é a segunda série de gráfico. |
| line | `--ds-line` | `rgb(220 233 248 / .16)` | grade e fios decorativos; bordas de campo a 5,0:1. |
| line-strong | `--ds-line-strong` | `#86AEDB` | grade e fios decorativos; bordas de campo a 5,0:1. |
| success | `--ds-success` | `#7FE3B0` | Sucesso. |
| danger | `--ds-danger` | `#FF9A85` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#408ee7` | Informação. |
| data-1 | `--ds-data-1` | `#FFFFFF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FFD25E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FF9A85` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7FE3D2` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B9A6FF` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F5F8FC` | Fundo da página. |
| surface | `--ds-surface` | `#EAF0F8` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#DDE7F3` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#102F52` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#3E5A7D` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#123A64` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#1A55A0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#C2410C` | Anel de foco do teclado. |
| line | `--ds-line` | `rgb(18 58 100 / .14)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#5F7EA3` | Bordas de campos e controles. |
| success | `--ds-success` | `#127566` | Sucesso. |
| danger | `--ds-danger` | `#C2412D` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#1D5BA6` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#93620F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#C2412D` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#127566` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#6B4FB8` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Chivo | `clamp(2.75rem, 1.5rem + 5vw, 5.5rem)` | 700 | 1 | -0.03em | none |
| Título de seção (`headline`) | Chivo | `clamp(2rem, 1.35rem + 2.5vw, 3.375rem)` | 700 | 1.06 | -0.02em | none |
| Título (`title`) | Chivo | `clamp(1.1875rem, 1.05rem + 0.55vw, 1.5rem)` | 700 | 1.25 | -0.01em | none |
| Corpo (`body`) | Chivo | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Chivo | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Chivo Mono | `0.75rem` | 500 | 1.3 | 0.14em | uppercase |
| Mono (`mono`) | Chivo Mono | `0.8125rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `2px`, lg `4px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px var(--ds-line-strong)`; sobreposição `0 0 0 1px var(--ds-accent), 0 24px 60px -20px rgb(6 22 40 / .6)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `14px 24px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 22px` | `1px dashed var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `1px solid rgb(var(--ds-text-rgb) / .32)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `3px 11px` | `1px solid var(--ds-accent)` |
| Navegação | `rgb(var(--ds-background-rgb) / .92)` | `var(--ds-text)` | - | `16px 0` | `1px solid rgb(var(--ds-text-rgb) / .32)` |

## Faça

- mostre o produto em desenho a traço, explodido, com cotas e chamadas.
- alinhe tudo à grade de 8 px e deixe a grade de 40 px à vista no fundo.
- use o amarelo só para marcar (foco, marca-texto, uma série).

## Não faça

- sombras suaves, gradientes, vidro, raio grande.
- preencher o desenho com cores chapadas; o sistema é de traço.
- clarear o fundo para azul de botão; o azul é o da cópia heliográfica.

## Tom de voz

Objetiva, explicativa, com medidas. Frases que dizem como funciona e quanto mede, sem superlativo. Exemplos de CTA: "Ver a ficha técnica", "Pedir um orçamento", "Baixar o projeto". Títulos podem trazer número: "Montado em 12 minutos, com 3 ferramentas."

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="blueprint" data-mw-mode="dark" data-mw-material="flat" data-mw-em="underline">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Chivo:wght@400;700&family=Chivo+Mono:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=blueprint&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=blueprint&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
