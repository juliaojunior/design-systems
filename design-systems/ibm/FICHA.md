# IBM (`ibm`)

> Engenharia corporativa em branco e cinza, IBM Plex Sans leve nos títulos, um único azul firme e cantos retos em tudo.

**Estilo de marca.** Este sistema recria o visual da marca IBM como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (IBM) |
| Família | Institucional |
| Tags | corporativo, plex, azul, canto-reto, claro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | IBM Plex Sans (body; pesos 300, 400, 600); IBM Plex Mono (mono; pesos 400) |

## Caráter

IBM. Engenharia corporativa em grade de 4 px. Branco e cinzas neutros, IBM Plex Sans leve nos títulos, um único azul firme para a ação e cantos retos em tudo; o modo escuro é o tema cinza 100 do mesmo sistema.

- **Palavras-chave:** rigoroso, técnico, confiável
- **Parece com:** portal de nuvem e software corporativo, relatório técnico, página de produto de infraestrutura
- **Nunca parece com:** 

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | as duas camadas do ritmo; uma seção nova começa no branco ou numa faixa cinza. **surface-2 `#E0E0E0`**: campo desabilitado, selo, preenchimento de fio. |
| surface | `--ds-surface` | `#F4F4F4` | as duas camadas do ritmo; uma seção nova começa no branco ou numa faixa cinza. **surface-2 `#E0E0E0`**: campo desabilitado, selo, preenchimento de fio. |
| surface-2 | `--ds-surface-2` | `#E0E0E0` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#161616` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#525252` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0F62FE` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0F62FE` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0F62FE` | Anel de foco do teclado. |
| line | `--ds-line` | `#E0E0E0` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8C8C8C` | Bordas de campos e controles. |
| success | `--ds-success` | `#24A148` | verde 50 e vermelho 60 do Carbon, da referência. |
| danger | `--ds-danger` | `#DA1E28` | verde 50 e vermelho 60 do Carbon, da referência. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0F62FE` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#6929C4` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#005D5D` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#9F1853` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#1192E8` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#161616` | Fundo da página. |
| surface | `--ds-surface` | `#262626` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#393939` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F4F4F4` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#C6C6C6` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0F62FE` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#4589FF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFFFFF` | Anel de foco do teclado. |
| line | `--ds-line` | `#393939` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8C8C8C` | Bordas de campos e controles. |
| success | `--ds-success` | `#42BE65` | Sucesso. |
| danger | `--ds-danger` | `#FA4D56` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#4589FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#A56EFF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#08BDBA` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FF7EB6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#33B1FF` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | IBM Plex Sans | `clamp(2.625rem, 1.4rem + 4.1vw, 4.75rem)` | 300 | 1.17 | -0.007em | none |
| Título de seção (`headline`) | IBM Plex Sans | `clamp(2rem, 1.5rem + 1.6vw, 2.625rem)` | 300 | 1.2 | 0em | none |
| Título (`title`) | IBM Plex Sans | `clamp(1.25rem, 1.15rem + 0.4vw, 1.5rem)` | 400 | 1.33 | 0em | none |
| Corpo (`body`) | IBM Plex Sans | `1rem` | 400 | 1.5 | 0.01em | none |
| Corpo pequeno (`body-sm`) | IBM Plex Sans | `0.875rem` | 400 | 1.29 | 0.011em | none |
| Rótulo (`label`) | IBM Plex Sans | `0.875rem` | 400 | 1.29 | 0.011em | none |
| Mono (`mono`) | IBM Plex Mono | `0.875rem` | 400 | 1.43 | 0.02em | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `0 2px 6px rgb(0 0 0 / .3)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1312px`; margem lateral `clamp(16px, 2.5vw, 32px)`; vão entre cartões `32px`
- **Curvas:** saída `cubic-bezier(0,0,.3,1)`; entrada e saída `cubic-bezier(.4,.14,.3,1)`
- **Durações:** hover `110ms`, toque `100ms`, revelação `400ms`, entrada `700ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `14px 64px 14px 16px` | - |
| Botão secundário | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-sm)` | `14px 64px 14px 16px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `11px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `2px 0` | `1px solid var(--ds-line)` |

## Faça

- canto reto em todo botão, cartão, campo e contêiner.
- Plex Sans 300 nos títulos grandes e 400 no corpo, com o tracking de +0,16 px.
- guarde o azul para ação, link, foco e faixa de chamada; o resto é branco, cinza e quase preto.
- a página leva o nome e a marca do usuário, com o nome dele na navegação e no rodapé.

## Não faça

- pílula em botão, sombra em cartão, segunda cor de marca, rótulo em caixa alta.
- as oito listras horizontais do logotipo como faixa decorativa.

## Tom de voz

Tom técnico e direto, de quem resolve problema corporativo: frases de 12 a 20 palavras, voz ativa, substantivos concretos (dados, nuvem, segurança, custo). Títulos em caixa normal, com ponto final quando são frase. Números com unidade e base ("redução de 30% no custo de operação", "99,9% de disponibilidade"). Sem exclamação. Exemplos de CTA: "Fale com um especialista", "Comece agora", "Leia o relatório".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="ibm" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;600&family=IBM+Plex+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=ibm&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=ibm&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/ibm/DESIGN.md (licença MIT). Usado: papéis de cor e tons inversos (modo escuro), hierarquia tipográfica em IBM Plex Sans, raio zero, espaçamento de 4 px, componentes do Carbon e regras de uso

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
