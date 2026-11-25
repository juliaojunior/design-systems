# HashiCorp (`hashicorp`)

> Preto absoluto, cartões carvão com fio translúcido e botões brancos de 8 px. Títulos 700 apertados e uma cor de produto, violeta por padrão, que identifica cada seção.

**Estilo de marca.** Este sistema recria o visual da marca HashiCorp como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (HashiCorp) |
| Família | Produto escuro |
| Tags | sans, escuro, corporativo, infraestrutura, violeta |
| Modos | padrão escuro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Calmo |
| Destaque nos títulos | Sem destaque |
| Fontes | Plus Jakarta Sans (body; pesos 500, 600, 700) |

## Caráter

HashiCorp. Infraestrutura corporativa em preto absoluto. Cartões cinza-carvão com fio translúcido, botões brancos de 8 px, títulos 700 apertados com corpo 500 bem arejado e uma cor de identidade de produto (violeta por padrão) que diz de que produto a seção fala.

- **Palavras-chave:** técnico, sóbrio, multiproduto
- **Parece com:** plataforma de nuvem, ferramenta de automação de infraestrutura, suíte de segurança corporativa
- **Nunca parece com:** 

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#000000` | o chão de hero, corpo, preços e rodapé; a marca não tem página de marketing clara. **surface `#15181E`** e **surface-2 `#1F232B`**: um e dois degraus acima, para cartões e destaque. |
| surface | `--ds-surface` | `#15181E` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#1F232B` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#FFFFFF` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B2B6BD` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#7B42BC` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#9C65E1` | o violeta como texto mede só 3,35:1 no preto, então clareou até 5,36:1 no fundo e 4,54:1 no cartão. |
| focus | `--ds-focus` | `#2B89FF` | o azul de link da referência, 6,1:1. |
| line | `--ds-line` | `rgb(178 182 189 / .14)` | o fio translúcido de cartões e divisores. |
| line-strong | `--ds-line-strong` | `#656A76` | Bordas de campos e controles. |
| success | `--ds-success` | `#00CA8E` | Sucesso. |
| danger | `--ds-danger` | `#E62B1E` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#7F47C1` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#2B89FF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#B2B6BD` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#14C6CB` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FFCF25` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Plus Jakarta Sans | `clamp(2.5rem, 1.1rem + 5.4vw, 5rem)` | 700 | 1.17 | -0.031em | none |
| Título de seção (`headline`) | Plus Jakarta Sans | `clamp(2.125rem, 1.45rem + 2.6vw, 3.5rem)` | 700 | 1.18 | -0.029em | none |
| Título (`title`) | Plus Jakarta Sans | `clamp(1.25rem, 1.15rem + 0.4vw, 1.375rem)` | 600 | 1.18 | -0.018em | none |
| Corpo (`body`) | Plus Jakarta Sans | `1rem` | 500 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Plus Jakarta Sans | `0.875rem` | 500 | 1.71 | normal | none |
| Rótulo (`label`) | Plus Jakarta Sans | `0.75rem` | 600 | 1.23 | 0.05em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `6px`, md `8px`, lg `12px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 0 0 1px #3B3D45`; sobreposição `0 0 0 1px #3B3D45, 0 24px 64px -20px rgb(var(--ds-background-rgb) / .9)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(24px, 4vw, 48px)`; vão entre cartões `32px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `800ms`, entrada `1100ms`, escalonamento `70ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-text)` | `var(--ds-background)` | `var(--ds-radius-md)` | `10px 18px` | - |
| Botão secundário | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 18px` | - |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `10px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface)` | `var(--ds-text-muted)` | `var(--ds-radius-pill)` | `4px 10px` | `1px solid var(--ds-line)` |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- preto e carvão como as duas superfícies; toda faixa é uma ou outra.
- um rótulo de seção em caixa alta acima de cada título.
- uma cor de produto por página, aplicada à pílula, ao botão de produto e à vitrine.

## Não faça

- duas cores de produto na mesma dobra, ou uma cor de produto numa página que não é daquele produto.
- página clara, sombra em fundo escuro, cinza fora de `#B2B6BD` e `#656A76`, botão de canto reto.

## Tom de voz

Sóbrio e corporativo, sem frieza: frases médias e completas, terceira pessoa ou imperativo, vocabulário de operação ("provisione", "proteja", "padronize"). Explica o problema antes da solução. Números em algarismos, com unidade ("3 nuvens", "99,95 % de disponibilidade", "em minutos"). CTAs: "Criar conta", "Falar com vendas", "Ver a documentação".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="hashicorp" data-mw-mode="dark" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=hashicorp&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=hashicorp&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/hashicorp/DESIGN.md (licença MIT). Usado: papéis de cor, paleta de identidade por produto, hierarquia tipográfica, raios, espaçamento, elevação por superfície e anatomia dos componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
