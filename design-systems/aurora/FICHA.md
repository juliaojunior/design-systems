# Aurora (`aurora`)

> Cortinas de aurora atrás de vidro líquido, num céu quase preto. Inteligência que brilha sem ofuscar.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Neon |
| Tags | ia, gradiente, vidro, escuro, violeta |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Vidro líquido: desfoque, brilho no topo e borda que dobra a luz |
| Movimento | Cinematográfico |
| Destaque nos títulos | Degradê |
| Fontes | Urbanist (display; pesos 400, 600) |

## Caráter

Aurora. Cortinas de aurora em violeta, ciano e verde atrás de painéis de vidro líquido, sobre um céu quase preto. Para produtos de inteligência artificial, apps criativos, lançamentos digitais e eventos de tecnologia.

- **Palavras-chave:** luminoso, fluido, preciso
- **Parece com:** app de IA bem feito, keynote de lançamento noturno, planetário moderno
- **Nunca parece com:** roxo chapado de template, synthwave, cyberpunk, gradiente arco-íris em tela cheia

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#05060F` | céu polar, preto com azul. É o que faz a aurora brilhar sem precisar de saturação máxima. |
| surface | `--ds-surface` | `rgb(20 22 46 / .72)` | o vidro. Sobre o fundo liso compõem `#101225` e `#1A1C37`; sobre a aurora, a tinta de 0,72 garante os pisos medidos abaixo. |
| surface-2 | `--ds-surface-2` | `rgb(32 34 66 / .78)` | o vidro. Sobre o fundo liso compõem `#101225` e `#1A1C37`; sobre a aurora, a tinta de 0,72 garante os pisos medidos abaixo. |
| text | `--ds-text` | `#E8EAFF` | branco lunar; 17,0:1 no fundo e, no pior caso, 10,2:1 num painel sobre o pico da aurora. |
| text-muted | `--ds-text-muted` | `#A6ABD8` | 9,1:1 no fundo e 5,5:1 no pior caso sobre vidro. Nunca sobre a aurora sem vidro. |
| accent | `--ds-accent` | `#6D4DF5` | violeta de ação, escuro o bastante para rótulo branco (5,2:1). Como texto vira **accent-text `#A994FF`** (8,1:1 no fundo, 4,8:1 no pior caso sobre vidro). |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#A994FF` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3FDCF2` | ciano, 12,3:1. |
| line | `--ds-line` | `rgb(232 234 255 / .12)` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6E73A8` | Bordas de campos e controles. |
| success | `--ds-success` | `#55E39A` | Sucesso. |
| danger | `--ds-danger` | `#FF6B8A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#A994FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#3FDCF2` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#F47BBF` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#55E39A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#F9C25C` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Urbanist | `clamp(2.75rem, 1.4rem + 5.4vw, 6rem)` | 600 | 1 | -0.035em | none |
| Título de seção (`headline`) | Urbanist | `clamp(2rem, 1.3rem + 2.7vw, 3.5rem)` | 600 | 1.06 | -0.025em | none |
| Título (`title`) | Urbanist | `clamp(1.125rem, 1rem + 0.5vw, 1.375rem)` | 600 | 1.3 | -0.01em | none |
| Corpo (`body`) | Urbanist | `clamp(1.0625rem, 1rem + 0.25vw, 1.1875rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Urbanist | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Urbanist | `0.75rem` | 600 | 1.3 | 0.16em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `12px`, md `20px`, lg `28px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `inset 0 1px 0 rgb(var(--ds-on-accent-rgb) / .18), 0 30px 80px -20px rgb(0 0 0 / .65), 0 0 60px -10px rgb(var(--ds-accent-rgb) / .35)`; sobreposição `inset 0 1px 0 rgb(var(--ds-on-accent-rgb) / .18), 0 40px 120px -20px rgb(0 0 0 / .75)`
- **Seção:** `136px` (no celular `76px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `260ms`, toque `100ms`, revelação `900ms`, entrada `1250ms`, escalonamento `80ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | `inset 0 1px 0 rgb(var(--ds-on-accent-rgb) / .22), 0 12px 40px -10px rgb(var(--ds-accent-rgb) / .75)` |
| Botão secundário | `rgb(var(--ds-text-rgb) / .06)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 26px` | `1px solid rgb(var(--ds-text-rgb) / .22)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `28px` | `1px solid rgb(var(--ds-text-rgb) / .14)` |
| Campo | `rgb(var(--ds-background-rgb) / .6)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `5px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .62)` | `var(--ds-text)` | - | `16px 0` | `1px solid rgb(var(--ds-text-rgb) / .10)` |

## Faça

- deixe a aurora atrás do vidro e longe do texto sem vidro.
- use um painel com refração real por página, no máximo.
- mantenha o violeta chapado só no botão principal.

## Não faça

- aurora em tela cheia atrás de parágrafos, gradiente arco-íris, néon rosa.
- vidro sobre fundo liso (não lê como vidro); sempre há luz atrás.
- texto secundário ou link sobre a aurora sem vidro.

## Tom de voz

Inspiradora e clara, com uma imagem de luz por título, no máximo. Frases que dizem o resultado, não a tecnologia. Exemplos de CTA: "Experimentar grátis", "Criar minha primeira imagem", "Entrar na lista de espera".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="aurora" data-mw-mode="dark" data-mw-material="liquid-glass" data-mw-em="gradient">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Urbanist:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=aurora&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=aurora&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
