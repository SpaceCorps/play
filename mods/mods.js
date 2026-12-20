(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const account = window.pilotAccount;
  const {api} = account;
  const editor = $('editor');
  const filters = $('filters');
  let active = null, results = [], query = '', author = '', version = 0, busy = false;
  function element(tag, text) {
    const node = document.createElement(tag);
    node.textContent = text;
    return node;
  }
  function preview(skin) {
    const node = $('hud').content.firstElementChild.cloneNode(true);
    for (const key of ['accent','hull','shield']) {
      if (/^#[0-9a-f]{6}$/i.test(skin[key])) node.style.setProperty('--' + key, skin[key]);
    }
    node.style.borderRadius = Number(skin.corners) + 'px';
    return node;
  }
  function design() {
    const d = Object.fromEntries(new FormData(editor));
    d.name = d.name.trim();
    d.corners = Number(d.corners);
    return d;
  }
  function update() {
    const d = design();
    for (const key of ['hull','shield','accent']) {
      const [r,g,b] = d[key].slice(1).match(/../g).map(hex => parseInt(hex,16));
      editor.elements[key].setCustomValidity(299*r + 587*g + 114*b < 125000 ? 'Choose a brighter colour for visibility in flight.' : '');
    }
    $('preview').replaceChildren(preview(d));
    $('radius').value = d.corners + ' px';
  }
  function action(label, fn) {
    const b = element('button', label);
    b.onclick = fn;
    b.disabled = busy;
    return b;
  }
  function feedback(message) { $('feedback').textContent = message; }
  function render() {
    $('gallery').replaceChildren();
    $('equipped').replaceChildren();
    $('publish').disabled = busy;
    $('publish').textContent = account.user ? 'Publish skin' : 'Log in to publish';
    if (account.user) {
      $('equipped').append(element('strong', 'Equipped  ·  ' + (active ? active.name + ' by ' + active.author : 'Default HUD')));
      if (active) $('equipped').append(action('Restore default', () => equip(0)));
    }
    for (const skin of results) {
      const card = document.createElement('article');
      const buttons = document.createElement('div');
      const on = active?.id === skin.id;
      const use = action(on ? 'Equipped' : 'Equip', () => equip(skin.id));
      use.className = 'primary';
      use.disabled = busy || on;
      buttons.append(use);
      if (skin.author === account.user?.username) {
        buttons.append(action('Remove', () => {
          if (confirm('Remove ' + skin.name + ' for all players?')) mutate(async () => {
            await api('mods/' + skin.id, 'DELETE');
            await reload();
            feedback('Skin removed.');
          });
        }));
      }
      card.append(preview(skin), element('h3', skin.name), element('p', 'by ' + skin.author), buttons);
      $('gallery').append(card);
    }
  }
  async function mutate(fn) {
    if (!account.user) return account.open();
    if (busy) return;
    busy = true;
    feedback('');
    render();
    try { await fn(); }
    catch (e) { feedback(e.message); }
    finally { busy = false; render(); }
  }
  function equip(id) {
    return mutate(async () => {
      const who = account.user;
      const result = await api('mods/active', 'PUT', {id});
      if (who !== account.user) return;
      active = result.active;
      feedback((active ? active.name + ' equipped.' : 'Default HUD restored.') + ' Refresh Mods in the game or log in again.');
    });
  }
  async function load(append = false) {
    const request = ++version;
    const params = new URLSearchParams({q:query, author});
    if (append && results.length) params.set('before', results.at(-1).id);
    $('message').textContent = 'Loading skins…';
    $('more').hidden = true;
    try {
      const data = await api('mods?' + params);
      if (request !== version) return;
      results = append ? results.concat(data.skins) : data.skins;
      $('more').hidden = !data.more;
      $('message').textContent = results.length ? '' : query || author ? 'No matching skins.' : 'Be the first to publish a skin.';
      render();
    } catch (e) {
      if (request !== version) return;
      const retry = action('Retry', () => load(append));
      retry.disabled = false;
      $('message').replaceChildren(e.message + ' ', retry);
    }
  }
  async function reload() {
    const who = account.user;
    active = null;
    filters.reset();
    author = query = '';
    $('mine').disabled = !who;
    results = [];
    render();
    await Promise.all([load(), (async () => {
      if (!who) return;
      try {
        const data = await api('mods/active');
        if (who === account.user) { active = data.active; render(); }
      } catch (e) { feedback(e.message); }
    })()]);
  }
  editor.oninput = update;
  editor.onsubmit = event => {
    event.preventDefault();
    const d = design();
    mutate(async () => {
      await api('mods', 'POST', d);
      await reload();
      feedback(d.name + ' published. Select Equip to use it in the game.');
    });
  };
  filters.onsubmit = event => {
    event.preventDefault();
    query = filters.querySelector('input').value.trim();
    author = $('mine').checked ? account.user?.username || '' : '';
    load();
  };
  $('mine').onchange = () => filters.requestSubmit();
  $('more').onclick = () => load(true);
  update();
  account.ready.then(() => {
    window.addEventListener('pilotchange', () => { feedback(''); reload(); });
    reload();
  });
})();
