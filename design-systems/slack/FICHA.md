# Slack (`slack`)

> Berinjela profunda em pílulas bem acolchoadas e na faixa final, hero sobre névoa pastel de pêssego e lavanda, títulos geométricos largos em negrito.

**Estilo de marca.** Este sistema recria o visual da marca Slack como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Slack) |
| Família | Institucional |
| Tags | claro, berinjela, pastel, pílula, comunicação |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Sem destaque |
| Fontes | Poppins (display; pesos 700); Lato (body; pesos 400, 700) |

## Caráter

Slack. Trabalho em conversa, com berinjela profunda nos botões em pílula bem acolchoados e na faixa final, hero sobre uma névoa pastel de pêssego, lavanda e verde, geométrica larga em negrito nos títulos e azul só nos links.

- **Palavras-chave:** acolhedor, coletivo, confiável
- **Parece com:** ferramenta de comunicação de equipe, plataforma de colaboração corporativa, comunidade profissional
- **Nunca parece com:** revista de luxo, painel neon, marca infantil

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o conteúdo. O hero ganha a névoa pastel por cima (`motif.css`). |
| surface | `--ds-surface` | `#F4EDE4` | o creme quente dos cartões de recurso e das etiquetas. **surface-2 `#F9F0FF`**: a lavanda pálida do botão secundário e de faixas suaves. |
| surface-2 | `--ds-surface-2` | `#F9F0FF` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#1D1D1D` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#696969` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#4A154B` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#1264A3` | o azul de link, 6,2:1 no branco e 5,4:1 no creme. |
| focus | `--ds-focus` | `#1264A3` | o azul de link, 6,2:1 no branco e 5,4:1 no creme. |
| line | `--ds-line` | `#E6E6E6` | fios de cartão e tabela. **line-strong `#868686`**: o fio de campo da referência (`#E6E6E6`) mede 1,2:1; escureci até 3,6:1. O fio forte da referência é preto puro, forte demais para campos. |
| line-strong | `--ds-line-strong` | `#868686` | Bordas de campos e controles. |
| success | `--ds-success` | `#007A5A` | Sucesso. |
| danger | `--ds-danger` | `#CC4117` | Erro. |
| warning | `--ds-warning` | `#bc7a08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#4A154B` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#1264A3` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#007A5A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#CC4117` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B0457E` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Poppins | `clamp(2.5rem, 1.6rem + 3vw, 4rem)` | 700 | 1.12 | -0.012em | none |
| Título de seção (`headline`) | Poppins | `clamp(2rem, 1.5rem + 1.7vw, 3.125rem)` | 700 | 1.12 | -0.012em | none |
| Título (`title`) | Poppins | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 700 | 1.33 | -0.004em | none |
| Corpo (`body`) | Lato | `clamp(1rem, 0.95rem + 0.25vw, 1.125rem)` | 400 | 1.55 | normal | none |
| Corpo pequeno (`body-sm`) | Lato | `0.875rem` | 400 | 1.43 | 0.007em | none |
| Rótulo (`label`) | Lato | `0.75rem` | 700 | 1.2 | 0.08em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `16px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 5px 20px rgb(0 0 0 / .1)`; sobreposição `0 1px 10px rgb(0 0 0 / .2), 0 24px 64px rgb(0 0 0 / .14)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1240px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `14px 28px` | - |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 30px` | `none` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `10px 12px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `6px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- berinjela só em botão, plano em destaque, faixa final e números de estatística.
- hero sempre sobre a névoa pastel, com a interface do produto flutuando por cima.
- pílulas acolchoadas, nunca menos que 14 × 28 px.
- a página leva o nome e a marca do usuário. Nunca o nome, o logotipo, o emblema, a mascote, os slogans, as fotos de produto ou os ícones da marca de referência.

## Não faça

- berinjela em texto corrido; uma terceira cor de destaque além da berinjela e do azul de link.
- botão retangular; display com tracking zero.
- tela de login, de pagamento ou de credenciais que imite a marca de referência.

## Tom de voz

Tom de colega prestativo: frases de 8 a 16 palavras, segunda pessoa, otimismo sem exagero ("Sua equipe conversa, decide e entrega no mesmo lugar"). Estatísticas como prova, em algarismos grandes ("87 % das equipes", "43 % menos reuniões"). Botões com verbo ("Experimente grátis", "Fale com vendas"). Sem exclamação.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="slack" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Poppins:wght@700&family=Lato:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=slack&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=slack&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/slack/DESIGN.md (licença MIT). Usado: paleta (berinjela, creme, lavanda, azul de link, cores semânticas), hierarquia tipográfica, raios, botões acolchoados, névoa pastel do hero e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
