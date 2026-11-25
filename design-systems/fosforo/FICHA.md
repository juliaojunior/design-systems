# Fósforo (`fosforo`)

> Terminal de fósforo verde com linhas de varredura e cursor de bloco. Bastidor técnico com cara de máquina que funciona.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Tecnologia |
| Tags | terminal, retrô, mono, escuro, verde |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Grade de caracteres: tudo alinhado a uma grade, como um terminal |
| Movimento | Preciso |
| Destaque nos títulos | Brilho |
| Fontes | VT323 (display; pesos 400); Fira Mono (body; pesos 400, 500) |

## Caráter

Fósforo. Monitor de fósforo verde numa sala escura, com linhas de varredura, molduras de caractere e cursor de bloco. Para cursos de programação, segurança, ferramentas de desenvolvedor e lançamentos com clima de bastidor técnico.

- **Palavras-chave:** técnico, noturno, preciso
- **Parece com:** tela de inicialização de um computador dos anos 80, painel de servidor, curso de programação que se leva a sério
- **Nunca parece com:** filme de hacker com chuva de código, neon rosa, painel de vidro com gradiente

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#060B07` | preto com um traço de verde. Nunca `#000000`: o verde no preto é o que faz o fósforo parecer aceso. |
| surface | `--ds-surface` | `#0C150E` | janelas e linhas alternadas de tabela. Sempre com moldura de caractere ou fio de 1 px. |
| surface-2 | `--ds-surface-2` | `#122016` | janelas e linhas alternadas de tabela. Sempre com moldura de caractere ou fio de 1 px. |
| text | `--ds-text` | `#C6F5D2` | fósforo pálido, 16,4:1 no fundo. O verde saturado nunca vai em texto corrido: cansa a vista e borra com o brilho. |
| text-muted | `--ds-text-muted` | `#86BE96` | comentários, legendas, metadados; 9,3:1 no fundo e 8,7:1 na surface. |
| accent | `--ds-accent` | `#3DFF85` | o fósforo aceso. Preenche o botão principal e o bloco de vídeo inverso, com rótulo `#04110A` (14,5:1). Como texto de link usa **accent-text `#5CFF98`**, 15,3:1. |
| on-accent | `--ds-on-accent` | `#04110A` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#5CFF98` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFB23D` | âmbar de segundo fósforo, 11:1. Âmbar e verde nunca se confundem, então o foco aparece até sobre o botão. |
| line | `--ds-line` | `#1C3323` | moldura apagada e moldura de controle (3,9:1). |
| line-strong | `--ds-line-strong` | `#3E7A51` | moldura apagada e moldura de controle (3,9:1). |
| success | `--ds-success` | `#3DFF85` | Sucesso. |
| danger | `--ds-danger` | `#FF6E5A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#3DFF85` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FFB23D` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5FD9E8` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#E9FFEE` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FF6E5A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | VT323 | `clamp(3.5rem, 1.9rem + 6.4vw, 8.25rem)` | 400 | 0.86 | 0em | uppercase |
| Título de seção (`headline`) | VT323 | `clamp(2.5rem, 1.6rem + 3.4vw, 4.75rem)` | 400 | 0.92 | 0em | uppercase |
| Título (`title`) | VT323 | `clamp(1.75rem, 1.45rem + 1.1vw, 2.375rem)` | 400 | 1 | 0em | none |
| Corpo (`body`) | Fira Mono | `clamp(0.9375rem, 0.9rem + 0.2vw, 1.0625rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Fira Mono | `0.875rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Fira Mono | `0.75rem` | 500 | 1.3 | 0.12em | uppercase |
| Mono (`mono`) | Fira Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `0px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px var(--ds-line-strong), 0 0 24px rgb(var(--ds-accent-rgb) / .10)`; sobreposição `0 0 0 1px var(--ds-line-strong), 0 24px 64px -12px rgb(0 0 0 / .7)`
- **Seção:** `120px` (no celular `68px`); largura máxima `1120px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.2,0,0,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `120ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `40ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `14px 24px` | - |
| Botão secundário | `transparent` | `var(--ds-accent-text)` | `var(--ds-radius-sm)` | `13px 22px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `2px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `14px 0` | `1px solid var(--ds-line)` |

## Faça

- alinhe tudo à grade de caracteres; use molduras e colchetes no lugar de caixas com sombra.
- mantenha o verde saturado para botão, vídeo inverso, cursor e séries de gráfico.
- escreva números com dígitos tabulares e unidades curtas (`12 ms`, `99,98 %`).

## Não faça

- chuva de caracteres caindo, texto tremendo, glitch contínuo.
- verde saturado em parágrafo, brilho no corpo, VT323 abaixo de 28 px.
- raio, gradiente colorido, vidro, sombra suave em cartão.

## Tom de voz

Frases curtas no imperativo, como comandos, com números concretos. Nada de exclamação nem de jargão de filme de hacker. Exemplos de CTA: "Começar agora", "Rodar a demonstração", "Ver a documentação". Microcópia pode usar a sintaxe de terminal (`$ instalar`, `ok`, `3 de 5 concluídos`) desde que o rótulo acessível diga a ação em português.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="fosforo" data-mw-mode="dark" data-mw-material="cell" data-mw-em="glow">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=VT323:wght@400&family=Fira+Mono:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=fosforo&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=fosforo&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
