/* Gerado por ferramentas/gerar.py a partir de assets/js/design-systems.js: só mudam os dois caminhos, que aqui partem da raiz. Não edite. */
/* Biblioteca de design systems: collection and family filters, name search, the two views of each system
   (its style guide and its example page) in light or dark, the chosen view in a dialog ("Ver ao vivo") and the choice of one system. A plain script without modules, so the gallery
   also works when opened from disk. The choice is stored by my-website.js, in
   the same entry as the list of examples. */
(() => {
  'use strict';

  const api = window.MyWebsite;
  const data = window.MasterpieceDesignSystems;
  if (!api || !data) return;

  const systems = {};
  data.systems.forEach((system) => { systems[system.id] = system; });
  const families = {};
  data.families.forEach((family) => { families[family.id] = family.label; });
  const MODE = { light: 'claro', dark: 'escuro' };

  const cards = Array.from(document.querySelectorAll('[data-ds]'));
  const chips = Array.from(document.querySelectorAll('[data-ds-family]'));
  const search = document.getElementById('ds-search');
  const result = document.getElementById('ds-result');
  const choiceStatus = document.getElementById('ds-choice-status');
  const fold = (value) => value.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().trim();

  const modeOf = (card) => {
    const checked = card.querySelector('[data-ds-mode] input:checked');
    return checked ? checked.value : systems[card.dataset.ds].mode;
  };
  // "guide" (the style guide, the default) or "page" (the example page).
  const viewOf = (card) => {
    const checked = card.querySelector('[data-ds-view] input:checked');
    return checked ? checked.value : 'guide';
  };
  const VIEW = { guide: ['styleguide.html', 'Guia de estilo'], page: ['index.html', 'Página de referência'] };
  // The preview follows the view and the mode of its card.
  const paint = (card) => {
    const system = systems[card.dataset.ds];
    const main = modeOf(card) === system.mode;
    const source = (viewOf(card) === 'guide' ? (main ? system.guide : system.guideAlt) : (main ? system.preview : system.previewAlt));
    const image = card.querySelector('[data-ds-preview]');
    if (image.getAttribute('src') !== source) image.setAttribute('src', source);
  };

  let family = 'all';
  let collection = 'all';
  const collections = Array.from(document.querySelectorAll('[data-ds-collection]'));
  // What the result line calls the systems of each collection.
  const NOUN = { all: ['sistema', 'sistemas', 'Nenhum sistema'], style: ['estilo', 'estilos', 'Nenhum estilo'], brand: ['marca', 'marcas', 'Nenhuma marca'] };
  const inCollection = (card) => collection === 'all' || card.dataset.collection === collection;
  const filter = () => {
    const query = fold(search.value);
    let shown = 0;
    cards.forEach((card) => {
      const visible = inCollection(card) && (family === 'all' || card.dataset.family === family) && (!query || card.dataset.name.includes(query));
      card.hidden = !visible;
      if (visible) shown += 1;
    });
    const noun = NOUN[collection];
    const scope = (family === 'all' ? '' : ` na família ${families[family]}`) + (query ? ` para a busca “${search.value.trim()}”` : '');
    result.textContent = shown === 0
      ? `${noun[2]}${scope}. Limpe a busca ou escolha outra família.`
      : `${shown} ${shown === 1 ? noun[0] : noun[1]}${scope}.`;
  };
  const press = (group, chosen) => group.forEach((other) => other.setAttribute('aria-pressed', String(other === chosen)));
  // Each family chip counts inside the chosen collection and leaves when it has nothing to show.
  const count = () => chips.forEach((chip) => {
    const id = chip.dataset.dsFamily;
    const total = cards.filter((card) => inCollection(card) && (id === 'all' || card.dataset.family === id)).length;
    chip.querySelector('.ds-chip__n').textContent = total;
    chip.hidden = id !== 'all' && total === 0;
  });
  collections.forEach((button) => button.addEventListener('click', () => {
    collection = button.dataset.dsCollection;
    press(collections, button);
    count();
    // A family with nothing in this collection gives way to "Todas".
    if (chips.some((chip) => chip.dataset.dsFamily === family && chip.hidden)) {
      family = 'all';
      press(chips, chips[0]);
    }
    filter();
  }));
  // Under 768 px the chips sit in one strip that scrolls sideways: the chip in use is brought into view.
  const strip = document.querySelector('.ds-chips');
  const reveal = (chip) => {
    if (strip.scrollWidth <= strip.clientWidth) return;
    const box = strip.getBoundingClientRect();
    const rect = chip.getBoundingClientRect();
    const left = strip.scrollLeft + rect.left - box.left - (strip.clientWidth - rect.width) / 2;
    strip.scrollTo({ left, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };
  chips.forEach((chip) => {
    chip.addEventListener('click', () => {
      family = chip.dataset.dsFamily;
      chips.forEach((other) => other.setAttribute('aria-pressed', String(other === chip)));
      filter();
      reveal(chip);
    });
    // Keyboard focus only: a pointer press must not move the chip away before the click lands.
    chip.addEventListener('focus', () => { if (chip.matches(':focus-visible')) reveal(chip); });
  });
  search.addEventListener('input', filter);

  // One system at a time: the stored choice is the only pressed button.
  const sync = () => {
    const chosen = api.designSystem();
    cards.forEach((card) => {
      const on = Boolean(chosen) && chosen.id === card.dataset.ds;
      const button = card.querySelector('[data-ds-use]');
      button.setAttribute('aria-pressed', String(on));
      button.querySelector('.ds-use__label').textContent = on ? 'Escolhido' : 'Usar este design system';
      if (!on) return;
      const radio = card.querySelector(`[data-ds-mode] input[value="${chosen.mode}"]`);
      if (radio) radio.checked = true;
      paint(card);
    });
  };

  cards.forEach((card) => {
    const system = systems[card.dataset.ds];
    card.querySelector('[data-ds-use]').addEventListener('click', () => {
      const chosen = api.designSystem();
      if (chosen && chosen.id === system.id) {
        api.clearDesignSystem();
        choiceStatus.textContent = `${system.name} removido. Nenhum design system escolhido.`;
      } else {
        api.setDesignSystem(system.id, modeOf(card));
        choiceStatus.textContent = `${system.name} escolhido, modo ${MODE[modeOf(card)]}.`;
      }
    });
    card.querySelectorAll('[data-ds-mode] input').forEach((radio) => radio.addEventListener('change', () => {
      paint(card);
      const chosen = api.designSystem();
      if (chosen && chosen.id === system.id) api.setDesignSystem(system.id, radio.value);
      choiceStatus.textContent = `${system.name}, modo ${MODE[radio.value]}.`;
    }));
    card.querySelectorAll('[data-ds-view] input').forEach((radio) => radio.addEventListener('change', () => paint(card)));
  });

  // "Ver ao vivo": the style guide or the reference page of one system, in a modal dialog. One iframe at a time: it is
  // created when the dialog opens, replaced when the view or the mode changes and removed when the dialog closes.
  const live = document.querySelector('[data-ds-live-dialog]');
  const liveStage = live.querySelector('[data-ds-live-stage]');
  const liveLoading = live.querySelector('[data-ds-live-loading]');
  const liveUse = live.querySelector('[data-ds-live-use]');
  const liveModes = Array.from(live.querySelectorAll('[data-ds-live-mode] input'));
  const liveViews = Array.from(live.querySelectorAll('[data-ds-live-view] input'));
  let liveCard = null;
  let liveOpener = null;
  const liveFrame = () => liveStage.querySelector('iframe');
  const liveLoad = () => {
    const system = systems[liveCard.dataset.ds];
    const mode = modeOf(liveCard);
    const view = VIEW[viewOf(liveCard)];
    const old = liveFrame();
    if (old) old.remove();
    liveLoading.hidden = false;
    const frame = document.createElement('iframe');
    frame.className = 'ds-live__frame';
    frame.title = `${view[1]} do sistema ${system.name}, modo ${MODE[mode]}`;
    frame.addEventListener('load', () => { liveLoading.hidden = true; frame.classList.add('is-loaded'); });
    frame.src = `design-systems/_specimen/${view[0]}?ds=${system.id}&mode=${mode}`;
    liveStage.appendChild(frame);
  };
  // The dialog shows the state of its card: the mode of the card and whether the system is the chosen one.
  const liveSync = () => {
    if (!liveCard) return;
    const chosen = api.designSystem();
    const on = Boolean(chosen) && chosen.id === liveCard.dataset.ds;
    liveUse.setAttribute('aria-pressed', String(on));
    liveUse.querySelector('.ds-use__label').textContent = on ? 'Escolhido' : 'Usar este sistema';
    liveModes.forEach((radio) => { radio.checked = radio.value === modeOf(liveCard); });
    liveViews.forEach((radio) => { radio.checked = radio.value === viewOf(liveCard); });
  };
  const liveOpen = (card) => {
    const system = systems[card.dataset.ds];
    liveCard = card;
    liveOpener = card.querySelector('[data-ds-live]');
    live.querySelector('[data-ds-live-name]').textContent = system.name;
    live.querySelector('[data-ds-live-brand]').hidden = system.collection !== 'brand';
    live.querySelector('[data-ds-live-mode]').hidden = !system.altMode;
    live.querySelector('[data-ds-live-use-name]').textContent = `: ${system.name}`;
    liveSync();
    liveLoad();
    document.documentElement.classList.add('ds-live-lock');
    live.showModal();
  };
  // The mode of the dialog is the mode of the card: the card repaints, and the choice follows if this is the chosen system.
  liveModes.forEach((radio) => radio.addEventListener('change', () => {
    const own = liveCard.querySelector(`[data-ds-mode] input[value="${radio.value}"]`);
    own.checked = true;
    own.dispatchEvent(new Event('change', { bubbles: true }));
    liveLoad();
  }));
  // The view of the dialog is the view of the card; the mode stays.
  liveViews.forEach((radio) => radio.addEventListener('change', () => {
    const own = liveCard.querySelector(`[data-ds-view] input[value="${radio.value}"]`);
    own.checked = true;
    own.dispatchEvent(new Event('change', { bubbles: true }));
    liveLoad();
  }));
  // Same as the button of the card.
  liveUse.addEventListener('click', () => liveCard.querySelector('[data-ds-use]').click());
  live.querySelector('[data-ds-live-close]').addEventListener('click', () => live.close());
  live.addEventListener('click', (event) => { if (event.target === live) live.close(); });
  live.addEventListener('close', () => {
    const frame = liveFrame();
    if (frame) frame.remove();
    document.documentElement.classList.remove('ds-live-lock');
    if (liveOpener) liveOpener.focus();
    liveCard = null;
  });
  // Esc pressed inside the reference page: the page tells this one, which is another origin when opened from disk.
  window.addEventListener('message', (event) => {
    const frame = liveFrame();
    if (frame && event.source === frame.contentWindow && event.data && event.data.type === 'mw-specimen-escape') live.close();
  });
  cards.forEach((card) => {
    card.querySelector('[data-ds-live]').addEventListener('click', () => liveOpen(card));
    card.querySelector('[data-ds-preview]').addEventListener('click', () => liveOpen(card));
  });
  document.querySelector('.ds-grid').classList.add('ds-grid--live');

  document.addEventListener('mywebsite:change', () => { sync(); liveSync(); });
  document.querySelectorAll('[data-ds-tools], [data-ds-mode], [data-ds-view], [data-ds-use], [data-ds-live]').forEach((element) => {
    element.hidden = false;
  });
  sync();
  filter();
})();
