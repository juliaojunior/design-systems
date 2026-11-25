# Cofre (`cofre`)

> Banco digital escuro e calmo, sinal menta para a ação, números em mono larga. Confiança sem frieza.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Finanças |
| Tags | banco, escuro, menta, números, confiança |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Geologica (display; pesos 400, 600); Martian Mono (mono; pesos 400, 500) |

## Caráter

Cofre. Banco digital escuro, calmo como uma porta de cofre. Azul-noite profundo, um sinal menta para a ação e números em mono larga, para fintechs, carteiras, investimentos e qualquer produto que lida com o dinheiro dos outros.

- **Palavras-chave:** seguro, sóbrio, preciso
- **Parece com:** app de banco digital, carteira de investimentos, cartão de crédito premium, plataforma de pagamentos
- **Nunca parece com:** cassino, cripto com neon, painel de corretora cheio de piscas, banco tradicional de mármore

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0B1426` | azul-noite. Nunca preto puro: o azul é o que dá a sensação de cofre e não de vazio. |
| surface | `--ds-surface` | `#111D33` | cartões, painéis e o extrato, sempre com fio de 1 px em `line`. |
| surface-2 | `--ds-surface-2` | `#1A2944` | cartões, painéis e o extrato, sempre com fio de 1 px em `line`. |
| text | `--ds-text` | `#F2F5FA` | 16,8:1 no fundo. **text-muted `#A2AEC2`**: datas, descrições de lançamento, 8,2:1. |
| text-muted | `--ds-text-muted` | `#A2AEC2` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#3BE8B0` | menta. Botão principal com rótulo verde-escuro `#04261B` (10,3:1), valores positivos, o fio do cartão ativo. Um elemento menta preenchido por tela. |
| on-accent | `--ds-on-accent` | `#04261B` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#3BE8B0` | Links e destaque em texto. |
| focus | `--ds-focus` | `#9AAEFF` | pervinca, para o anel não se confundir com o botão menta. |
| line | `--ds-line` | `#22314C` | fios de painel e bordas de campo (3,9:1). |
| line-strong | `--ds-line-strong` | `#64748F` | fios de painel e bordas de campo (3,9:1). |
| success | `--ds-success` | `#3BE8B0` | Sucesso. |
| danger | `--ds-danger` | `#FF7F8A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#3BE8B0` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#8B9FFF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#F2B84B` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#FF7F8A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#4CC6F0` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F4F6FA` | Fundo da página. |
| surface | `--ds-surface` | `#FFFFFF` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E8EDF5` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0B1426` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#4A5770` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#3BE8B0` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#0B1426` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#08795A` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3B55D9` | Anel de foco do teclado. |
| line | `--ds-line` | `#DCE2EC` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7C889E` | Bordas de campos e controles. |
| success | `--ds-success` | `#08795A` | Sucesso. |
| danger | `--ds-danger` | `#C42F45` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#08795A` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#3B55D9` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#9A6200` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#C42F45` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#0E6E9A` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Geologica | `clamp(2.5rem, 1.3rem + 4.8vw, 5.25rem)` | 600 | 1 | -0.035em | none |
| Título de seção (`headline`) | Geologica | `clamp(1.9rem, 1.25rem + 2.4vw, 3.25rem)` | 600 | 1.06 | -0.025em | none |
| Título (`title`) | Geologica | `clamp(1.15rem, 1.02rem + 0.55vw, 1.4rem)` | 600 | 1.25 | -0.01em | none |
| Corpo (`body`) | Geologica | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Geologica | `0.9rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Martian Mono | `0.6875rem` | 500 | 1.4 | 0.08em | uppercase |
| Mono (`mono`) | Martian Mono | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `16px`, lg `24px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 30px 80px -20px rgb(0 0 0 / .55)`; sobreposição `0 40px 100px -20px rgb(0 0 0 / .7)`
- **Seção:** `120px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `20px`
- **Curvas:** saída `cubic-bezier(.2,.8,.2,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `650ms`, entrada `950ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `14px 26px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `13px 24px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .86)` | `var(--ds-text)` | - | `16px 0` | `1px solid var(--ds-line)` |

## Faça

- mostre números reais e completos, com sinal e unidade.
- mantenha a menta rara: ação, entrada de dinheiro, cartão ativo.
- masque dados sensíveis com pontos e revele no clique.

## Não faça

- verde e vermelho sem sinal e sem seta.
- neon, brilho pulsante, moedas voando, gráfico de foguete.
- dois botões menta preenchidos na mesma tela.

## Tom de voz

Direta, segura, sem jargão financeiro desnecessário. Números concretos. CTAs: "Abrir minha conta", "Simular rendimento", "Pedir o cartão".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="cofre" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Geologica:wght@400;600&family=Martian+Mono:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=cofre&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=cofre&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
