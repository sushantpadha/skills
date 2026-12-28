// Contents toggle, topic map, copy buttons, review notes, dark mode, text size, PDF export and <details> handling. No dependencies.
(() => {
  const el = (tag, props = {}, ...kids) => {
    const node = Object.assign(document.createElement(tag), props);
    node.append(...kids);
    return node;
  };
  const headings = [...document.querySelectorAll('h2[id], h3[id]')];

  // Contents: collapsible, open only when there is room for a sidebar.
  const toc = document.getElementById('TOC');
  if (toc) {
    const box = el('details', { open: matchMedia('(min-width: 82rem)').matches }, el('summary', {}, 'Contents'));
    box.append(...toc.childNodes);
    toc.append(box);
    box.addEventListener('click', e => {
      if (e.target.closest('a') && !matchMedia('(min-width: 82rem)').matches) box.open = false;
    });
  }

  // Topic map: each item of a nested list becomes a node, one row each, indented by depth.
  const NS = 'http://www.w3.org/2000/svg';
  const svg = (tag, attrs, ...kids) => {
    const node = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
    node.append(...kids);
    return node;
  };
  for (const map of document.querySelectorAll('.map')) {
    const items = [...map.querySelectorAll('li')];
    if (!items.length) continue;
    const nodes = items.map(li => {
      const label = li.querySelector(':scope > :is(a, span), :scope > p > :is(a, span)');
      const own = li.cloneNode(true);
      own.querySelectorAll('ul').forEach(u => u.remove());
      let depth = 0, parent = li.parentElement.closest('li');
      for (let p = parent; p; p = p.parentElement.closest('li')) depth++;
      const name = (label || own).textContent.trim();
      return { name, depth, parent: items.indexOf(parent), status: label?.classList[0] || '',
        href: label?.getAttribute('href'), core: own.textContent.trim().slice(name.length).trim() };
    });
    const x = n => 8 + n.depth * 20, y = i => 12 + i * 28;
    const core = el('p', { className: 'core', textContent: 'Point at a topic to see its core idea.' });
    const art = svg('svg', { viewBox: `0 0 260 ${y(nodes.length - 1) + 12}`, role: 'img', 'aria-label': 'Topic map' });
    nodes.forEach((n, i) => {
      const up = nodes[n.parent];
      if (up) art.append(svg('path', { class: 'edge', d: `M${x(up)} ${y(n.parent)} V${y(i) - 12} Q${x(up)} ${y(i)} ${x(n)} ${y(i)}` }));
    });
    nodes.forEach((n, i) => {
      const g = svg('g', { class: 'node ' + n.status, tabindex: 0 },
        svg('circle', { cx: x(n), cy: y(i), r: 5 }),
        ...(n.status === 'active' ? [svg('circle', { class: 'ring', cx: x(n), cy: y(i), r: 8.5 })] : []),
        svg('text', { x: x(n) + 13, y: y(i) + 4 }, n.name));
      const show = () => { core.textContent = n.core || n.name; };
      g.addEventListener('mouseenter', show);
      g.addEventListener('focus', show);
      const go = () => { show(); if (n.href) location.hash = n.href; };
      g.addEventListener('click', go);
      g.addEventListener('keydown', e => { if (e.key === 'Enter') go(); });
      art.append(g);
    });
    const key = el('p', { className: 'key' }, ...[...new Set(nodes.map(n => n.status).filter(Boolean))]
      .map(status => el('span', { className: status, textContent: status })));
    map.replaceChildren(art, core, key);
  }

  // A link into a closed block opens it.
  const reveal = () => {
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (!target) return;
    for (let d = target.closest('details'); d; d = d.parentElement.closest('details')) d.open = true;
    target.scrollIntoView();
  };
  addEventListener('hashchange', reveal);
  reveal();

  // Print keeps the whole report.
  let closed = [];
  addEventListener('beforeprint', () => {
    closed = [...document.querySelectorAll('details:not([open])')];
    closed.forEach(d => { d.open = true; });
  });
  addEventListener('afterprint', () => closed.forEach(d => { d.open = false; }));

  const copy = (text, button) => {
    const done = ok => { button.textContent = ok ? 'copied' : 'copy failed'; setTimeout(() => { button.textContent = button.dataset.label; }, 1200); };
    navigator.clipboard?.writeText(text).then(() => done(true), () => done(false)) ?? done(false);
  };
  for (const pre of document.querySelectorAll('pre')) {
    const button = el('button', { className: 'copy', type: 'button', textContent: 'copy' });
    button.dataset.label = 'copy';
    const code = pre.textContent;
    button.onclick = () => copy(code, button);
    const host = pre.parentElement.classList.contains('sourceCode') ? pre.parentElement : pre;
    host.append(button);
  }

  // Review notes.
  const key = 'notes:' + location.pathname;
  let notes = [];
  try { notes = JSON.parse(localStorage.getItem(key)) || []; } catch {}
  const save = () => { try { localStorage.setItem(key, JSON.stringify(notes)); } catch {} };

  const sectionOf = node => headings.filter(h => h === node || h.compareDocumentPosition(node) & Node.DOCUMENT_POSITION_FOLLOWING).pop();
  const selection = () => {
    const s = getSelection();
    const text = s.toString().trim().replace(/\s+/g, ' ');
    return text ? { text: text.slice(0, 200), heading: sectionOf(s.anchorNode) } : null;
  };
  const title = h => h ? h.dataset.title : 'Top';

  const list = el('div');
  const panel = el('div', { className: 'panel', hidden: true });
  const toggle = el('button', { type: 'button' });
  const markdown = () => '# Feedback on ' + document.title + '\n\n' + notes.map(n =>
    `## ${n.title} (#${n.id})\n\n${n.quote ? `> ${n.quote}\n\n` : ''}${n.text}\n`).join('\n');

  const render = () => {
    toggle.textContent = `Notes (${notes.length})`;
    list.replaceChildren(...notes.map((n, i) => {
      const remove = el('button', { type: 'button', textContent: 'delete' });
      remove.onclick = () => { notes.splice(i, 1); save(); render(); };
      const area = el('textarea', { rows: 3, value: n.text, placeholder: 'Your note' });
      area.oninput = () => { n.text = area.value; save(); };
      return el('div', { className: 'item' }, remove, el('a', { href: '#' + n.id, textContent: n.title }),
        ...(n.quote ? [el('blockquote', {}, n.quote)] : []), area);
    }));
  };
  const add = heading => {
    const picked = selection();
    const at = heading || picked?.heading;
    const quote = picked && (!heading || picked.heading === heading) ? picked.text : '';
    notes.push({ id: at?.id || '', title: title(at), quote, text: '' });
    save(); render();
    panel.hidden = false;
    list.lastChild.querySelector('textarea').focus();
  };

  for (const h of headings) {
    h.dataset.title = h.textContent.trim();
    const button = el('button', { className: 'note', type: 'button', textContent: 'note' });
    button.onmousedown = e => e.preventDefault(); // keep the selection
    button.onclick = e => { e.preventDefault(); add(h); };
    h.append(button);
  }

  // Dark mode is off until the reader turns it on.
  const root = document.documentElement;
  const theme = el('button', { type: 'button' });
  const paint = dark => { root.dataset.theme = dark ? 'dark' : 'light'; theme.textContent = dark ? 'Light' : 'Dark'; };
  let dark = false;
  try { dark = localStorage.getItem('theme') === 'dark'; } catch {}
  paint(dark);
  theme.onclick = () => { dark = !dark; paint(dark); try { localStorage.setItem('theme', dark ? 'dark' : 'light'); } catch {} };
  addEventListener('beforeprint', () => paint(false));
  addEventListener('afterprint', () => paint(dark));

  // Text size scales the report column only. Contents, map and controls stay put.
  let zoom = 1;
  try { zoom = Number(localStorage.getItem('zoom')) || 1; } catch {}
  const size = step => {
    zoom = Math.min(1.6, Math.max(0.8, Math.round((zoom + step) * 10) / 10));
    root.style.setProperty('--zoom', zoom);
    try { localStorage.setItem('zoom', zoom); } catch {}
  };
  size(0);
  const control = (label, title, fn) => {
    const button = el('button', { type: 'button', textContent: label, title });
    button.setAttribute('aria-label', title);
    button.onclick = fn;
    return button;
  };

  const action = (label, fn) => {
    const button = el('button', { type: 'button', textContent: label });
    button.dataset.label = label;
    button.onmousedown = e => e.preventDefault();
    button.onclick = () => fn(button);
    return button;
  };
  panel.append(list, el('div', { className: 'bar' },
    action('Add note', () => {
      const current = headings.filter(h => h.offsetParent && h.getBoundingClientRect().top < innerHeight / 3).pop();
      add(selection() ? null : current);
    }), ' ',
    action('Copy', b => copy(markdown(), b)), ' ',
    action('Download', () => {
      const a = el('a', { href: URL.createObjectURL(new Blob([markdown()], { type: 'text/markdown' })), download: 'FEEDBACK.md' });
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    })));
  toggle.onclick = () => { panel.hidden = !panel.hidden; };
  document.body.append(el('div', { id: 'review' }, panel,
    control('A-', 'Smaller text', () => size(-0.1)), control('A+', 'Larger text', () => size(0.1)),
    control('PDF', 'Export to PDF through the print dialog', () => print()), theme, toggle));
  render();
})();
