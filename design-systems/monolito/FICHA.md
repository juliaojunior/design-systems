# Monolito (`monolito`)

> Laje de pedra preta polida, preto e branco sem cor de marca e uma aresta de luz em cada superfície.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Minimalista |
| Tags | escuro, monocromático, grotesca, mono, técnico, claro |
| Modos | padrão escuro; alternativo claro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Cor de destaque |
| Fontes | Host Grotesk (display; pesos 400, 500, 600); Martian Mono (mono; pesos 400) |

## Caráter

Monolito. Laje de pedra preta polida. Preto e branco sem nenhuma cor de marca, superfícies com uma aresta de luz no topo, grotesca compacta e legendas numeradas em mono; precisão de ferramenta para software, dados, infraestrutura e produtos técnicos.

- **Palavras-chave:** preciso, sóbrio, técnico
- **Parece com:** ferramenta de desenvolvimento, painel de infraestrutura, manual de produto técnico, página de lançamento de API
- **Nunca parece com:** página quente ou artesanal, revista, interface colorida. Sem grade de cruzes, sem degradê de marca, sem triângulo: a identidade vem da luz na aresta e da mono

## Cores, modo escuro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#0B0B0C` | preto de pedra com uma ponta de frio; nunca `#000`. |
| surface | `--ds-surface` | `#141415` | painéis e áreas elevadas, sempre com fio `line` e a aresta acesa. |
| surface-2 | `--ds-surface-2` | `#1D1D1F` | painéis e áreas elevadas, sempre com fio `line` e a aresta acesa. |
| text | `--ds-text` | `#EDEDED` | branco frio, 16,8:1; nunca branco puro no corpo. **text-muted `#9B9B9F`**: 7,1:1. |
| text-muted | `--ds-text-muted` | `#9B9B9F` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#EDEDED` | a ação é o branco. Botão branco com rótulo preto (16,8:1); link e foco também brancos, diferenciados por sublinhado e anel. |
| on-accent | `--ds-on-accent` | `#0B0B0C` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#EDEDED` | Links e destaque em texto. |
| focus | `--ds-focus` | `#EDEDED` | Anel de foco do teclado. |
| line | `--ds-line` | `#242426` | fios e separação entre painéis. **line-strong `#6B6B70`**: borda de campo, 3,7:1. |
| line-strong | `--ds-line-strong` | `#6B6B70` | Bordas de campos e controles. |
| success | `--ds-success` | `#3DD68C` | os únicos verdes e vermelhos, só em estado (status, erro, alta, queda). |
| danger | `--ds-danger` | `#FF5A52` | os únicos verdes e vermelhos, só em estado (status, erro, alta, queda). |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#EDEDED` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#8E8E94` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#F0A33A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#47B8E0` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#E86A8A` | Gráficos: série 5. |

## Cores, modo claro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FAFAFA` | Fundo da página. |
| surface | `--ds-surface` | `#F2F2F2` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E8E8E8` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#0B0B0C` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#5C5C61` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#0B0B0C` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FAFAFA` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0B0B0C` | Links e destaque em texto. |
| focus | `--ds-focus` | `#0B0B0C` | Anel de foco do teclado. |
| line | `--ds-line` | `#E3E3E3` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#808085` | Bordas de campos e controles. |
| success | `--ds-success` | `#1E8A55` | Sucesso. |
| danger | `--ds-danger` | `#D2322B` | Erro. |
| warning | `--ds-warning` | `#c17d08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0B0B0C` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#77777C` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#B26B00` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#0E7FA8` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C2416B` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Host Grotesk | `clamp(2.75rem, 1.2rem + 6.2vw, 7rem)` | 600 | 0.95 | -0.045em | none |
| Título de seção (`headline`) | Host Grotesk | `clamp(2rem, 1.35rem + 2.6vw, 3.5rem)` | 600 | 1.02 | -0.035em | none |
| Título (`title`) | Host Grotesk | `clamp(1.125rem, 1.05rem + 0.35vw, 1.3125rem)` | 500 | 1.3 | -0.015em | none |
| Corpo (`body`) | Host Grotesk | `clamp(1rem, 0.97rem + 0.15vw, 1.0625rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Host Grotesk | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Martian Mono | `0.75rem` | 400 | 1.4 | 0.04em | uppercase |
| Mono (`mono`) | Martian Mono | `0.8125rem` | 400 | 1.55 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `4px`, md `6px`, lg `10px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `inset 0 1px 0 rgb(var(--ds-text-rgb) / .09), 0 16px 40px -14px rgb(0 0 0 / .5)`; sobreposição `0 0 0 1px var(--ds-line), 0 30px 80px -20px rgb(0 0 0 / .55)`
- **Seção:** `128px` (no celular `72px`); largura máxima `1200px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.83,0,.17,1)`
- **Durações:** hover `150ms`, toque `100ms`, revelação `600ms`, entrada `800ms`, escalonamento `35ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `12px 20px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-md)` | `11px 19px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `24px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `11px 14px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `3px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .86)` | `var(--ds-text)` | - | `14px 0` | `1px solid var(--ds-line)` |

## Faça

- preto, branco, cinza; deixe a aresta acesa fazer a profundidade.
- numere as seções e mostre dados reais, comandos reais, números reais.
- guarde cor para estado e para a terceira série em diante.

## Não faça

- gradiente colorido, brilho neon, vidro claro, sombras coloridas.
- grade de cruzes no fundo, triângulos ou qualquer emblema de marca conhecida.
- texto em branco puro no corpo; cinza abaixo de `#9B9B9F` para texto.

## Tom de voz

Técnica e econômica. Verbos no imperativo, números e unidades, nenhuma promessa vaga. CTAs: "Começar agora", "Ler a documentação", "Testar por 14 dias".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="monolito" data-mw-mode="dark" data-mw-material="flat" data-mw-em="accent">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400;500;600&family=Martian+Mono:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=monolito&mode=dark` (guia de estilo) e `design-systems/_specimen/index.html?ds=monolito&mode=dark` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
