// Use the same tab-scoped session as Premium. Only local development talks to localhost.
(() => {
  'use strict';
  const local = ['localhost','127.0.0.1','[::1]'].includes(location.hostname);
  const requested = local && location.pathname.startsWith('/premium/') && new URLSearchParams(location.search).get('api');
  const mock = requested && /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(requested) ? requested : '';
  const base = mock || (local ? 'http://localhost:5287' : 'https://spacecorps-game.sliplane.app');
  const key = mock ? 'spacecorps.mock.' + mock : local ? 'spacecorps.mods.local' : 'spacecorps.premium.token';
  const pilot = document.getElementById('pilot');
  const dialog = document.createElement('dialog');
  dialog.className = 'pilot-dialog';
  dialog.setAttribute('aria-labelledby', 'account-title');
  dialog.innerHTML = `<form id="pilot-form" method="dialog">
    <button class="close-account" type="button" aria-label="Close">&times;</button>
    <h2 id="account-title">Log in</h2>
    <p>Use your SpaceCorps 2027 game account.</p>
    <label>Pilot name<input required name="username" autocomplete="username" maxlength="32"></label>
    <label hidden>Email<input type="email" name="email" autocomplete="email" maxlength="254"></label>
    <label>Password<input required type="password" name="password" autocomplete="current-password" maxlength="128"></label>
    <p hidden>By creating an account you agree to the <a href="/terms/">Terms</a>. See our <a href="/privacy/">Privacy Policy</a>.</p>
    <p role="alert"></p>
    <button class="primary" type="submit">Log in</button>
    <button type="button" class="switch-mode">Create account</button>
  </form>`;
  document.body.append(dialog);
  const form = dialog.querySelector('form');
  const {username, password, email} = form.elements;
  const submit = form.querySelector('[type=submit]');
  const change = form.querySelector('.switch-mode');
  const warning = form.querySelector('[role=alert]');
  let token = '', user = null, registering = false;
  try { token = sessionStorage.getItem(key) || ''; } catch {}
  function save(value) {
    token = value;
    try {
      if (token) sessionStorage.setItem(key, token);
      else sessionStorage.removeItem(key);
    } catch {}
  }
  function button(text, fn) {
    const b = document.createElement('button');
    b.textContent = text;
    b.onclick = fn;
    return b;
  }
  function render() {
    pilot.replaceChildren();
    if (user) {
      const account = document.createElement('a');
      account.href = '/mods/';
      account.textContent = user.username;
      pilot.append(account, button('Log out', logout));
    } else {
      pilot.append(button('Log in', () => open(false)), button('Create account', () => open(true)));
    }
    window.dispatchEvent(new Event('pilotchange'));
  }
  function logout() { save(''); user = null; render(); }
  async function request(path, method = 'GET', body) {
    const sent = token;
    const headers = {};
    if (sent) headers.Authorization = 'Bearer ' + sent;
    if (body) headers['Content-Type'] = 'application/json';
    let res;
    try {
      res = await fetch(base + '/api/' + path, {method, headers, body: JSON.stringify(body),
        credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer', signal: AbortSignal.timeout(body?.file ? 120000 : 15000)});
    } catch { throw Error('Game server unavailable. Please try again.'); }
    const text = await res.text();
    if (res.status === 401 && sent === token && sent) logout();
    const refreshed = res.headers.get('x-refreshed-token');
    if (res.ok && sent && token === sent && refreshed) save(refreshed);
    return {res, text};
  }
  async function api(path, method = 'GET', body) {
    const {res, text} = await request(path, method, body);
    if (!res.ok) {
      if (res.status === 401) throw Error('Session expired. Log in again.');
      if (res.status === 429) throw Error('Too many requests. Please wait and try again.');
      if (path === 'auth/login' && res.status === 400) throw Error('Check your pilot name and password.');
      throw Error(res.status >= 500 ? 'Game server unavailable. Please try again.' : text.slice(0, 180) || 'Request failed.');
    }
    return res.headers.get('content-type')?.includes('application/json') ? JSON.parse(text) : text;
  }
  function mode(create) {
    registering = create;
    warning.textContent = '';
    email.disabled = email.parentElement.hidden = form.querySelector('p:nth-of-type(2)').hidden = !create;
    email.required = create;
    password.autocomplete = create ? 'new-password' : 'current-password';
    password.minLength = create ? 6 : 1;
    form.querySelector('h2').textContent = submit.textContent = create ? 'Create account' : 'Log in';
    change.textContent = create ? 'Log in instead' : 'Create account';
  }
  function open(create = false) { mode(create); dialog.showModal(); username.focus(); }
  form.querySelector('.close-account').onclick = () => dialog.close();
  dialog.onclose = () => { password.value = ''; };
  change.onclick = () => mode(!registering);
  form.onsubmit = async event => {
    event.preventDefault();
    if (submit.disabled) return;
    submit.disabled = change.disabled = true;
    const credentials = {username: username.value.trim(), password: password.value};
    warning.textContent = '';
    try {
      if (registering) {
        await api('auth/register', 'POST', {...credentials, email: email.value.trim()});
        mode(false);
      }
      const result = await api('auth/login', 'POST', credentials);
      if (!dialog.open) return;
      save(result.trim());
      user = await api('auth/me');
      dialog.close();
      form.reset();
      render();
    } catch (e) { warning.textContent = e.message; }
    finally { submit.disabled = change.disabled = false; }
  };
  const ready = (async () => {
    if (token) {
      try { user = await api('auth/me'); } catch (e) { if (token) pilot.title = e.message; }
    }
    render();
  })();
  window.addEventListener('pageshow', event => {
    if (event.persisted) location.reload();
  });
  window.pilotAccount = {api, request, open, ready, asset: (id,part) => base + '/api/mods/' + id + '/' + part, get user() { return user; }};
})();
