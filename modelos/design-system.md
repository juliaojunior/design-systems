# Design system do projeto

<!-- Copie este arquivo para docs/design-system.md do projeto e preencha.
     É o que qualquer sessão de IA lê para saber qual é o visual do projeto. -->

## Escolha

| | |
|---|---|
| Sistema | NOME (`id`) |
| Modo | claro ou escuro (e se o projeto alterna entre os dois) |
| Coleção | estilo autoral ou estilo de marca |
| Biblioteca | endereço ou pasta da biblioteca de design systems, versão 1.6.0 |
| Escolhido em | AAAA-MM-DD |
| Nível de adoção | A (só tokens) ou B (kit completo) |

## Por que este sistema

Duas ou três frases: o que o projeto é, para quem, e por que este sistema combina. Se houve outros candidatos, quais foram e por que ficaram de fora.

## Onde estão os arquivos no projeto

- Tokens: `design-system/tokens.css`
- Ficha: `design-system/FICHA.md`
- Mapeamento para o tema (Tailwind ou outro): caminho do arquivo

Marcação da raiz:

```html
<html data-mw-ds="id" data-mw-mode="light" data-mw-material="flat" data-mw-em="accent">
```

## Ajustes por cima do sistema

Liste aqui cada valor que o projeto muda em relação ao sistema original, com o motivo. Sem ajustes, escreva "nenhum".

| O que mudou | De | Para | Motivo |
|---|---|---|---|
| | | | |

## Regras que valem neste projeto

- Cores, fontes, raios e sombras vêm só das variáveis `--ds-*`.
- Uma ação principal por área da tela.
- Textos da interface no tom de voz descrito na ficha.
- Estilo de marca: o projeto não usa o nome, o logotipo, os slogans nem as imagens da marca de origem. (Apague esta linha se o sistema for autoral.)
