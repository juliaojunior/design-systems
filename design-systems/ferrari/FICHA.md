# Ferrari (`ferrari`)

> Carvão quase preto, títulos brancos de peso médio e o vermelho de corrida só no botão reto. Uma chapa de pintura vermelha faz o papel da foto do carro.

**Estilo de marca.** Este sistema recria o visual da marca Ferrari como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Ferrari) |
| Família | Luxo |
| Tags | carvão, vermelho, editorial, automotivo, escuro |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Sem destaque |
| Fontes | Instrument Sans (display; pesos 400, 500, 700) |

## Caráter

Ferrari. Editorial de cinema em claro-escuro. Carvão quase preto, títulos brancos de peso médio com tracking negativo, botões retos em Rosso Corsa com rótulo em caixa alta e uma chapa vermelha de pintura de corrida no lugar da foto.

- **Palavras-chave:** claro-escuro, precisão, raridade
- **Parece com:** revista de automóvel de luxo, catálogo de alta relojoaria, programa de corrida
- **Nunca parece com:** varejo com vermelho em toda parte, landing com botão arredondado, painel de SaaS

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#181818` | carvão levemente quente. A marca não usa preto puro. |
| surface | `--ds-surface` | `#303030` | o degrau de brilho que faz o cartão subir; sem sombra. |
| surface-2 | `--ds-surface-2` | `#3C3C3C` | o degrau de brilho que faz o cartão subir; sem sombra. |
| text | `--ds-text` | `#FFFFFF` | títulos e ênfase. **text-muted `#989898`**: o corpo da marca é `#969696`; ele mede 4,46:1 sobre o cartão `#303030`, então clareei dois níveis para 4,58:1 (ΔE2000 menor que 1). |
| text-muted | `--ds-text-muted` | `#989898` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#DA291C` | botão principal e faixa de pintura, com rótulo branco a 4,87:1. Um vermelho cheio por tela. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFFFFF` | a marca não escreve em vermelho; link, sobrancelha e número em destaque ficam brancos. O vermelho como texto só aparece em posição de corrida e marcadores, em `#F13A2C`, o tom de alerta da marca, que mede 4,55:1 no carvão. |
| focus | `--ds-focus` | `#F6E500` | o amarelo do anel de foco da marca, 13,6:1. |
| line | `--ds-line` | `#303030` | fio de 1 px entre blocos; o cinza `#666666` da marca marca bordas de campo (3,09:1). |
| line-strong | `--ds-line-strong` | `#666666` | fio de 1 px entre blocos; o cinza `#666666` da marca marca bordas de campo (3,09:1). |
| success | `--ds-success` | `#03904A` | Sucesso. |
| danger | `--ds-danger` | `#F13A2C` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#F13A2C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FFFFFF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#4C98B9` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#F6E500` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#989898` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#F7F7F7` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#EBEBEB` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#181818` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#666666` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#DA291C` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#181818` | Links e destaque em texto. |
| focus | `--ds-focus` | `#181818` | Anel de foco do teclado. |
| line | `--ds-line` | `#D2D2D2` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8F8F8F` | Bordas de campos e controles. |
| success | `--ds-success` | `#03904A` | Sucesso. |
| danger | `--ds-danger` | `#DA291C` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#DA291C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#181818` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2B7A9C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8C7A00` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#6E6E6E` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Instrument Sans | `clamp(2.5rem, 1.3rem + 4.4vw, 5rem)` | 500 | 1.05 | -0.02em | none |
| Título de seção (`headline`) | Instrument Sans | `clamp(1.75rem, 1.35rem + 1.4vw, 2.25rem)` | 500 | 1.2 | -0.01em | none |
| Título (`title`) | Instrument Sans | `1.125rem` | 700 | 1.2 | 0 | none |
| Corpo (`body`) | Instrument Sans | `0.9375rem` | 400 | 1.5 | 0 | none |
| Corpo pequeno (`body-sm`) | Instrument Sans | `0.8125rem` | 400 | 1.5 | 0 | none |
| Rótulo (`label`) | Instrument Sans | `0.75rem` | 700 | 1.4 | 0.1em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `0px`, lg `0px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 8px rgb(0 0 0 / .1)`; sobreposição `0 30px 80px -20px rgb(0 0 0 / .6)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `900ms`, entrada `1250ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `0px` | `15px 32px` | `none` |
| Botão secundário | `transparent` | `var(--ds-text)` | `0px` | `14px 31px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `10px 0` | `1px solid var(--ds-line)` |

## Faça

- reserve o vermelho para o botão principal, a faixa de pintura e marcadores de posição.
- canto reto em todo botão e cartão; rótulo de botão em caixa alta com 0,1 em.
- título em 500 com tracking negativo; deixe a foto carregar o peso.
- alterne blocos carvão com faixas brancas editoriais para preço e catálogo.

## Não faça

- um segundo vermelho saturado, botão em pílula, título em negrito, fundo preto puro, sombra em níveis.
- amarelo fora do anel de foco e de um ou outro destaque de dado.

## Tom de voz

Tom de revista: frases de 8 a 16 palavras, completas, sem exclamação, com um substantivo forte por título. Fala de herança e de precisão com fatos, não com adjetivos. Números em algarismos com unidade e separador brasileiro ("830 cv", "0 a 100 em 2,9 s", "R$ 3,2 milhões"). CTAs curtos, que viram caixa alta no botão: "Descobrir", "Agendar visita", "Ver a ficha".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="ferrari" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=ferrari&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=ferrari&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/ferrari/DESIGN.md (licença MIT). Usado: paleta (Rosso Corsa e seus tons de pressão, carvão, cinzas de corpo, fios, amarelo do anel de foco, azul de informação, verde de sucesso, faixas claras editoriais), hierarquia tipográfica (80/56/36 px a 500, tracking de -1,6 px, rótulos de botão em caixa alta com 1,4 px), raios, escala de espaçamento de 8 px, gradientes vermelho e cinza

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
