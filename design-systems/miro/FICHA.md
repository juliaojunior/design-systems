# Miro (`miro`)

> Lousa branca com pílula preta, selo amarelo-canário e notas adesivas coloridas sobre uma grade de pontos; sans redonda e amistosa.

**Estilo de marca.** Este sistema recria o visual da marca Miro como referência. Use só o visual: nada feito com ele leva o nome, o logotipo, os slogans ou as imagens da marca.

| | |
|---|---|
| Coleção | estilo de marca (Miro) |
| Família | Lúdico |
| Tags | claro, lousa, notas-adesivas, amarelo, colaboração |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Elástico |
| Destaque nos títulos | Sem destaque |
| Fontes | Onest (display; pesos 400, 500) |

## Caráter

Miro. Lousa branca e amistosa, pílula preta para a ação, selo amarelo-canário, notas adesivas coloridas sobre uma grade de pontos e cartões pastel de cantos bem redondos.

- **Palavras-chave:** colaborativo, amistoso, visual
- **Parece com:** ferramenta de colaboração, oficina de ideias, plataforma de equipes ágeis
- **Nunca parece com:** banco, revista de luxo, painel escuro de desenvolvedor

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#FFFFFF` | a lousa. |
| surface | `--ds-surface` | `#F7F8FA` | cinzas azulados para faixas, busca e fio dos cartões. |
| surface-2 | `--ds-surface-2` | `#EEF0F3` | cinzas azulados para faixas, busca e fio dos cartões. |
| text | `--ds-text` | `#1C1C1E` | Títulos e corpo. |
| text-muted | `--ds-text-muted` | `#555A6A` | Legendas, ajuda, metadados. |
| accent | `--ds-accent` | `#1C1C1E` | Botão principal: uma ação por área. |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#3F5FFC` | o azul de link `#4262FF` mede 4,75:1 no branco e 4,47:1 no cinza; desci um passo. **focus `#4262FF`**: o azul da referência, que também marca o plano de preço em destaque. |
| focus | `--ds-focus` | `#4262FF` | Anel de foco do teclado. |
| line | `--ds-line` | `#E0E2E8` | divisores e tabelas. **line-strong `#8E91A0`**: o fio de campo da referência (`#C7CAD5`) mede 1,6:1; usei o "stone" da mesma escala, 3,1:1. |
| line-strong | `--ds-line-strong` | `#8E91A0` | Bordas de campos e controles. |
| success | `--ds-success` | `#00A86B` | o verde `#00B473` mede 2,7:1 e desceu para 3,1:1. **danger `#D94F4F`**: a referência só tem vermelhos de fundo; este é o coral escurecido. |
| danger | `--ds-danger` | `#D94F4F` | Erro. |
| warning | `--ds-warning` | `#c68108` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#4262FF` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#0A9D93` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#E05A5A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#746019` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#600000` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Onest | `clamp(2.5rem, 1.2rem + 4.4vw, 5rem)` | 500 | 1.05 | -0.025em | none |
| Título de seção (`headline`) | Onest | `clamp(2.25rem, 1.5rem + 2.4vw, 3.75rem)` | 500 | 1.1 | -0.022em | none |
| Título (`title`) | Onest | `clamp(1.375rem, 1.2rem + 0.6vw, 1.75rem)` | 500 | 1.25 | normal | none |
| Corpo (`body`) | Onest | `1rem` | 400 | 1.5 | normal | none |
| Corpo pequeno (`body-sm`) | Onest | `0.875rem` | 400 | 1.5 | normal | none |
| Rótulo (`label`) | Onest | `0.875rem` | 500 | 1.3 | normal | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `16px`, lg `28px`, pílula `9999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 12px 32px -4px rgb(5 0 56 / .08)`; sobreposição `0 16px 48px -8px rgb(5 0 56 / .12)`
- **Seção:** `96px` (no celular `64px`); largura máxima `1280px`; margem lateral `clamp(16px, 4vw, 32px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.76,0,.24,1)`
- **Durações:** hover `180ms`, toque `100ms`, revelação `700ms`, entrada `1000ms`, escalonamento `60ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `var(--ds-radius-pill)` | `12px 24px` | - |
| Botão secundário | `transparent` | `var(--ds-text)` | `var(--ds-radius-pill)` | `12px 24px` | `1px solid var(--ds-line-strong)` |
| Cartão | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-md)` | `24px` | `1px solid var(--ds-surface-2)` |
| Campo | `var(--ds-background)` | `var(--ds-text)` | `var(--ds-radius-sm)` | `12px 16px` | `1px solid var(--ds-line-strong)` |
| Selo | `#FFD02F` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 12px` | - |
| Navegação | `rgb(var(--ds-background-rgb) / .95)` | `var(--ds-text)` | - | `12px 0` | `1px solid var(--ds-line)` |

## Faça

- pílula preta para a ação, amarelo só para marcar (selo, nota, faixa de promoção).
- notas adesivas em volta do produto, tortas e em camadas, sobre a grade de pontos.
- misture cartões brancos e pastel na mesma grade.
- a página leva o nome e a marca do usuário. Nunca o nome, o logotipo, o emblema, a mascote, os slogans, as fotos de produto ou os ícones da marca de referência.

## Não faça

- botão amarelo como ação principal, amarelo em fundo de seção, amarelo em texto.
- botão retangular; entrelinha do display abaixo de 1,05.
- sombra pesada em cartões; foto de banco de imagem no lugar do produto.
- tela de login, de pagamento ou de credenciais que imite a marca de referência.

## Tom de voz

Tom amistoso e direto, de equipe que trabalha junto: frases de 8 a 15 palavras, segunda pessoa ("Leve a equipe inteira para o mesmo quadro"). Botões com verbo ("Comece grátis", "Agende uma demonstração"). Números redondos e grandes em destaque ("100 mil equipes", "4 planos"). Sem exclamação; a leveza vem das notas, não do texto.

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="miro" data-mw-mode="light" data-mw-material="flat" data-mw-em="none">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Onest:wght@400;500&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=miro&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=miro&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.

## Procedência

- VoltAgent/awesome-design-md, design-md/miro/DESIGN.md (licença MIT). Usado: paleta (amarelo-canário, azul de ação, tons das notas adesivas, neutros azulados), hierarquia tipográfica, raios, sombras e componentes

Créditos e textos de licença completos: `licenses/design-systems.NOTICE.txt`.
