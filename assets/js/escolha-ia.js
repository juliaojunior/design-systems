/* Leva a escolha da galeria para a IA: monta o texto pronto para colar (o
   sistema escolhido ou um pedido de sugestão) e mostra a barra do sistema
   escolhido. A escolha em si é guardada por my-website.js, no navegador.
   Script simples, sem módulos, para funcionar também aberto do disco. */
(() => {
  'use strict';

  const api = window.MyWebsite;
  const data = window.MasterpieceDesignSystems;
  if (!api || !data) return;

  const systems = new Map(data.systems.map((system) => [system.id, system]));
  const MODE = { light: 'claro', dark: 'escuro' };
  const bar = document.querySelector('[data-bib-barra]');
  const status = document.querySelector('[data-bib-status]');
  const preview = document.querySelector('[data-bib-previa]');
  const copyButtons = Array.from(document.querySelectorAll('[data-bib-copiar]'));

  // No site, os caminhos viram links completos. Do disco, ficam relativos à raiz da biblioteca.
  const base = /^https?:$/.test(window.location.protocol) ? new URL('.', window.location.href).href : '';
  const where = base
    ? `Biblioteca: ${base}`
    : 'Biblioteca: o meu repositório de design systems (os caminhos abaixo partem da raiz dele).';

  const chosen = () => {
    const choice = api.designSystem();
    const system = choice && systems.get(choice.id);
    return system ? { system, mode: choice.mode } : null;
  };

  const texts = {
    escolha: () => {
      const pick = chosen();
      if (!pick) return '';
      const { system, mode } = pick;
      const folder = `${base}design-systems/${system.id}/`;
      const lines = [
        `Use o design system "${system.name}" (id: ${system.id}), modo ${MODE[mode]}, da minha biblioteca de design systems.`,
        '',
        where,
        `1. Leia ${base}LEIA-ME-IA.md: explica como aplicar um sistema da biblioteca.`,
        `2. Leia ${folder}FICHA.md: o caráter, as cores, a tipografia e as regras deste sistema.`,
        `3. Use os valores de ${folder}tokens.css. Não invente cores, fontes ou raios fora deles.`,
        '4. Registre a escolha em docs/design-system.md do projeto.',
      ];
      if (system.collection === 'brand') {
        lines.push('', `Este é um estilo de marca: use só o visual. Não use o nome, o logotipo, os slogans nem as imagens da marca ${system.brand}.`);
      }
      return lines.join('\n');
    },
    sugestao: () => [
      'Preciso escolher um design system para um projeto, na minha biblioteca de design systems.',
      '',
      'Projeto: [descreva o produto, o público e o tom desejado]',
      '',
      where,
      `1. Leia ${base}LEIA-ME-IA.md.`,
      `2. Leia ${base}INDICE.md e indique os três sistemas que mais combinam com o projeto. Para cada um, diga o motivo, o modo (claro ou escuro) e o que pode não encaixar.`,
      '3. Espere eu escolher antes de aplicar.',
    ].join('\n'),
  };

  const render = () => {
    const pick = chosen();
    bar.hidden = !pick;
    document.documentElement.classList.toggle('bib-tem-escolha', Boolean(pick));
    if (pick) {
      bar.querySelector('[data-bib-nome]').textContent = pick.system.name;
      bar.querySelector('[data-bib-modo]').textContent = `· modo ${MODE[pick.mode]}`;
    }
    copyButtons.forEach((button) => {
      if (button.dataset.bibCopiar === 'escolha') button.disabled = !pick;
    });
    preview.textContent = pick ? texts.escolha() : texts.sugestao();
  };

  const copy = async (kind) => {
    const text = texts[kind]();
    if (!text) return;
    preview.textContent = text;
    const label = kind === 'escolha' ? 'Instrução copiada' : 'Pedido de sugestão copiado';
    try {
      if (!navigator.clipboard || !navigator.clipboard.writeText) throw new Error('Clipboard unavailable');
      await navigator.clipboard.writeText(text);
      status.textContent = `${label}. Cole na IA que estiver usando.`;
    } catch (error) {
      // Sem permissão para copiar: o texto fica selecionado para a cópia manual.
      const range = document.createRange();
      range.selectNodeContents(preview);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'O navegador não permitiu copiar. O texto abaixo está selecionado: use Ctrl+C.';
    }
  };

  copyButtons.forEach((button) => button.addEventListener('click', () => copy(button.dataset.bibCopiar)));
  bar.querySelector('[data-bib-remover]').addEventListener('click', () => {
    const pick = chosen();
    api.clearDesignSystem();
    status.textContent = pick ? `${pick.system.name} removido. Nenhum design system escolhido.` : '';
  });
  document.addEventListener('mywebsite:change', render);
  render();
})();
