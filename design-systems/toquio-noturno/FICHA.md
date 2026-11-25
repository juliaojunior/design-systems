# Tóquio Noturno (`toquio-noturno`)

> Cidade acesa à noite, azul-marinho com letreiros azuis e violeta. Moderno, calmo e luminoso.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Tecnologia |
| Tags | noturno, azul, violeta, escuro, letreiro |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Brilho |
| Fontes | M PLUS 1 (display; pesos 400, 500, 800); M PLUS 1 Code (mono; pesos 400) |

## Caráter

Tóquio Noturno. Cidade acesa à noite em azul-marinho, com letreiros em azul e violeta e um laranja de lanterna. Para produtos digitais, apps, eventos de tecnologia e cursos que querem ser modernos sem gritar.

- **Palavras-chave:** noturno, urbano, sereno
- **Parece com:** app bem desenhado de transporte noturno, evento de tecnologia em cidade grande, editor de código numa madrugada boa
- **Nunca parece com:** cyberpunk com chuva e glitch, synthwave com sol listrado, terminal de fósforo

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#1A1B26` | azul-marinho de céu urbano, nunca preto puro. |
| surface | `--ds-surface` | `#1F2335` | cartões, painéis e linhas de tabela, com fio `line` `#2F344B`. |
| surface-2 | `--ds-surface-2` | `#292E42` | cartões, painéis e linhas de tabela, com fio `line` `#2F344B`. |
| text | `--ds-text` | `#C0CAF5` | azul-gelo, 10,6:1 no fundo e 8,3:1 na surface-2. |
| text-muted | `--ds-text-muted` | `#9AA3CF` | legendas e metadados; 6,9:1 no fundo, 6,3:1 na surface. O cinza-azulado de comentário original (`#565F89`) mede 2,7:1 e não entra em texto. |
| accent | `--ds-accent` | `#7AA2F7` | azul de letreiro. Botão com rótulo `#16161E` (7,1:1); como texto, a mesma cor (6,8:1). |
| on-accent | `--ds-on-accent` | `#16161E` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#7AA2F7` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FF9E64` | laranja de lanterna, 8,4:1. É a única cor quente da página fora dos gráficos. |
| line | `--ds-line` | `#2F344B` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#737AA2` | Bordas de campos e controles. |
| success | `--ds-success` | `#9ECE6A` | Sucesso. |
| danger | `--ds-danger` | `#F7768E` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#7AA2F7` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#BB9AF7` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FF9E64` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#9ECE6A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#F7768E` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#E9EAF0` | Fundo da página. |
| surface | `--ds-surface` | `#F3F4F8` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#DCDFEA` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#2B3152` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#535B82` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#2E5FD0` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#2A58C2` | Links e destaque em texto. |
| focus | `--ds-focus` | `#B15C00` | Anel de foco do teclado. |
| line | `--ds-line` | `#CDD1E0` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6E759C` | Bordas de campos e controles. |
| success | `--ds-success` | `#4E7A2E` | Sucesso. |
| danger | `--ds-danger` | `#D02E5C` | Erro. |
| warning | `--ds-warning` | `#ba7908` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#2E6CE0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#7847BD` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#B15C00` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#4E7A2E` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#D02E5C` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | M PLUS 1 | `clamp(2.75rem, 1.5rem + 5vw, 5.75rem)` | 800 | 1.02 | -0.035em | none |
| Título de seção (`headline`) | M PLUS 1 | `clamp(2rem, 1.35rem + 2.5vw, 3.375rem)` | 800 | 1.08 | -0.025em | none |
| Título (`title`) | M PLUS 1 | `clamp(1.1875rem, 1.05rem + 0.55vw, 1.5rem)` | 500 | 1.3 | -0.01em | none |
| Corpo (`body`) | M PLUS 1 | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | M PLUS 1 | `0.9375rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | M PLUS 1 Code | `0.75rem` | 400 | 1.3 | 0.2em | uppercase |
| Mono (`mono`) | M PLUS 1 Code | `0.875rem` | 400 | 1.55 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `12px`, lg `20px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px var(--ds-line), 0 24px 60px -24px rgb(0 0 0 / .5), 0 0 48px -8px rgb(var(--ds-accent-rgb) / .18)`; sobreposição `0 0 0 1px var(--ds-line-strong), 0 40px 100px -20px rgb(0 0 0 / .55)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `14px 24px` | `0 0 36px -6px rgb(var(--ds-accent-rgb) / .45)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 22px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .88)` | `var(--ds-text)` | - | `16px 0` | `1px solid var(--ds-line)` |

## Faça

- use a luz em pontos (um botão, uma palavra, um cartão) e deixe o resto em azul-marinho.
- fotografe ou ilustre a cidade, a noite, janelas acesas; nunca o dia.
- mantenha o laranja para foco, alertas e uma série de gráfico.

## Não faça

- chuva, glitch, faixas de advertência, letras quebradas.
- o cinza-azulado de comentário (`#565F89`) em qualquer texto.
- imitar caracteres japoneses como enfeite; a referência é de clima, não de alfabeto.

## Tom de voz

Próxima, calma, confiante. Frases médias, sem gíria e sem exclamação. Exemplos de CTA: "Começar agora", "Ver como funciona", "Baixar o app". Títulos com imagem de luz e caminho: "Seu projeto, aceso a noite toda."

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="toquio-noturno" data-mw-mode="dark" data-mw-material="flat" data-mw-em="glow">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=M+PLUS+1:wght@400;500;800&family=M+PLUS+1+Code:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=toquio-noturno&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=toquio-noturno&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- Tokyo Night, de Folke Lemaitre (github.com/folke/tokyonight.nvim) (licença Apache-2.0). Usado: matizes das paletas night e day: fundos, texto, azul, violeta, laranja, verde e vermelho

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
