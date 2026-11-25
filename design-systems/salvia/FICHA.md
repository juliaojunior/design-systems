# Sálvia (`salvia`)

> Verde-sálvia, linho cru e janelas em arco. Bem-estar que fala baixo.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Bem-estar |
| Tags | verde, claro, linho, calma, natural |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Itálico |
| Fontes | Lora (display; pesos 500; itálico); Figtree (body; pesos 400, 600) |

## Caráter

Sálvia. Verde-sálvia sobre linho cru, ritmo de respiração. Bem-estar sem pressa para terapias, ioga, nutrição, retiros, cosmética natural e saúde integrativa.

- **Palavras-chave:** acolhedor, natural, pausado
- **Parece com:** estúdio de ioga em casa antiga, marca de chá de ervas, retiro na serra
- **Nunca parece com:** academia, hospital, loja de suplemento com letras gritando

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F3F0E8` | linho cru. O tom levemente esverdeado já prepara o olho para a sálvia. |
| surface | `--ds-surface` | `#FAF8F2` | algodão claro para cartões. **surface-2 `#E8E4D8`**: linho mais denso, para badges e faixas alternadas. |
| surface-2 | `--ds-surface-2` | `#E8E4D8` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#29332B` | verde-carvão, 11,5:1. Preto nunca. |
| text-muted | `--ds-text-muted` | `#58625A` | 5,6:1 no fundo e 6,0:1 nos cartões. |
| accent | `--ds-accent` | `#5D7150` | sálvia madura, a cor da ação. Rótulo em algodão `#FAF8F2` (5,0:1). Como texto, `accent-text #4E6143` (5,9:1). |
| on-accent | `--ds-on-accent` | `#FAF8F2` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#4E6143` | Links e destaque em texto. |
| focus | `--ds-focus` | `#3E6A78` | azul de lago, 5,2:1, para o anel de foco se separar do botão verde. |
| line | `--ds-line` | `#DDD8CA` | costuras de linho. **line-strong `#7A8072`**: borda de campos, 3,6:1. |
| line-strong | `--ds-line-strong` | `#7A8072` | Bordas de campos e controles. |
| success | `--ds-success` | `#4F7A4A` | Sucesso. |
| danger | `--ds-danger` | `#B04A3A` | Erro. |
| warning | `--ds-warning` | `#bf7c08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#6F8461` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#AE6A51` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#977835` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#5B8199` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#8A6A85` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#161C17` | Fundo da página. |
| surface | `--ds-surface` | `#1E2620` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#27302A` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#EAE6DA` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#A9B0A2` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#A9BE95` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#161C17` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#B7C9A3` | Links e destaque em texto. |
| focus | `--ds-focus` | `#C9D8B5` | Anel de foco do teclado. |
| line | `--ds-line` | `#2F3A32` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6A7768` | Bordas de campos e controles. |
| success | `--ds-success` | `#9CC48F` | Sucesso. |
| danger | `--ds-danger` | `#E08A78` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#A3B88E` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#D99B80` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#D6BC7E` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8DB3C9` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C3A1BE` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Lora | `clamp(2.6rem, 1.6rem + 4.2vw, 5.25rem)` | 500 | 1.02 | -0.025em | none |
| Título de seção (`headline`) | Lora | `clamp(1.9rem, 1.3rem + 2.2vw, 3.1rem)` | 500 | 1.1 | -0.015em | none |
| Título (`title`) | Lora | `clamp(1.25rem, 1.08rem + 0.7vw, 1.6rem)` | 500 | 1.25 | -0.005em | none |
| Corpo (`body`) | Figtree | `clamp(1.0625rem, 1rem + 0.3vw, 1.1875rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Figtree | `0.9375rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Figtree | `0.75rem` | 600 | 1.3 | 0.14em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `20px`, lg `32px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 28px 64px -28px rgb(var(--ds-text-rgb) / .2)`; sobreposição `0 40px 96px -32px rgb(var(--ds-text-rgb) / .28)`
- **Seção:** `128px` (no celular `76px`); largura máxima `1160px`; margem lateral `clamp(18px, 5vw, 56px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `300ms`, toque `100ms`, revelação `950ms`, entrada `1250ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 30px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 28px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `36px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 18px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 14px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .9)` | `var(--ds-text)` | - | `18px 0` | `1px solid var(--ds-line)` |

## Faça

- uma janela em arco por seção, no máximo.
- fotos de luz natural, plantas, mãos, tecidos, cerâmica crua.

## Não faça

- contagem regressiva, contador de vagas piscando, vermelho de alerta.
- tipografia pesada ou condensada, sombras duras, neon.
- mais de dois tons de verde na mesma seção além do texto.

## Tom de voz

Gentil e presente, em segunda pessoa, verbos no convite. Nada de "transforme sua vida em 7 dias". CTAs: "Quero agendar minha sessão", "Começar com calma", "Conhecer o retiro".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="salvia" data-mw-mode="light" data-mw-material="paper" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,500;1,500&family=Figtree:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=salvia&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=salvia&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
