# Expo (`expo`)

> Branco com um céu azul frio atrás do hero, tinta quase preta e botão preto de 8 px. Inter 600 contida e o produto numa moldura de aparelho.

**Estilo de marca.** Este sistema recria o visual da marca Expo como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Expo) |
| Família | Tecnologia |
| Tags | sans, claro, monocromático, desenvolvedor, aparelho |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Inter (body; pesos 400, 500, 600); JetBrains Mono (mono; pesos 400) |

## Caráter

Expo. Plataforma de desenvolvimento que fala baixo. Tela branca, um céu azul frio só atrás do hero, tinta #171717, o preto puro como única cor de ação em botões de 8 px, links azuis e o produto mostrado dentro de uma moldura de aparelho.

- **Palavras-chave:** contido, técnico, confiável
- **Parece com:** plataforma de apps, ferramenta de build, SDK com bom marketing
- **Nunca parece com:** 

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | Fundo da página. |
| surface | `--ds-surface` | `#FAFAFA` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#F0F0F3` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#171717` | display e corpo, 17,9:1 no branco. **text-muted `#60646C`**: o cinza frio do corpo corrido, 5,9:1 no branco e 4,7:1 no azul mais claro do céu, que é onde o texto do hero fica. |
| text-muted | `--ds-text-muted` | `#60646C` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#000000` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0D74CE` | o azul de link da referência, 4,77:1 no branco. É a única cor viva em texto. |
| focus | `--ds-focus` | `#0D74CE` | Anel de foco do teclado. |
| line | `--ds-line` | `#F0F0F3` | divisores. Cartões e botão secundário usam o fio mais firme `#DCDEE0` da referência. **line-strong `#949494`**: borda de campo; o `#999999` da referência media 2,85:1 e escureceu um passo até 3,03:1. |
| line-strong | `--ds-line-strong` | `#949494` | Bordas de campos e controles. |
| success | `--ds-success` | `#16A34A` | Sucesso. |
| danger | `--ds-danger` | `#D57A7C` | Erro. |
| warning | `--ds-warning` | `#c98208` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0D74CE` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#8145B5` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#16A34A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#AB6400` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#60646C` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Inter | `clamp(2.25rem, 1.35rem + 3.6vw, 4rem)` | 600 | 1.05 | -0.03em | none |
| Título de seção (`headline`) | Inter | `clamp(1.75rem, 1.4rem + 1.4vw, 2.25rem)` | 600 | 1.15 | -0.03em | none |
| Título (`title`) | Inter | `1.125rem` | 600 | 1.4 | normal | none |
| Corpo (`body`) | Inter | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Inter | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Inter | `0.6875rem` | 600 | 1.4 | 0.08em | uppercase |
| Mono (`mono`) | JetBrains Mono | `0.8125rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 4px 12px rgb(var(--ds-accent-rgb) / .04)`; sobreposição `0 16px 40px -12px rgb(var(--ds-accent-rgb) / .16)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `10px 18px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `9px 17px` | `1px solid #DCDEE0` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid #DCDEE0` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- um botão preto por bloco; o resto é texto, fio e espaço.
- mostre o produto do usuário dentro da moldura de aparelho, em vez de ilustração.
- código e números técnicos sempre em JetBrains Mono.

## Não faça

- uma cor de marca saturada em botão; o azul fica só no link.
- botão em pílula, display abaixo de 600 ou o céu azul fora do hero.

## Tom de voz

Tom de engenharia confiante: frases curtas, voz ativa, segunda pessoa. Promete o que o produto faz em verbos concretos ("crie", "publique", "atualize"), sem adjetivo de venda. Números em algarismos e unidades técnicas por extenso quando ajudam ("3 plataformas", "em 5 minutos", "atualização em segundos"). CTAs de duas ou três palavras: "Começar agora", "Ler a documentação".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="expo" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=expo&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=expo&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/expo/DESIGN.md (licença MIT). Usado: papéis de cor, hierarquia tipográfica, raios, espaçamento, elevação, anatomia dos componentes, o céu do hero e a moldura de aparelho

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
