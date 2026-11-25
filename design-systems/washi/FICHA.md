# Washi (`washi`)

> Papel japonês feito à mão, uma tinta índigo, muito vazio e um carimbo vermelho.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Minimalista |
| Tags | mincho, papel, índigo, vazio, calmo, claro |
| Modos | padrão claro; não tem modo alternativo |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Cor de destaque |
| Fontes | Shippori Mincho (display; pesos 500, 600); Zen Kaku Gothic New (body; pesos 400, 500) |

## Caráter

Washi. Papel japonês feito à mão, uma tinta índigo e muito vazio. Serifa mincho nos títulos, nenhuma sombra dura e um carimbo vermelho como única marca quente; para bem-estar, cerâmica, chá, arquitetura de interiores e métodos que pedem calma.

- **Palavras-chave:** sereno, artesanal, contido
- **Parece com:** catálogo de ceramista, casa de chá, estúdio de arquitetura de interiores, livro de receitas japonês
- **Nunca parece com:** página de oferta com urgência, revista pop, painel escuro

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F5F1E6` | papel cru (*kinari*), mais quente que o papel-jornal e mais claro que o kraft. |
| surface | `--ds-surface` | `#EDE8DB` | folhas sobrepostas, um tom abaixo do fundo; sem borda e sem sombra. |
| surface-2 | `--ds-surface-2` | `#E3DCCC` | folhas sobrepostas, um tom abaixo do fundo; sem borda e sem sombra. |
| text | `--ds-text` | `#1F1E1C` | tinta *sumi*, 14,8:1. **text-muted `#5A5650`**: 6,5:1. |
| text-muted | `--ds-text-muted` | `#5A5650` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#1E3A5F` | índigo de tingimento (*aizome*). Botão com rótulo cor de papel (10,2:1), link e palavra em destaque na mesma cor. |
| on-accent | `--ds-on-accent` | `#F5F1E6` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#1E3A5F` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2F5D8C` | índigo mais claro, 6,1:1, para não se confundir com o botão. |
| line | `--ds-line` | `#DDD6C6` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#807868` | Bordas de campos e controles. |
| success | `--ds-success` | `#4E6B2E` | Sucesso. |
| danger | `--ds-danger` | `#B23A30` | Erro. |
| warning | `--ds-warning` | `#b87708` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#2B4C7E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#B5452F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5F7232` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#A86A1E` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#6E5A8E` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Shippori Mincho | `clamp(2.5rem, 1.4rem + 4.6vw, 5.5rem)` | 500 | 1.12 | 0.01em | none |
| Título de seção (`headline`) | Shippori Mincho | `clamp(1.875rem, 1.35rem + 2vw, 3rem)` | 500 | 1.25 | 0.02em | none |
| Título (`title`) | Shippori Mincho | `clamp(1.1875rem, 1.08rem + 0.45vw, 1.4375rem)` | 600 | 1.45 | 0.02em | none |
| Corpo (`body`) | Zen Kaku Gothic New | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 400 | 1.85 | 0.02em | none |
| Corpo pequeno (`body-sm`) | Zen Kaku Gothic New | `0.875rem` | 400 | 1.7 | 0.02em | none |
| Rótulo (`label`) | Zen Kaku Gothic New | `0.75rem` | 500 | 1.4 | 0.2em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `2px`, lg `4px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 0 var(--ds-line), 0 16px 36px -22px rgb(var(--ds-text-rgb) / .18)`; sobreposição `0 28px 70px -26px rgb(var(--ds-text-rgb) / .26)`
- **Seção:** `144px` (no celular `80px`); largura máxima `1120px`; margem lateral `clamp(20px, 6vw, 88px)`; vão entre cartões `32px`
- **Curvas:** saída `cubic-bezier(.25,1,.5,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `260ms`, toque `100ms`, revelação `1000ms`, entrada `1250ms`, escalonamento `100ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `14px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 27px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `36px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `13px 15px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `4px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `20px 0` | `1px solid var(--ds-line)` |

## Faça

- deixe o vazio trabalhar; menos elementos, mais espaço.
- use o índigo para agir e o vermelho só no carimbo.
- mostre materiais naturais com luz de dia.

## Não faça

- sombra dura, gradiente, brilho, cantos muito arredondados.
- caracteres japoneses decorativos sem sentido, flores de cerejeira, leques e outros clichês.
- mais de um carimbo por tela; vermelho em botão.

## Tom de voz

Serena e breve. Frases curtas, verbos simples, nada de urgência. CTAs: "Reservar meu lugar", "Conhecer o método", "Começar com calma".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="washi" data-mw-mode="light" data-mw-material="paper" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;600&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=washi&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=washi&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
