# Pixel (`pixel`)

> Fliperama de 8 bits com cantos em degrau, bisel de 4 px e amarelo de ficha. Nostalgia de jogo sem copiar jogo nenhum.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Retrô |
| Tags | 8-bits, pixel, fliperama, escuro, degrau |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Brutalista: bordas grossas, sombra dura deslocada, nada de desfoque |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Pixelify Sans (display; pesos 400, 700); Sometype Mono (body; pesos 400, 700) |

## Caráter

Pixel. Fliperama de 8 bits. Fundo meia-noite, pixels grossos, cantos em degrau, bisel de 4 px e amarelo de ficha. Para jogos independentes, eventos geek, produtos digitais e marcas com humor nerd.

- **Palavras-chave:** retrô, nerd, nítido, divertido
- **Parece com:** página de jogo independente, campeonato de jogos, loja de produtos geek, lançamento de app com humor
- **Nunca parece com:** cópia de personagem ou de console conhecido, neon cyberpunk, terminal verde de computador

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0F0F1B` | meia-noite com um pouco de azul, a tela desligada. **surface `#1A1A2E`**: as janelas. **surface-2 `#25253F`**: botões secundários e faixas. |
| surface | `--ds-surface` | `#1A1A2E` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#25253F` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F4F4F4` | branco de tela, 17,3:1 no fundo. |
| text-muted | `--ds-text-muted` | `#A9A9C6` | lavanda acinzentada, 8,3:1. |
| accent | `--ds-accent` | `#FFD23F` | amarelo de ficha, o botão principal e os links. Rótulo meia-noite a 13,2:1; é a mesma cor como texto. |
| on-accent | `--ds-on-accent` | `#0F0F1B` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFD23F` | Links e destaque em texto. |
| focus | `--ds-focus` | `#49E7EC` | ciano, o cursor de seleção do menu de jogo. |
| line | `--ds-line` | `#2C2C48` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6A6A92` | Bordas de campos e controles. |
| success | `--ds-success` | `#5BE37D` | Sucesso. |
| danger | `--ds-danger` | `#FF4F69` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFD23F` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#49E7EC` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FF4F69` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#5BE37D` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#A78BFA` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Pixelify Sans | `clamp(2.5rem, 1.2rem + 5.4vw, 6rem)` | 700 | 1 | 0em | none |
| Título de seção (`headline`) | Pixelify Sans | `clamp(2rem, 1.35rem + 2.6vw, 3.5rem)` | 700 | 1.05 | normal | none |
| Título (`title`) | Pixelify Sans | `clamp(1.25rem, 1.1rem + 0.6vw, 1.625rem)` | 400 | 1.2 | normal | none |
| Corpo (`body`) | Sometype Mono | `clamp(0.9375rem, 0.9rem + 0.2vw, 1.0625rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Sometype Mono | `0.875rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Sometype Mono | `0.75rem` | 700 | 1.3 | 0.08em | uppercase |
| Mono (`mono`) | Sometype Mono | `0.8125rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `0px`
- **Borda:** `4px`
- **Sombras:** elevada `8px 8px 0 #06060D, 0 0 0 4px var(--ds-focus)`; sobreposição `12px 12px 0 #06060D, 0 0 0 4px var(--ds-accent)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1152px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.2,0,0,1)`; entrada e saída `cubic-bezier(.7,0,.3,1)`
- **Durações:** hover `100ms`, toque `100ms`, revelação `400ms`, entrada `640ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `16px 28px` | `inset 4px 4px 0 #FFF1B8, inset -4px -4px 0 #C99A12, 0 0 0 4px #06060D` |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `16px 28px` | `inset 4px 4px 0 #3A3A5C, inset -4px -4px 0 #15152A, 0 0 0 4px var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `28px` | `4px solid var(--ds-line-strong)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `4px solid var(--ds-line-strong)` |
| Selo | `var(--ds-focus)` | `var(--ds-background)` | `var(--ds-radius-sm)` | `4px 10px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `16px 0` | `4px solid var(--ds-line)` |

## Faça

- tudo em múltiplos de 4 px; cantos em degrau; sprites desenhados à mão.
- ilustração em pixel art autoral, com paleta limitada às cores de dados.

## Não faça

- personagens, fases, sons ou logotipos de jogos e consoles reais.
- sombras com desfoque, degradês suaves, ícones de traço fino.
- Pixelify abaixo de 20 px nem em parágrafo; texto piscando sem parar.

## Tom de voz

Bem-humorada e direta, com vocabulário de jogo usado com moderação (fase, vida extra, chefão). Exemplos de CTA: "Jogar a demo", "Garantir meu ingresso", "Subir de nível".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="pixel" data-mw-mode="dark" data-mw-material="brutal" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@400;700&family=Sometype+Mono:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=pixel&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=pixel&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
