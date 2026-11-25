# Revista Pop (`revista-pop`)

> Capa de revista pop, título condensado gigante e blocos chapados de rosa e amarelo.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Editorial |
| Tags | condensada, caixa-alta, rosa, amarelo, cor-chapada, claro, escuro |
| Modos | padrão claro; alternativo escuro |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Marca-texto |
| Fontes | Anton (display; pesos 400); Epilogue (body; pesos 400, 600, 800) |

## Caráter

Revista Pop. Capa de revista pop. Título condensado gigante que encosta nas bordas, blocos chapados de rosa-choque e amarelo, chamadas em caixa alta; barulho organizado para lançamentos, eventos, moda, música e marcas jovens.

- **Palavras-chave:** alto, direto, colorido
- **Parece com:** capa de revista de cultura pop, cartaz de festival, encarte de disco
- **Nunca parece com:** relatório, página de luxo silenciosa, painel de tecnologia. Também não é o Papel & Tinta: aqui não há serifa, o título é condensado e em caixa alta, e a cor vem em blocos

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F7F3EA` | papel cuchê levemente quente, para o rosa e o amarelo vibrarem sem ofuscar. |
| surface | `--ds-surface` | `#FFD23F` | amarelo de capa. Os cartões são blocos amarelos, com texto preto (13,1:1). **surface-2 `#FFE38A`**: amarelo claro para áreas de apoio dentro do bloco. |
| surface-2 | `--ds-surface-2` | `#FFE38A` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#111111` | preto de impressão, 17,1:1 no papel. **text-muted `#4D4537`**: 8,5:1 no papel e 6,5:1 no amarelo. |
| text-muted | `--ds-text-muted` | `#4D4537` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FF2E88` | rosa-choque. Fundo do botão e do bloco de destaque, sempre com rótulo preto (5,4:1). Rosa como texto nunca: mede 3,2:1. Links e palavras coloridas usam **accent-text `#A30054`**, o magenta escuro (7,1:1 no papel, 5,4:1 no amarelo). |
| on-accent | `--ds-on-accent` | `#111111` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#A30054` | Links e destaque em texto. |
| focus | `--ds-focus` | `#1D4ED8` | azul de impressão, 6,1:1. |
| line | `--ds-line` | `#E2D9C4` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#6E6656` | Bordas de campos e controles. |
| success | `--ds-success` | `#007A52` | Sucesso. |
| danger | `--ds-danger` | `#C8200F` | Erro. |
| warning | `--ds-warning` | `#a66c07` | Atenção. |
| info | `--ds-info` | `#1c78e1` | Informação. |
| data-1 | `--ds-data-1` | `#CC0066` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#1D4ED8` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#121212` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#007A52` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#C8380F` | Gráficos: série 5. |

## Cores, modo escuro (alternativo)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#121010` | Fundo da página. |
| surface | `--ds-surface` | `#3D1530` | Cartões e painéis. |
| surface-2 | `--ds-surface-2` | `#4F1C3E` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#F7F3EA` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#B5AC9C` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#FF2E88` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#111111` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#FF7AB6` | Links e destaque em texto. |
| focus | `--ds-focus` | `#FFD23F` | Anel de foco do teclado. |
| line | `--ds-line` | `#332F2B` | Fios e divisores. |
| line-strong | `--ds-line-strong` | `#7A7166` | Bordas de campos e controles. |
| success | `--ds-success` | `#2FCB8A` | Sucesso. |
| danger | `--ds-danger` | `#FF6A55` | Erro. |
| warning | `--ds-warning` | `#f6a823` | Atenção. |
| info | `--ds-info` | `#3386e6` | Informação. |
| data-1 | `--ds-data-1` | `#FF5FA2` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#FFD23F` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#5B8CFF` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#2FCB8A` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#FF7A3D` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Anton | `clamp(3.5rem, 0.8rem + 10.5vw, 11rem)` | 400 | 0.86 | -0.005em | uppercase |
| Título de seção (`headline`) | Anton | `clamp(2.25rem, 1.3rem + 3.8vw, 4.5rem)` | 400 | 0.92 | 0em | uppercase |
| Título (`title`) | Epilogue | `clamp(1.25rem, 1.1rem + 0.6vw, 1.625rem)` | 800 | 1.12 | -0.02em | none |
| Corpo (`body`) | Epilogue | `clamp(1rem, 0.96rem + 0.2vw, 1.125rem)` | 400 | 1.6 | normal | none |
| Corpo pequeno (`body-sm`) | Epilogue | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Epilogue | `0.75rem` | 800 | 1.2 | 0.1em | uppercase |

## Forma, espaço e movimento

- **Raios:** sm `0px`, md `0px`, lg `0px`, pílula `999px`
- **Borda:** `2px`
- **Sombras:** elevada `0 20px 40px -20px rgb(0 0 0 / .35)`; sobreposição `0 30px 80px -20px rgb(0 0 0 / .45)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1360px`; margem lateral `clamp(16px, 3vw, 40px)`; vão entre cartões `16px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-sm)` | `16px 28px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 26px` | `2px solid var(--ds-text)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `none` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `14px 16px` | `2px solid var(--ds-text)` |
| Selo | `var(--ds-text)` | `var(--ds-surface)` | `var(--ds-radius-pill)` | `5px 12px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `14px 0` | `2px solid var(--ds-text)` |

## Faça

- título enorme, poucas palavras, figura recortada na frente.
- alterne papel, amarelo e um bloco rosa; use preto para tudo o que é texto.
- números grandes nas chamadas ("7 aulas", "48 horas").

## Não faça

- texto rosa ou amarelo sobre papel; gradiente; sombra; cantos arredondados.
- Anton em parágrafo ou abaixo de 28 px; mais de um bloco rosa por tela.

## Tom de voz

Direta, curta, com números. Chamadas de capa: "7 aulas para sair do zero", "Tudo o que muda em 48 horas". Exclamação só no selo. CTAs: "Quero a minha edição", "Garantir a vaga", "Ver a programação".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="revista-pop" data-mw-mode="light" data-mw-material="flat" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Anton:wght@400&family=Epilogue:wght@400;600;800&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=revista-pop&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=revista-pop&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
