# Bossa (`bossa`)

> Capa de disco dos anos 1960. Preto e branco, caixa baixa e pontos vermelhos no contratempo.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Brasil |
| Tags | geométrica, caixa-baixa, preto-e-branco, ponto-vermelho, música |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Jost (display; pesos 400, 500, 600) |

## Caráter

Bossa. Capa de disco brasileiro do começo dos anos 1960. Foto em preto e branco de alto contraste, muito branco, geométrica em caixa baixa e pontos vermelhos que dão o ritmo. Elegância econômica para música, cultura, gastronomia e marcas com bossa.

- **Palavras-chave:** econômico, sincopado, elegante
- **Parece com:** selo de discos independente, programação de casa de shows, restaurante autoral, livraria, marca de moda praia sóbria
- **Nunca parece com:** cartão-postal do Rio, calçadão em ondas, violão com chapéu-panamá, saudosismo de vinil com chiado e madeira

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F4F1EA` | papel-cartão branco, levemente amarelado pelo tempo. **surface `#EAE5D9`** e **surface-2 `#DED8CA`**: o verso da capa e a etiqueta do disco. |
| surface | `--ds-surface` | `#EAE5D9` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#DED8CA` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#111111` | preto de impressão, 16,7:1. **text-muted `#4D4A45`**: créditos e notas, 7,8:1. |
| text-muted | `--ds-text-muted` | `#4D4A45` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#C8102E` | o vermelho do ponto. Botão principal, os pontos, o marcador do plano escolhido. Rótulo branco, 5,9:1. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#B50E2A` | o mesmo vermelho um tom abaixo, para links e palavras em destaque (6,1:1 no papel, 5,5:1 na superfície). |
| focus | `--ds-focus` | `#111111` | anel preto de 2 px. O vermelho fica livre para os pontos. |
| line | `--ds-line` | `#D6D1C5` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7A766D` | Bordas de campos e controles. |
| success | `--ds-success` | `#2F7468` | Sucesso. |
| danger | `--ds-danger` | `#B50E2A` | Erro. |
| warning | `--ds-warning` | `#b57508` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#C8102E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#111111` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#24578C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8C6A12` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#2F7468` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#121212` | Fundo da página. |
| surface | `--ds-surface` | `#1C1C1C` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#272727` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F2EFE8` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A9A59D` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#D91A2E` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FF5A5F` | Links e destaque em texto. |
| focus | `--ds-focus` | `#F2EFE8` | Anel de foco do teclado. |
| line | `--ds-line` | `#2E2E2E` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#77746E` | Bordas de campos e controles. |
| success | `--ds-success` | `#5FBFAE` | Sucesso. |
| danger | `--ds-danger` | `#FF5A5F` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FF5A5F` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#F2EFE8` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#6FA3DC` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#D9B04A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#5FBFAE` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Jost | `clamp(2.75rem, 1.2rem + 4.4vw, 5.5rem)` | 500 | 0.92 | -0.035em | lowercase |
| Título de seção (`headline`) | Jost | `clamp(2.1rem, 1.35rem + 3vw, 3.75rem)` | 500 | 1 | -0.025em | lowercase |
| Título (`title`) | Jost | `clamp(1.3rem, 1.12rem + 0.7vw, 1.75rem)` | 500 | 1.15 | -0.01em | none |
| Corpo (`body`) | Jost | `clamp(1.0625rem, 1rem + 0.25vw, 1.1875rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Jost | `0.9375rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Jost | `0.75rem` | 600 | 1.3 | 0.16em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `1.5px`
- **Sombras:** elevada `0 24px 48px -28px rgb(0 0 0 / .35)`; sobreposição `0 40px 90px -30px rgb(0 0 0 / .45)`
- **Seção:** `144px` (no celular `80px`); largura máxima `1160px`; margem lateral `clamp(20px, 6vw, 72px)`; vão entre cartões `32px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1000ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 30px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 28px` | `1.5px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `32px` | `none` |
| Campo | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 2px` | `1.5px solid var(--ds-text)` |
| Selo | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `20px 0` | - |

## Faça

- deixe muito branco e confie no quadrado e no círculo.
- trate toda foto em preto e branco de alto contraste, com grão.
- alinhe os pontos a uma diagonal ou linha da grade.

## Não faça

- vermelho sobre a foto, foto colorida, mais de três pontos na tela.
- raio intermediário, sombra, gradiente, textura de vinil ou madeira.
- clichês de praia, coqueiro, calçadão, violão.

## Tom de voz

Curta, cool e afetuosa, com ritmo. Títulos em caixa baixa e sem ponto final; frases que poderiam ser nome de faixa. Exemplos de CTA: "quero ouvir", "reservar uma mesa", "ver a agenda".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="bossa" data-mw-mode="light" data-mw-material="paper" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=bossa&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=bossa&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
