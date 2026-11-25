# Instruções para IA: biblioteca de design systems

Este arquivo é para qualquer modelo de IA que for trabalhar com esta biblioteca. Leia inteiro antes de sugerir ou aplicar um design system.

## O que é

Uma biblioteca com 128 design systems prontos. Todos seguem o mesmo contrato: os mesmos nomes de variáveis CSS (`--ds-*`), com valores diferentes em cada sistema. Trocar de sistema é trocar um arquivo de tokens, sem reescrever componentes.

São duas coleções:

- **Estilos autorais (60):** criados para a biblioteca.
- **Estilos de marca (68):** recriam o visual de marcas conhecidas. Veja a regra na seção "Estilos de marca".

## Onde está cada coisa

| Arquivo | Para que serve | Quando ler |
|---|---|---|
| `INDICE.md` | Uma linha por sistema: id, modos, material, fontes, resumo, tags | Para sugerir |
| `index.json` | Os mesmos dados, mais completos e estruturados | Se precisar filtrar por campo |
| `design-systems/<id>/FICHA.md` | Tudo de um sistema em texto: caráter, cores, tipografia, faça e não faça, tom de voz | Antes de recomendar ou aplicar aquele sistema |
| `design-systems/<id>/tokens.css` | As variáveis `--ds-*` do sistema, nos dois modos | Para aplicar |
| `design-systems/<id>/tokens.json` | Os tokens no formato W3C Design Tokens | Se a ferramenta consumir tokens em JSON |
| `design-systems/<id>/guide.js` | Ficha completa, com o contraste calculado de cada par de cores | Para conferir contraste |
| `design-systems/<id>/motif.css` | Assinatura visual do sistema (textura, grade no hero). Opcional | Em páginas de divulgação |
| `design-systems/ds-base.css` e `ds-components.css` | Kit de componentes pronto, com classes `.ds-*` | Em páginas estáticas |
| `design-systems/_specimen/` | Guia de estilo e página de exemplo, que se redesenham com `?ds=<id>&mode=<modo>` | Como referência de marcação |
| `modelos/design-system.md` | Modelo do registro da escolha dentro de um projeto | Ao aplicar |

Leia em camadas: primeiro o `INDICE.md`, depois só as fichas dos candidatos. Não é preciso abrir as 128 pastas.

## Quando o pedido é "sugira um design system"

1. Confira se você sabe o suficiente sobre o projeto: o que é o produto, quem usa, o tom desejado e se há preferência por tema claro ou escuro. Se faltar algo essencial, pergunte antes.
2. Leia o `INDICE.md` e separe os candidatos pela família, pelas tags e pelo resumo.
3. Leia a `FICHA.md` de cada candidato. Compare o projeto com "Parece com" e "Nunca parece com".
4. Apresente **três** opções. Para cada uma, informe: nome e id, modo recomendado, por que combina com o projeto e o que pode não encaixar. Diga qual das três você escolheria e por quê.
5. Espere a pessoa escolher. Não aplique nada antes disso.

Cuidados ao sugerir:

- Um sistema por projeto. Não misture tokens de dois sistemas.
- Confira se o modo pedido existe: vários sistemas têm um modo só (coluna "Modos" do índice).
- Se sugerir um estilo de marca, avise que é o visual de uma marca conhecida.
- Para um produto com identidade própria já definida (cores e fontes da marca do cliente), diga isso: talvez nenhum sistema da biblioteca sirva sem ajuste.

## Quando o sistema já foi escolhido

A pessoa escolhe na galeria (`index.html`) ou informa o id direto. Siga estes passos.

### 1. Leia a ficha

Leia `design-systems/<id>/FICHA.md` inteira. As seções "Faça", "Não faça" e "Tom de voz" valem tanto quanto as cores.

### 2. Copie os arquivos para dentro do projeto

O projeto não deve depender de a biblioteca estar no ar. Copie para uma pasta do projeto (por exemplo `design-system/`):

- `tokens.css` (sempre)
- `FICHA.md` (sempre, para as próximas sessões de IA)
- `motif.css` (se existir e o projeto tiver páginas de divulgação)
- `ds-base.css` e `ds-components.css` (só se for usar o kit pronto, veja o passo 4)

### 3. Marque a raiz da página

Os tokens só valem dentro de um elemento com `data-mw-ds`. A linha exata de cada sistema está na seção "Como aplicar" da ficha:

```html
<html data-mw-ds="<id>" data-mw-mode="light|dark" data-mw-material="<material>" data-mw-em="<destaque>">
```

- `data-mw-mode` escolhe o modo. Sem ele, vale o modo padrão do sistema.
- Para alternar claro e escuro, troque só o valor de `data-mw-mode`. Uma seção pode ter modo próprio com o mesmo atributo.
- Carregue as fontes do sistema (o link está na ficha e no campo `fontsHref` do `index.json`). Em Next.js, prefira `next/font` com as mesmas famílias e pesos.

### 4. Escolha o nível de adoção

**Nível A, só tokens (padrão para aplicativos).** O projeto usa o próprio conjunto de componentes e lê as cores, fontes, raios e espaços das variáveis `--ds-*`. Em projetos com Tailwind, aponte o tema para as variáveis. Exemplo para Tailwind 4 (confira a versão do projeto; no Tailwind 3 o mapeamento vai em `tailwind.config`):

```css
@import "tailwindcss";
@import "../design-system/tokens.css";

@theme inline {
  --color-background: var(--ds-background);
  --color-surface: var(--ds-surface);
  --color-surface-2: var(--ds-surface-2);
  --color-foreground: var(--ds-text);
  --color-muted: var(--ds-text-muted);
  --color-primary: var(--ds-accent);
  --color-primary-foreground: var(--ds-on-accent);
  --color-link: var(--ds-accent-text);
  --color-border: var(--ds-line);
  --color-border-strong: var(--ds-line-strong);
  --color-success: var(--ds-success);
  --color-danger: var(--ds-danger);
  --radius-sm: var(--ds-radius-sm);
  --radius-md: var(--ds-radius-md);
  --radius-lg: var(--ds-radius-lg);
  --font-display: var(--ds-display-family);
  --font-sans: var(--ds-body-family);
  --font-mono: var(--ds-mono-family);
}
```

**Nível B, kit completo (para páginas estáticas e de divulgação).** Carregue, nesta ordem: `tokens.css`, fontes, `ds-base.css`, `ds-components.css`, `motif.css`. Use as classes `.ds-*` (`.ds-btn`, `.ds-card`, `.ds-input`, `.ds-badge`, `.ds-nav` e as demais). A marcação de referência de cada componente, em todos os estados, está em `design-systems/_specimen/styleguide.html`. Para o material do sistema aparecer (papel, vidro, relevo e os demais), carregue antes do `ds-base.css` os arquivos `assets/js/mw/surface.css`, `relief.css` e `cell-grid.css`, como faz o `styleguide.html`. Sem eles, os cartões usam só os tokens, no visual plano.

### 5. Regras ao construir

- Use só os papéis `--ds-*`. Não escreva cor, fonte, raio ou sombra com valor fixo.
- `--ds-accent` é do botão principal: uma ação principal por área da tela.
- Texto usa os papéis de texto (`text`, `text-muted`, `accent-text`, `on-accent`). Os demais não têm contraste garantido para texto.
- Alvos de toque com pelo menos 44 px (`--ds-size-target-min`).
- Respeite as durações de movimento do sistema e a preferência de movimento reduzido do usuário.
- Escreva os textos da interface no tom de voz da ficha.

### 6. Registre a escolha

Crie `docs/design-system.md` no projeto, a partir de `modelos/design-system.md`. Esse arquivo é o que a próxima sessão de IA vai ler para saber qual é o visual do projeto. Ajustes feitos por cima do sistema (uma cor da marca do cliente, por exemplo) são anotados ali, nunca espalhados pelo código.

## Estilos de marca

Os sistemas da coleção de marca emprestam só o visual. Em nenhum projeto feito com eles entram o nome, o logotipo, os slogans ou as imagens da marca de origem. O projeto leva o nome e a marca de quem o encomendou.

## O que não fazer nesta biblioteca

- Não edite os arquivos baixados (`tokens.css`, `tokens.json`, `guide.js`, `motif.css`, os CSS compartilhados). Eles vêm da origem e são sobrescritos em uma atualização.
- Não edite `index.json`, `INDICE.md`, `FICHA.md`, `index.html` nem `assets/js/galeria.js` à mão. Eles são gerados por `ferramentas/gerar.py`.
- Não remova `licenses/design-systems.NOTICE.txt`: é o aviso de créditos e licenças que acompanha o material.
