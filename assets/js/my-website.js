/* "Meu website": one list shared by the laboratory and the main page, plus the
   design system chosen in the library. A plain script without modules, so it
   also runs when the files are opened from disk. Everything lives in
   localStorage under a single key, as { items: [...], design_system: { id, mode } };
   the plain array stored by earlier versions is still read. If storage fails,
   the buttons keep working with the state kept in this page only. */
(() => {
  'use strict';

  const KEY = 'masterpiece-web-studio:meu-website';
  const PARAM = 'exemplos';
  const DESIGN_PARAM = 'ds';
  const catalogue = (window.MasterpieceCatalogue && window.MasterpieceCatalogue.items) || {};
  // Loaded only by the pages that show design systems; the others keep the stored choice as it is.
  const designSystems = (window.MasterpieceDesignSystems && window.MasterpieceDesignSystems.systems) || null;
  const text = (value) => (typeof value === 'string' ? value : '');
  const clean = (item) => ({
    slug: text(item.slug),
    name: text(item.name),
    category: text(item.category),
    primitive: text(item.primitive),
    description: text(item.description),
  });
  const cleanDesign = (value) => {
    if (!value || typeof value.id !== 'string' || !/^[a-z0-9-]+$/.test(value.id)) return null;
    let mode = value.mode === 'light' || value.mode === 'dark' ? value.mode : '';
    if (designSystems) {
      const system = designSystems.find((entry) => entry.id === value.id);
      if (!system) return null;
      if (mode !== system.mode && mode !== system.altMode) mode = system.mode;
    }
    return mode ? { id: value.id, mode } : null;
  };

  let fallback = [];
  let fallbackDesign = null;
  let storageWorks = true;

  const load = () => {
    if (!storageWorks) return;
    let raw = null;
    try {
      raw = window.localStorage.getItem(KEY);
    } catch (error) {
      storageWorks = false;
      return;
    }
    let parsed = null;
    try {
      parsed = raw ? JSON.parse(raw) : null;
    } catch (error) {
      parsed = null;
    }
    const stored = Array.isArray(parsed) ? { items: parsed } : parsed || {};
    fallback = (Array.isArray(stored.items) ? stored.items : [])
      .filter((item) => item && typeof item.slug === 'string' && item.slug)
      .map(clean);
    fallbackDesign = cleanDesign(stored.design_system);
  };
  const read = () => {
    load();
    return fallback.slice();
  };
  const designSystem = () => {
    load();
    return fallbackDesign ? { id: fallbackDesign.id, mode: fallbackDesign.mode } : null;
  };

  const save = (list, design) => {
    fallback = list.map(clean);
    fallbackDesign = cleanDesign(design);
    if (storageWorks) {
      try {
        const state = { items: fallback };
        if (fallbackDesign) state.design_system = fallbackDesign;
        window.localStorage.setItem(KEY, JSON.stringify(state));
      } catch (error) {
        storageWorks = false;
      }
    }
    announce();
  };
  const write = (list) => save(list, designSystem());

  const has = (slug) => read().some((item) => item.slug === slug);
  const add = (slug) => {
    const entry = catalogue[slug];
    if (!entry || has(slug)) return false;
    write(read().concat([clean(entry)]));
    return true;
  };
  const remove = (slug) => {
    const list = read();
    const rest = list.filter((item) => item.slug !== slug);
    if (rest.length === list.length) return false;
    write(rest);
    return true;
  };
  const toggle = (slug) => (has(slug) ? (remove(slug), false) : add(slug));

  const setDesignSystem = (id, mode) => {
    const design = cleanDesign({ id, mode });
    if (!design) return false;
    save(read(), design);
    return true;
  };
  const clearDesignSystem = () => {
    if (!designSystem()) return false;
    save(read(), null);
    return true;
  };

  const render = () => {
    const list = read();
    const design = designSystem();
    const slugs = list.map((item) => item.slug);
    document.querySelectorAll('[data-my-website]').forEach((button) => {
      const added = slugs.includes(button.dataset.myWebsite);
      button.setAttribute('aria-pressed', String(added));
      const label = button.querySelector('.myw-add__label');
      if (label) label.textContent = added ? 'Adicionado' : '+ ao meu website';
    });
    document.querySelectorAll('[data-my-website-count], [data-my-website-carry]').forEach((link) => {
      const number = link.querySelector('[data-my-website-n]');
      if (number) number.textContent = String(list.length);
      // Some browsers keep one storage per local file. From disk, the link
      // also carries the chosen slugs and the design system, and the page
      // that opens merges them.
      if (window.location.protocol !== 'file:') return;
      if (!link.dataset.myWebsiteBase) link.dataset.myWebsiteBase = link.getAttribute('href');
      const [path, hash = ''] = link.dataset.myWebsiteBase.split('#');
      const handed = [];
      if (slugs.length) handed.push(PARAM + '=' + slugs.map(encodeURIComponent).join(','));
      if (design) handed.push(DESIGN_PARAM + '=' + design.id + '.' + design.mode);
      link.setAttribute('href', path + (handed.length ? '?' + handed.join('&') : '') + (hash ? '#' + hash : ''));
    });
  };

  const announce = () => {
    render();
    document.dispatchEvent(new CustomEvent('mywebsite:change', { detail: { list: read(), design_system: designSystem() } }));
  };

  // Slugs and the design system handed over in the address (see render) join the stored state once.
  const adopt = () => {
    let handed = '';
    let handedDesign = '';
    try {
      const params = new URLSearchParams(window.location.search);
      handed = params.get(PARAM) || '';
      handedDesign = params.get(DESIGN_PARAM) || '';
    } catch (error) {
      return;
    }
    if (!handed && !handedDesign) return;
    handed.split(',').map((slug) => slug.trim()).filter(Boolean).forEach(add);
    if (handedDesign) {
      const [id, mode] = handedDesign.split('.');
      setDesignSystem(id, mode);
    }
    try {
      const url = new URL(window.location.href);
      url.searchParams.delete(PARAM);
      url.searchParams.delete(DESIGN_PARAM);
      window.history.replaceState(null, '', url.href);
    } catch (error) {
      /* The address keeps the parameters; the state is already merged. */
    }
  };

  window.addEventListener('storage', (event) => {
    if (event.key === null || event.key === KEY) announce();
  });
  window.addEventListener('pageshow', (event) => {
    if (event.persisted) announce();
  });

  window.MyWebsite = {
    key: KEY, list: read, has, add, remove, toggle,
    designSystem, setDesignSystem, clearDesignSystem,
    storageWorks: () => storageWorks,
  };
  adopt();
  document.querySelectorAll('[data-my-website]').forEach((button) => {
    button.addEventListener('click', () => toggle(button.dataset.myWebsite));
  });
  document.querySelectorAll('[data-my-website], [data-my-website-count]').forEach((element) => {
    element.hidden = false;
  });
  render();
})();
