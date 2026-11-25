# Jurídico (`juridico`)

> Serifa clássica, papel marfim e vinho de lacre. Rigor de cláusula para quem vende confiança.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Institucional |
| Tags | advocacia, serifa, vinho, papel, rigor |
| Modos | padrão claro; alternativo escuro |
| Material | Papel: cartões como folhas: textura discreta, sombra curta, borda fina |
| Movimento | Calmo |
| Destaque nos títulos | Itálico |
| Fontes | EB Garamond (display; pesos 500; itálico); Public Sans (body; pesos 400, 600) |

## Caráter

Jurídico. Serifa clássica, papel marfim e um vinho de lacre. Fios duplos em latão, cláusulas numeradas e versaletes, para escritórios de advocacia, cartórios, consultorias, mediação e qualquer serviço que vende rigor.

- **Palavras-chave:** rigoroso, sereno, clássico
- **Parece com:** escritório de advocacia de tradição, consultoria tributária, cartório moderno, câmara de mediação
- **Nunca parece com:** banco, startup jurídica com mascote, página com selo de urgência, clichê de mármore e ouro

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FAF8F3` | marfim. **surface `#F2EEE5`** e **surface-2 `#E8E2D6`**: quadros de área de atuação e citações, com fio em `line`. |
| surface | `--ds-surface` | `#F2EEE5` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#E8E2D6` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#1F1A17` | sépia escura, 16,2:1. **text-muted `#58504A`**: 7,4:1. |
| text-muted | `--ds-text-muted` | `#58504A` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#6D1A1F` | vinho de lacre. Botão com rótulo marfim (10,9:1), links e a palavra em destaque. |
| on-accent | `--ds-on-accent` | `#FAF8F3` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#6D1A1F` | Links e destaque em texto. |
| focus | `--ds-focus` | `#34506E` | ardósia, para o anel não se confundir com o vinho. |
| line | `--ds-line` | `#DCD4C5` | fios de separação e bordas de campo (3,7:1). |
| line-strong | `--ds-line-strong` | `#8A7F70` | fios de separação e bordas de campo (3,7:1). |
| success | `--ds-success` | `#3E6B4B` | Sucesso. |
| danger | `--ds-danger` | `#A3232B` | Erro. |
| warning | `--ds-warning` | `#bc7a08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#6D1A1F` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#34506E` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#8A6524` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#3E6B4B` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#7A4E7E` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#15120F` | Fundo da página. |
| surface | `--ds-surface` | `#1E1A16` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#29241F` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#EFE8DC` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#ACA192` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#9B2F37` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FAF4EA` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#E39A97` | Links e destaque em texto. |
| focus | `--ds-focus` | `#C9A86A` | Anel de foco do teclado. |
| line | `--ds-line` | `#382F28` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7C7062` | Bordas de campos e controles. |
| success | `--ds-success` | `#8FC09A` | Sucesso. |
| danger | `--ds-danger` | `#FF8F8A` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#E39A97` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#93AFCC` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#C9A86A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#8FC09A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C9A3CF` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | EB Garamond | `clamp(2.75rem, 1.4rem + 5vw, 5.5rem)` | 500 | 1.02 | -0.015em | none |
| Título de seção (`headline`) | EB Garamond | `clamp(2rem, 1.35rem + 2.4vw, 3.4rem)` | 500 | 1.08 | -0.01em | none |
| Título (`title`) | EB Garamond | `clamp(1.3rem, 1.15rem + 0.5vw, 1.6rem)` | 500 | 1.25 | normal | none |
| Corpo (`body`) | Public Sans | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.65 | normal | none |
| Corpo pequeno (`body-sm`) | Public Sans | `0.9375rem` | 400 | 1.55 | normal | none |
| Rótulo (`label`) | Public Sans | `0.72rem` | 600 | 1.3 | 0.18em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `3px`, lg `6px`, pílula `2px`
- **Borda:** `1px`
- **Sombras:** elevada `0 1px 0 var(--ds-line), 0 18px 40px -20px rgb(26 20 16 / .2)`; sobreposição `0 30px 80px -24px rgb(26 20 16 / .32)`
- **Seção:** `136px` (no celular `80px`); largura máxima `1140px`; margem lateral `clamp(18px, 5vw, 64px)`; vão entre cartões `32px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `300ms`, toque `100ms`, revelação `1000ms`, entrada `1200ms`, escalonamento `90ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `15px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `14px 27px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `36px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `4px 10px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .94)` | `var(--ds-text)` | - | `20px 0` | `1px solid var(--ds-line)` |

## Faça

- numere as seções como cláusulas e abra cada uma com o fio duplo.
- escreva com sobriedade e sem promessa de resultado.
- use retratos reais, em luz natural, sem pose de poder.

## Não faça

- balança, martelo, colunas gregas, mármore.
- contagem regressiva, pulso de CTA, selo de urgência.
- latão em texto pequeno ou como cor de botão.

## Tom de voz

Formal, precisa, sem juridiquês gratuito, em frases completas. Nunca promete resultado. CTAs: "Agendar uma consulta", "Conhecer as áreas de atuação", "Falar com o escritório".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="juridico" data-mw-mode="light" data-mw-material="paper" data-mw-em="italic">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,500;1,500&family=Public+Sans:wght@400;600&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=juridico&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=juridico&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
