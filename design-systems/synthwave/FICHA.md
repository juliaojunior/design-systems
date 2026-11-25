# Synthwave (`synthwave`)

> Sol listrado, grade até o horizonte e letras cromadas. Nostalgia dos anos 80 com energia de pista.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Neon |
| Tags | retrô, anos 80, neon, rosa, escuro |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Degradê |
| Fontes | Orbitron (display; pesos 800); Exo 2 (body; pesos 400, 600; itálico) |

## Caráter

Synthwave. Pôr do sol retrofuturista dos anos 80, sol listrado, grade em perspectiva até o horizonte e letras cromadas. Para festas, música, games, eventos, cursos criativos e lançamentos que querem nostalgia com energia.

- **Palavras-chave:** elétrico, nostálgico, festivo
- **Parece com:** pôster de festa retrô, abertura de fliperama, capa de disco de música eletrônica
- **Nunca parece com:** cyberpunk com chuva e alerta amarelo, painel de IA com vidro, terminal

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#130426` | céu violeta quase preto, o fim do crepúsculo. |
| surface | `--ds-surface` | `#1D0A3A` | painéis e linhas de tabela, com fio `line` `#3B1D66`. |
| surface-2 | `--ds-surface-2` | `#28104C` | painéis e linhas de tabela, com fio `line` `#3B1D66`. |
| text | `--ds-text` | `#F7EAFF` | branco lilás, 16,9:1 no fundo e 14,3:1 na surface-2. |
| text-muted | `--ds-text-muted` | `#C9AEE6` | lavanda, 10,0:1 no fundo e 8,4:1 na surface-2. |
| accent | `--ds-accent` | `#FF2E97` | rosa elétrico. Botão com rótulo escuro `#130426` (5,7:1; o branco mediria 3,3:1 e não passa). Como texto clareia para **accent-text `#FF5CAD`** (6,9:1). |
| on-accent | `--ds-on-accent` | `#130426` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FF5CAD` | Links e destaque em texto. |
| focus | `--ds-focus` | `#22E6FF` | ciano de neon, 12,9:1; também é a cor da grade e do botão secundário. |
| line | `--ds-line` | `#3B1D66` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#8C63C6` | Bordas de campos e controles. |
| success | `--ds-success` | `#4DF5B8` | Sucesso. |
| danger | `--ds-danger` | `#FF5A5A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FF4FA8` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#22E6FF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#FFD84A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FF8A3D` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#B88CFF` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Orbitron | `clamp(2.25rem, 1.1rem + 4.6vw, 5rem)` | 800 | 1.04 | 0.01em | uppercase |
| Título de seção (`headline`) | Orbitron | `clamp(1.625rem, 1.15rem + 1.9vw, 2.75rem)` | 800 | 1.1 | 0.01em | uppercase |
| Título (`title`) | Exo 2 | `clamp(1.25rem, 1.1rem + 0.6vw, 1.625rem)` | 600 | 1.2 | 0em | none |
| Corpo (`body`) | Exo 2 | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Exo 2 | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Exo 2 | `0.75rem` | 600 | 1.3 | 0.24em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `10px`, lg `16px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px var(--ds-line-strong), 0 0 32px -4px rgb(var(--ds-accent-rgb) / .35)`; sobreposição `0 0 0 1px var(--ds-line-strong), 0 40px 100px -20px rgb(0 0 0 / .8)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `850ms`, entrada `1200ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 30px` | `inset 0 0 0 1px rgb(255 255 255 / .25), 0 0 24px rgb(var(--ds-accent-rgb) / .55)` |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 28px` | `1.5px solid var(--ds-focus)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-accent-text)` | `var(--ds-radius-pill)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .88)` | `var(--ds-text)` | - | `16px 0` | `1px solid var(--ds-line)` |

## Faça

- um sol e uma grade por página, no hero ou na faixa final.
- cromado só em display e headline; texto corrido é liso.
- use o rosa no botão, no destaque e na primeira série.

## Não faça

- chuva, alerta amarelo, glitch, linhas de varredura.
- rótulo branco sobre o rosa (3,3:1).
- Orbitron em parágrafo ou abaixo de 20 px.

## Tom de voz

Animada, direta, com uma piscadela retrô. Frases curtas, verbos de ação, uma exclamação por página no máximo. Exemplos de CTA: "Garantir meu ingresso", "Entrar na pista", "Ouvir agora".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="synthwave" data-mw-mode="dark" data-mw-material="flat" data-mw-em="gradient">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Orbitron:wght@800&family=Exo+2:ital,wght@0,400;0,600;1,600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=synthwave&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=synthwave&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
