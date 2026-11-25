# Runway (`runway`)

> Preto de cinema, uma sans geométrica só e cinzas frios. A imagem enquadrada como fotograma, com grão de filme, faz o papel da interface.

**Estilo de marca.** Este sistema recria o visual da marca Runway como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Runway) |
| Família | Cinematográfico |
| Tags | escuro, sans, cinema, monocromático, fotografia |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Cinematográfico |
| Destaque nos títulos | Sem destaque |
| Fontes | DM Sans (display; pesos 400, 600) |

## Caráter

Runway. Preto de cinema, uma sans geométrica só para tudo, cinzas frios e nenhuma cor de interface; a imagem é a interface, enquadrada como fotograma, com grão de filme.

- **Palavras-chave:** cinematográfico, silencioso, editorial
- **Parece com:** abertura de filme, portfólio de diretor de fotografia, revista de cinema
- **Nunca parece com:** painel de SaaS com ícones coloridos, landing com gradiente na interface, página de botões em pílula

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | Fundo da página. |
| surface | `--ds-surface` | `#1a1a1a` | o cinza-escuro dos cartões e o tom da única borda escura da marca, em selos. |
| surface-2 | `--ds-surface-2` | `#27272a` | o cinza-escuro dos cartões e o tom da única borda escura da marca, em selos. |
| text | `--ds-text` | `#ffffff` | branco, 21:1 no preto. |
| text-muted | `--ds-text-muted` | `#7d848e` | o "mid slate" frio da referência, 4,6:1 no cartão. O "cool slate" `#767d88` mede 4,19:1 no cartão e fica só no preto. |
| accent | `--ds-accent` | `#ffffff` | a interface é incolor; a ação é branca com rótulo preto. Link e foco também brancos. |
| on-accent | `--ds-on-accent` | `#000000` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#ffffff` | Links e destaque em texto. |
| focus | `--ds-focus` | `#ffffff` | Anel de foco do teclado. |
| line | `--ds-line` | `#27272a` | a borda escura, quase invisível. **line-strong `#6b7280`**: o cinza neutro da referência, 4,3:1, em campos e no botão secundário. |
| line-strong | `--ds-line-strong` | `#6b7280` | Bordas de campos e controles. |
| success | `--ds-success` | `#4ade80` | a referência não tem paleta semântica; os dois leem no preto. |
| danger | `--ds-danger` | `#f87171` | a referência não tem paleta semântica; os dois leem no preto. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#7d848e` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#ffffff` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5fb3c4` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#d9a25f` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#a7a7a7` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#ffffff` | Fundo da página. |
| surface | `--ds-surface` | `#e9ecf2` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#d0d4d4` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#000000` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#646b76` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#000000` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#ffffff` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#000000` | Links e destaque em texto. |
| focus | `--ds-focus` | `#000000` | Anel de foco do teclado. |
| line | `--ds-line` | `#c9ccd1` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6b7280` | Bordas de campos e controles. |
| success | `--ds-success` | `#15803d` | Sucesso. |
| danger | `--ds-danger` | `#dc2626` | Erro. |
| warning | `--ds-warning` | `#ba7908` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#646b76` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#000000` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#3e93a4` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#b27d39` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#878787` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | DM Sans | `clamp(2.25rem, 1.7rem + 1.8vw, 3rem)` | 400 | 1 | -0.025em | none |
| Título de seção (`headline`) | DM Sans | `clamp(1.875rem, 1.5rem + 1.2vw, 2.5rem)` | 400 | 1.05 | -0.02em | none |
| Título (`title`) | DM Sans | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 400 | 1.1 | -0.01em | none |
| Corpo (`body`) | DM Sans | `1rem` | 400 | 1.45 | -0.01em | none |
| Corpo pequeno (`body-sm`) | DM Sans | `0.8125rem` | 400 | 1.35 | -0.01em | none |
| Rótulo (`label`) | DM Sans | `0.75rem` | 600 | 1.3 | 0.04em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `8px`, lg `16px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `none`; sobreposição `none`
- **Seção:** `80px` (no celular `48px`); largura máxima `1600px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `250ms`, toque `100ms`, revelação `1100ms`, entrada `1600ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `12px 20px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 20px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `4px 8px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `14px 0` | `none` |

## Faça

- imagem de cinema como elemento principal; deixe a interface quase invisível.
- uma família só, títulos em entrelinha 1,0 com tracking negativo, rótulos em caixa alta com tracking positivo.
- cinzas frios no texto secundário, nunca cinza quente.

## Não faça

- cor decorativa na interface, gradiente de fundo, sombra, pílula, negrito 700.
- imagem de baixa qualidade; a fotografia é o design.

## Tom de voz

Frases curtas, de tom de manifesto artístico, sem exclamação e sem jargão de software. Títulos de três a seis palavras, como título de filme. Números raros e por extenso na prosa; em algarismos só em dados ("4K", "24 quadros"). Chamadas mínimas: "Assistir", "Começar", "Ver o projeto".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="runway" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=runway&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=runway&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/runwayml/DESIGN.md (licença MIT). Usado: papéis de cor (pretos, cinzas frios, branco, os cinzas claros das seções brancas), hierarquia tipográfica de uma família só, raios, espaçamento, ausência de sombra e anatomia dos componentes; o fotograma com tarjas e o grão do motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
