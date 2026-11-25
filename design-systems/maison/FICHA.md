# Maison (`maison`)

> Marfim, tinta preta e uma serifa que sussurra. O vazio de um lookbook de alta-costura.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Luxo |
| Tags | serifa-fina, claro, moda, monocromático, vazio |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Parado |
| Destaque nos títulos | Itálico |
| Fontes | Cormorant Garamond (display; pesos 300, 500; itálico); Tenor Sans (body; pesos 400) |

## Caráter

Maison. Alta-costura em papel marfim. Serifa sussurrada, tinta preta e muito vazio para moda, ateliês, joias autorais, noivas e marcas de autor.

- **Palavras-chave:** silencioso, preciso, autoral
- **Parece com:** catálogo de coleção, convite de desfile, vitrine de ateliê de bairro nobre
- **Nunca parece com:** loja de departamento, liquidação, página de cupom

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F7F3EC` | marfim de papel algodão. Branco puro nunca. |
| surface | `--ds-surface` | `#EFE9DF` | linho cru, para cartões e o fundo de fotos recortadas. |
| surface-2 | `--ds-surface-2` | `#E6DED1` | linho cru, para cartões e o fundo de fotos recortadas. |
| text | `--ds-text` | `#1C1A17` | nanquim, 15,7:1. |
| text-muted | `--ds-text-muted` | `#5F5850` | legendas e composição da peça, 6,3:1. |
| accent | `--ds-accent` | `#1C1A17` | o botão é preto. Alta-costura não precisa de cor para chamar; o contraste de nanquim no marfim já é o gesto. Rótulo em marfim, 15,7:1. |
| on-accent | `--ds-on-accent` | `#F7F3EC` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#6B4F3C` | o fio caramelo. Links, palavra em itálico e foco usam esse marrom de linha de alinhavo, 6,8:1. É a única cor quente do sistema. |
| focus | `--ds-focus` | `#6B4F3C` | Anel de foco do teclado. |
| line | `--ds-line` | `#DDD4C6` | fios e o pesponto. **line-strong `#8E8476`**: base dos campos, 3,3:1. |
| line-strong | `--ds-line-strong` | `#8E8476` | Bordas de campos e controles. |
| success | `--ds-success` | `#4F6B3F` | Sucesso. |
| danger | `--ds-danger` | `#9B3A32` | Erro. |
| warning | `--ds-warning` | `#b87708` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#2A2723` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#9A7454` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5A6F86` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8E3B3B` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#6E7547` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#121110` | Fundo da página. |
| surface | `--ds-surface` | `#1B1A18` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#252321` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#EFE9DF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A39B8F` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#EFE9DF` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#121110` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#CDB399` | Links e destaque em texto. |
| focus | `--ds-focus` | `#CDB399` | Anel de foco do teclado. |
| line | `--ds-line` | `#2F2C29` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6E675E` | Bordas de campos e controles. |
| success | `--ds-success` | `#8FAE7A` | Sucesso. |
| danger | `--ds-danger` | `#D27A6E` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#E6DED1` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B8936F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8095AD` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C07068` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#9BA16E` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Cormorant Garamond | `clamp(3.5rem, 1.2rem + 8.4vw, 9.5rem)` | 300 | 0.9 | -0.015em | none |
| Título de seção (`headline`) | Cormorant Garamond | `clamp(2.4rem, 1.5rem + 3.4vw, 4.5rem)` | 300 | 1 | -0.01em | none |
| Título (`title`) | Cormorant Garamond | `clamp(1.4rem, 1.2rem + 0.8vw, 1.9rem)` | 500 | 1.15 | 0em | none |
| Corpo (`body`) | Tenor Sans | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 400 | 1.75 | normal | none |
| Corpo pequeno (`body-sm`) | Tenor Sans | `0.875rem` | 400 | 1.65 | normal | none |
| Rótulo (`label`) | Tenor Sans | `0.6875rem` | 400 | 1.3 | 0.15em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 24px 60px -30px rgb(var(--ds-text-rgb) / .25)`; sobreposição `0 40px 100px -30px rgb(var(--ds-text-rgb) / .35)`
- **Seção:** `160px` (no celular `96px`); largura máxima `1320px`; margem lateral `clamp(20px, 6vw, 96px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `260ms`, toque `100ms`, revelação `900ms`, entrada `1200ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `18px 40px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `17px 39px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid var(--ds-line)` |
| Campo | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `5px 12px` | `1px solid var(--ds-text)` |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `26px 0` | `1px solid var(--ds-line)` |

## Faça

- deixe a fotografia dominar; uma imagem grande vale mais que três médias.
- legendas de lookbook com composição e número da peça.

## Não faça

- cor saturada, gradiente, ícone colorido, selo de desconto.
- negrito, caixa alta em títulos de Cormorant, sombras em cartões.
- carrossel que gira sozinho.

## Tom de voz

Frases curtas, nominais, quase legendas. Nada de urgência. CTAs: "Ver a coleção", "Agendar prova no ateliê", "Reservar a peça".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="maison" data-mw-mode="light" data-mw-material="paper" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,500;1,300&family=Tenor+Sans:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=maison&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=maison&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
