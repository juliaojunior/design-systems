# Clínica (`clinica`)

> Teal calmo, letras feitas para ler fácil e nenhum ruído. Saúde que se explica.

| | |
|---|---|
| Coleção | estilo autoral |
| Família | Bem-estar |
| Tags | saúde, claro, teal, legibilidade, confiança |
| Modos | padrão claro; não tem modo alternativo |
| Material | Plano: superfícies chapadas, separadas por fio e sombra leve |
| Movimento | Preciso |
| Destaque nos títulos | Marca-texto |
| Fontes | Lexend (display; pesos 500, 600); Atkinson Hyperlegible Next (body; pesos 400, 700) |

## Caráter

Clínica. Teal calmo e legibilidade antes de tudo. Confiança clara para clínicas, consultórios, odontologia, fisioterapia, laboratórios e planos de saúde.

- **Palavras-chave:** claro, calmo, confiável
- **Parece com:** sinalização de hospital moderno, app de agendamento bem feito, folheto de orientação ao paciente
- **Nunca parece com:** farmácia em liquidação, laboratório frio de ficção científica, clínica estética de luxo

## Cores, modo claro (padrão)

| Papel | Variável | Valor | Uso |
|---|---|---|---|
| background | `--ds-background` | `#F6FAF9` | branco com um sopro de menta; descansa o olho mais que o branco puro. |
| surface | `--ds-surface` | `#FFFFFF` | cartões, formulários e tabelas. **surface-2 `#E7F3F0`**: menta clara, para discos de ícone, badges e faixas de destaque. |
| surface-2 | `--ds-surface-2` | `#E7F3F0` | Segundo degrau: selos, faixas. |
| text | `--ds-text` | `#10312F` | verde-petróleo quase preto, 13,3:1. |
| text-muted | `--ds-text-muted` | `#46605D` | 6,5:1 no fundo e 6,8:1 nos cartões. Instrução nunca vai em cinza mais claro que isso. |
| accent | `--ds-accent` | `#0B7A70` | teal de cuidado. Botões, faixa de cuidado, passo atual. Rótulo branco, 5,2:1. Como texto, `accent-text #0A6E65` (5,8:1). |
| on-accent | `--ds-on-accent` | `#FFFFFF` | Rótulo sobre o accent. |
| accent-text | `--ds-accent-text` | `#0A6E65` | Links e destaque em texto. |
| focus | `--ds-focus` | `#2D5FC4` | azul de sinalização, 5,6:1, bem diferente do teal para o foco ser inconfundível. |
| line | `--ds-line` | `#D7E6E3` | divisores. **line-strong `#6E8986`**: bordas de campo, 3,6:1. |
| line-strong | `--ds-line-strong` | `#6E8986` | Bordas de campos e controles. |
| success | `--ds-success` | `#2E7D4F` | Sucesso. |
| danger | `--ds-danger` | `#C2362B` | Erro. |
| warning | `--ds-warning` | `#c68108` | Atenção. |
| info | `--ds-info` | `#1c79e3` | Informação. |
| data-1 | `--ds-data-1` | `#0B7A70` | Gráficos: série 1. |
| data-2 | `--ds-data-2` | `#2F6FC8` | Gráficos: série 2. |
| data-3 | `--ds-data-3` | `#D0573A` | Gráficos: série 3. |
| data-4 | `--ds-data-4` | `#7A5CC0` | Gráficos: série 4. |
| data-5 | `--ds-data-5` | `#A87A12` | Gráficos: série 5. |

## Tipografia

| Papel | Família | Tamanho | Peso | Entrelinha | Espaçamento | Caixa |
|---|---|---|---|---|---|---|
| Display (`display`) | Lexend | `clamp(2.5rem, 1.6rem + 3.8vw, 4.75rem)` | 600 | 1.05 | -0.03em | none |
| Título de seção (`headline`) | Lexend | `clamp(1.85rem, 1.3rem + 2vw, 3rem)` | 600 | 1.12 | -0.02em | none |
| Título (`title`) | Lexend | `clamp(1.25rem, 1.05rem + 0.7vw, 1.6rem)` | 500 | 1.25 | -0.01em | none |
| Corpo (`body`) | Atkinson Hyperlegible Next | `clamp(1.0625rem, 1rem + 0.3vw, 1.1875rem)` | 400 | 1.7 | normal | none |
| Corpo pequeno (`body-sm`) | Atkinson Hyperlegible Next | `1rem` | 400 | 1.6 | normal | none |
| Rótulo (`label`) | Lexend | `0.8125rem` | 500 | 1.35 | 0.02em | none |

## Forma, espaço e movimento

- **Raios:** sm `8px`, md `16px`, lg `24px`, pílula `999px`
- **Borda:** `1px`
- **Sombras:** elevada `0 20px 48px -20px rgb(var(--ds-text-rgb) / .2)`; sobreposição `0 32px 80px -24px rgb(var(--ds-text-rgb) / .28)`
- **Seção:** `112px` (no celular `64px`); largura máxima `1180px`; margem lateral `clamp(16px, 4vw, 48px)`; vão entre cartões `24px`
- **Curvas:** saída `cubic-bezier(.16,1,.3,1)`; entrada e saída `cubic-bezier(.65,0,.35,1)`
- **Durações:** hover `160ms`, toque `100ms`, revelação `600ms`, entrada `900ms`, escalonamento `50ms`

## Componentes-base

| Componente | Fundo | Texto | Raio | Espaço interno | Borda ou sombra |
|---|---|---|---|---|---|
| Botão principal | `var(--ds-accent)` | `var(--ds-on-accent)` | `12px` | `16px 28px` | - |
| Botão secundário | `var(--ds-surface)` | `var(--ds-accent-text)` | `12px` | `15px 27px` | `1.5px solid var(--ds-accent)` |
| Cartão | `var(--ds-surface)` | `var(--ds-text)` | `var(--ds-radius-md)` | `28px` | `1px solid var(--ds-line)` |
| Campo | `var(--ds-surface)` | `var(--ds-text)` | `12px` | `14px 16px` | `1.5px solid var(--ds-line-strong)` |
| Selo | `var(--ds-surface-2)` | `var(--ds-text)` | `var(--ds-radius-pill)` | `5px 12px` | - |
| Navegação | `rgb(var(--ds-surface-rgb) / .94)` | `var(--ds-text)` | - | `16px 0` | `1px solid var(--ds-line)` |

## Faça

- diga o próximo passo em cada seção; agendar a um toque.
- fotos reais da equipe e do espaço, luz natural, pessoas sorrindo sem pose.

## Não faça

- antes e depois de paciente sem checar o conselho profissional.
- vermelho como cor de marca, contagem regressiva, letras finas ou condensadas.
- informação só por cor; status leva ícone e texto.

## Tom de voz

Clara, acolhedora e objetiva. Explica o termo técnico na mesma frase. CTAs: "Agendar consulta", "Falar com a recepção", "Ver convênios aceitos".

## Como aplicar

Marcação na raiz da página (um modo só troca o valor de `data-mw-mode`):

```html
<html data-mw-ds="clinica" data-mw-mode="light" data-mw-material="flat" data-mw-em="highlight">
```

Arquivos deste sistema, nesta pasta:

- `tokens.css`: as variáveis `--ds-*` (o essencial)
- `tokens.json`: os mesmos tokens no formato W3C Design Tokens
- `guide.js`: ficha completa, com os contrastes calculados
- `motif.css`: a assinatura visual do sistema (opcional)
- Fontes: <https://fonts.googleapis.com/css2?family=Lexend:wght@500;600&family=Atkinson+Hyperlegible+Next:wght@400;700&display=swap>

Ver ao vivo: `design-systems/_specimen/styleguide.html?ds=clinica&mode=light` (guia de estilo) e `design-systems/_specimen/index.html?ds=clinica&mode=light` (página de exemplo).
O passo a passo geral está em `LEIA-ME-IA.md`, na raiz da biblioteca.
