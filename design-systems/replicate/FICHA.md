# Replicate (`replicate`)

> Creme de caderno, grotesca pesada em tamanho enorme e laranja quente como carimbo nas pílulas de ação. Uma malha de luz laranja no hero e código em poços escuros.

**Estilo de marca.** Este sistema recria o visual da marca Replicate como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Replicate) |
| Família | Tecnologia |
| Tags | creme, sans, laranja, pílula, desenvolvedor |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Bricolage Grotesque (display; pesos 700); Geist (body; pesos 400, 600); JetBrains Mono (mono; pesos 400) |

## Caráter

Replicate. Creme de caderno de laboratório, grotesca pesada e apertada em tamanho enorme, laranja quente como carimbo e tudo o que é interativo em pílula; poços de código escuros e uma malha de luz laranja no hero.

- **Palavras-chave:** editorial, artesanal, preciso
- **Parece com:** zine de arte com API, caderno de pesquisador, catálogo de modelos bem impresso
- **Nunca parece com:** painel cinza corporativo, landing escura com neon, site de botões quadrados

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#f9f7f3` | o creme da página, nunca branco puro. |
| surface | `--ds-surface` | `#ffffff` | o branco aparece só em cartões de modelo, campos e planos de preço. **surface-2 `#f3f0e8`**: o osso dos grupos de cartões e da faixa "como funciona". |
| surface-2 | `--ds-surface-2` | `#f3f0e8` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#202020` | tinta mais quente que o preto, 15,2:1 no creme. **text-muted `#646464`**: o cinza de apoio da referência, 5,5:1. |
| text-muted | `--ds-text-muted` | `#646464` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#e62602` | o laranja `#ea2804` mede 4,37:1 com o rótulo branco; desceu o menor passo (ΔE 1,0, invisível a olho) até 4,52:1. Botão principal, faixa final e a barra corrente do gráfico. |
| on-accent | `--ds-on-accent` | `#ffffff` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#de2401` | o laranja como link e marcador, mais um passo abaixo (ΔE 2,8) para 4,5:1 no creme; o link da marca é laranja de propósito. |
| focus | `--ds-focus` | `#3b82f6` | o azul do anel de foco da referência, sólido (3,4:1 no creme). |
| line | `--ds-line` | `rgb(32 32 32 / .12)` | o fio translúcido da referência. **line-strong `#8d8d8d`**: o cinza "ash", 3,1:1, em bordas de campo; o contorno do botão secundário segue em tinta `#202020`, como na referência. |
| line-strong | `--ds-line-strong` | `#8d8d8d` | Bordas de campos e controles. |
| success | `--ds-success` | `#2b9a66` | Sucesso. |
| danger | `--ds-danger` | `#c01f00` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#202020` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#e62602` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#2b9a66` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3b82f6` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8d8d8d` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Bricolage Grotesque | `clamp(3rem, 0.9rem + 6.6vw, 8rem)` | 700 | 1 | -0.03em | none |
| Título de seção (`headline`) | Bricolage Grotesque | `clamp(2.25rem, 1.3rem + 3vw, 4.5rem)` | 700 | 1 | -0.025em | none |
| Título (`title`) | Geist | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 600 | 1.33 | -0.015em | none |
| Corpo (`body`) | Geist | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Geist | `0.875rem` | 400 | 1.43 | normal | none |
| Rótulo (`label`) | Geist | `0.875rem` | 600 | 1.43 | -0.02em | none |
| Mono (`mono`) | JetBrains Mono | `0.875rem` | 400 | 1.43 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `10px`, lg `16px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 8px 24px rgb(var(--ds-text-rgb) / .08)`; sobreposição `0 24px 64px rgb(var(--ds-text-rgb) / .18)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `12px 24px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `11px 23px` | `1px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 20px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 10px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `8px 0` | `1px solid var(--ds-line)` |

## Faça

- creme como página; branco só em cartões, campos e planos.
- laranja em três papéis apenas: botão principal, hero e link.
- títulos enormes em entrelinha 1,0 e tracking negativo; pílula em tudo o que se toca.
- código sempre em poço escuro, nunca em caixa cinza-clara.

## Não faça

- segunda cor de marca, laranja em texto corrido ou superfície grande fora do hero, sombra no creme.
- abrir a entrelinha do display acima de 1,0 nem engrossar o corpo para 500.

## Tom de voz

Frases curtas e diretas, com humor seco de desenvolvedor, sem exclamação. Verbo no começo dos títulos ("Teste", "Publique", "Compare"). Números em algarismos com unidade ("R$ 0,0023 por segundo", "2 min"), nomes de modelo e comandos em mono. Chamadas curtas: "Experimentar um modelo", "Ler a documentação", "Ver preços".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="replicate" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700&family=Geist:wght@400;600&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=replicate&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=replicate&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/replicate/DESIGN.md (licença MIT). Usado: papéis de cor (creme, osso, branco, tinta, laranja, verde, azul de foco e cinzas), hierarquia tipográfica (grotesca pesada de display, sans de interface e mono), raios, espaçamento, elevação e anatomia dos componentes; a malha de luz laranja do hero no motivo

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
