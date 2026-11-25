# Console (`console`)

> Terminal moderno em preto e branco com um pêssego de cursor. Ferramenta séria, sem neon e sem nostalgia.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Tecnologia |
| Tags | terminal, mono, escuro, minimalista, dev |
| Modos | padrão escuro; alternativo claro |
| Material | Grade de caracteres: tudo alinhado a uma grade, como um terminal |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Azeret Mono (display; pesos 400, 600); Geist (body; pesos 400, 500) |

## Caráter

Console. Terminal moderno em preto e branco, com realces pêssego e menta, molduras arredondadas de caractere e cursor de bloco. Para ferramentas de desenvolvedor, APIs, automação e produtos digitais que vendem para quem programa.

- **Palavras-chave:** preciso, sóbrio, contemporâneo
- **Parece com:** CLI bem documentada, editor minimalista, painel de API que alguém cuidou
- **Nunca parece com:** terminal retrô de fósforo, cena de hacker, painel de SaaS com gradiente roxo

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#101010` | preto neutro, sem matiz. É o tom do terminal, não da madrugada. |
| surface | `--ds-surface` | `#161616` | painéis e linhas de código. Diferença de um degrau só; o que separa é o fio `line` `#282828`. |
| surface-2 | `--ds-surface-2` | `#1E1E1E` | painéis e linhas de código. Diferença de um degrau só; o que separa é o fio `line` `#282828`. |
| text | `--ds-text` | `#EDEDED` | 16,3:1 no fundo. Branco puro só no título do hero, se tanto. |
| text-muted | `--ds-text-muted` | `#A0A0A0` | o cinza de comentário; 7,3:1 no fundo e 6,9:1 na surface. |
| accent | `--ds-accent` | `#FFC799` | pêssego. Botão principal, cursor, palavra em destaque, primeira série de gráfico. Rótulo `#101010` a 12,6:1; como texto, a mesma cor (12,6:1). |
| on-accent | `--ds-on-accent` | `#101010` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FFC799` | Links e destaque em texto. |
| focus | `--ds-focus` | `#99FFE4` | menta, 16,1:1. Também é a cor de sucesso e de diff adicionado. |
| line | `--ds-line` | `#282828` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6B6B6B` | bordas de campo e botão secundário, 3,6:1. |
| success | `--ds-success` | `#99FFE4` | Sucesso. |
| danger | `--ds-danger` | `#FF8080` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FFC799` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#99FFE4` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FF8080` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#9EBBFF` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#BDBDBD` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F6F6F3` | Fundo da página. |
| surface | `--ds-surface` | `#EEEEEA` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E4E4DF` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#141414` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#585855` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#F2A46B` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#141414` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#9A4512` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0B7A66` | Anel de foco do teclado. |
| line | `--ds-line` | `#DADAD4` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#86867F` | Bordas de campos e controles. |
| success | `--ds-success` | `#0B7A66` | Sucesso. |
| danger | `--ds-danger` | `#C93C3C` | Erro. |
| warning | `--ds-warning` | `#bc7a08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#C2591A` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#0B7A66` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#C93C3C` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3B63C4` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#6E6E68` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Azeret Mono | `clamp(2.5rem, 1.45rem + 4.2vw, 5.25rem)` | 600 | 1.02 | -0.045em | none |
| Título de seção (`headline`) | Azeret Mono | `clamp(1.875rem, 1.3rem + 2.3vw, 3.25rem)` | 600 | 1.08 | -0.035em | none |
| Título (`title`) | Azeret Mono | `clamp(1.125rem, 1rem + 0.5vw, 1.375rem)` | 600 | 1.25 | -0.015em | none |
| Corpo (`body`) | Geist | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Geist | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Azeret Mono | `0.8125rem` | 400 | 1.3 | 0em | lowercase |
| Mono (`mono`) | Azeret Mono | `0.875rem` | 400 | 1.55 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `6px`, lg `10px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px var(--ds-line), 0 16px 40px -16px rgb(0 0 0 / .5)`; sobreposição `0 0 0 1px var(--ds-line-strong), 0 28px 72px -18px rgb(0 0 0 / .55)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `120ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `35ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `13px 22px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 20px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-sm)` | `3px 9px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `14px 0` | `1px solid var(--ds-line)` |

## Faça

- deixe tudo em cinza e acenda só o que importa em pêssego.
- mostre comandos reais, saídas reais e números com unidade.
- use atalhos de teclado como parte da interface (`⌘K`, `↵`, `esc`).

## Não faça

- verde de fósforo, linhas de varredura, brilho em texto.
- mais de uma série colorida além do destaque, num gráfico simples.
- rótulos em caixa alta ou títulos em sans pesada; o sistema fala em mono.

## Tom de voz

Direto, técnico, seco, com humor mínimo. Frases curtas, verbos no infinitivo nos botões, números em vez de adjetivos. Exemplos de CTA: "Começar grátis", "Ler a documentação", "Instalar em 1 minuto". Mensagens de estado no estilo de saída de terminal: "pronto", "3 de 3 testes passaram".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="console" data-mw-mode="dark" data-mw-material="cell" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Azeret+Mono:wght@400;600&family=Geist:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=console&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=console&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- Vesper, de Rauno Freiberg (github.com/raunofreiberg/vesper) (licença MIT). Usado: matizes da paleta escura: fundos, cinzas, pêssego, menta e vermelho

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
