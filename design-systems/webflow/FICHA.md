# Webflow (`webflow`)

> Branco e quase preto, botões retangulares de 4 px e etiquetas em caixa alta; um mosaico de cartões em cinco cores saturadas.

**Estilo de marca.** Este sistema recria o visual da marca Webflow como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Webflow) |
| Família | Institucional |
| Tags | claro, grotesca, cinco-cores, sites, profissional |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Sem destaque |
| Fontes | Host Grotesk (display; pesos 400, 500, 600); Inconsolata (mono; pesos 400) |

## Caráter

Webflow. Plataforma profissional em branco e quase preto, botões retangulares de 4 px, títulos em seminegrito, etiquetas em caixa alta espaçada e cartões de categoria em cinco cores saturadas.

- **Palavras-chave:** engenheirado, confiante, profissional
- **Parece com:** plataforma de produto para equipes de marketing, agência digital, ferramenta B2B madura
- **Nunca parece com:** marca infantil, revista de moda, painel neon

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | o quase preto da marca, 20:1, em títulos, botões e textos. |
| surface | `--ds-surface` | `#F5F5F5` | a referência só documenta o branco; estes dois cinzas neutros servem a tabelas, faixas e plano em destaque. |
| surface-2 | `--ds-surface-2` | `#EDEDED` | a referência só documenta o branco; estes dois cinzas neutros servem a tabelas, faixas e plano em destaque. |
| text | `--ds-text` | `#080808` | o quase preto da marca, 20:1, em títulos, botões e textos. |
| text-muted | `--ds-text-muted` | `#5A5A5A` | o "body-mid" da referência, para apoio e rodapé, 6,9:1. |
| accent | `--ds-accent` | `#080808` | o botão quase preto, 20:1. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | o botão quase preto, 20:1. |
| accent-text | `--ds-accent-text` | `#006ACC` | o azul profundo que a referência usa nos links de destaque, 4,9:1 sobre `surface`. **focus `#146EF5`**: o azul de informação, também o fundo do selo. |
| focus | `--ds-focus` | `#146EF5` | Anel de foco do teclado. |
| line | `--ds-line` | `#D8D8D8` | fio de cartões, campos e botão secundário. **line-strong `#898989`**: o "mute" da referência, 3,5:1, para bordas de campo. |
| line-strong | `--ds-line-strong` | `#898989` | Bordas de campos e controles. |
| success | `--ds-success` | `#00A31C` | Sucesso. |
| danger | `--ds-danger` | `#EE1D36` | Erro. |
| warning | `--ds-warning` | `#c47f08` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#146EF5` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#7A3DFF` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#E64CC4` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#EA6100` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#00A31C` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Host Grotesk | `clamp(2.75rem, 1.4rem + 4.6vw, 5rem)` | 600 | 1.04 | -0.01em | none |
| Título de seção (`headline`) | Host Grotesk | `clamp(2rem, 1.5rem + 1.7vw, 2.8rem)` | 600 | 1.04 | normal | none |
| Título (`title`) | Host Grotesk | `clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem)` | 500 | 1.3 | normal | none |
| Corpo (`body`) | Host Grotesk | `1rem` | 400 | 1.6 | -0.01em | none |
| Corpo pequeno (`body-sm`) | Host Grotesk | `0.875rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Host Grotesk | `0.8125rem` | 500 | 1.3 | 0.1em | uppercase |
| Mono (`mono`) | Inconsolata | `0.875rem` | 400 | 1.5 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `2px`, md `4px`, lg `8px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 54px 22px rgb(0 0 0 / .02), 0 30px 18px rgb(0 0 0 / .06), 0 13px 13px rgb(0 0 0 / .1), 0 3px 7px rgb(0 0 0 / .12)`; sobreposição `0 24px 24px rgb(0 0 0 / .26), 0 6px 13px rgb(0 0 0 / .29)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1376px`; margem lateral `clamp(16px, 3vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.22,1,.36,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `200ms`, toque `100ms`, revelação `650ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-md)` | `12px 20px` | - |
| Botão secundário | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 20px` | `1px solid var(--ds-line)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-lg)` | `32px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `var(--ds-focus)` | `var(--ds-background)` | `var(--ds-radius-md)` | `5px 9px` | - |
| Navegação | `var(--ds-background)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- ação sempre quase preta; cores de categoria só como fundo de cartão e em gráficos.
- etiqueta em caixa alta espaçada acima de cada seção.
- um mosaico de cartões coloridos de tamanhos diferentes, nunca uma grade uniforme.
- a página leva o nome e a marca do usuário. Nunca o nome, o logotipo, o emblema, a mascote, os slogans, as fotos de produto ou os ícones da marca de referência.

## Não faça

- botão em pílula, botão colorido, peso 700 ou mais.
- uma sexta cor de categoria.
- tela de login, de pagamento ou de credenciais que imite a marca de referência.

## Tom de voz

Tom de produto profissional: frases de 10 a 18 palavras, objetivas, sem gíria. Títulos afirmativos ("Crie sites que crescem com a sua equipe"); etiquetas de uma ou duas palavras em caixa alta ("PLATAFORMA", "PREÇOS"). Números em algarismos com unidade ("3 planos", "99,99 % de disponibilidade"). Botões com verbo e benefício ("Comece grátis").

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="webflow" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400;500;600&family=Inconsolata:wght@400&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=webflow&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=webflow&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/webflow/DESIGN.md (licença MIT). Usado: paleta (quase preto, azul de informação e de link, as cinco cores de categoria), hierarquia tipográfica, raios, sombra em camadas e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
