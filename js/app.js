const cfg = window.SITE_CONFIG || {};
const ok = cfg.url && cfg.key && !cfg.url.startsWith('COLE') && window.supabase;
const db = ok ? supabase.createClient(cfg.url, cfg.key) : null;
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt = d => new Date(d).toLocaleDateString('pt-BR', {day:'numeric', month:'long', year:'numeric'});
const vazio = t => `<div class="col-12"><div class="vazio">${t}</div></div>`;
const el = document.getElementById('lista');
let posts = [];

async function carregar() {
  if (!db) { el.innerHTML = vazio('Ainda não tem nada publicado por aqui. Volta daqui a pouco.'); return; }
  const { data, error } = await db.from('posts').select('*').eq('categoria', el.dataset.categoria).order('created_at', { ascending: false });
  if (error) { el.innerHTML = vazio('Não consegui carregar agora. Tenta de novo em instantes.'); return; }
  if (!data.length) { el.innerHTML = vazio('Ainda não tem nada publicado por aqui. Volta daqui a pouco.'); return; }
  posts = data;
  el.innerHTML = data.map((p, i) => `
    <div class="col-md-6 col-lg-4"><article class="card ficha h-100">
      ${p.imagens?.[0] ? `<img class="capa" src="${esc(p.imagens[0])}" alt="" loading="lazy">` : ''}
      <div class="card-body d-flex flex-column">
        <small class="text-muted">${fmt(p.created_at)}</small>
        <h3 class="mt-1">${esc(p.titulo)}</h3>
        <p>${esc(p.resumo)}</p>
        <div class="mb-3">${(p.etiquetas || []).map(t => `<span class="etiqueta">${esc(t)}</span>`).join('')}</div>
        <a href="#" class="mt-auto stretched-link" data-i="${i}">Abrir e ler</a>
      </div></article></div>`).join('');
}

el.addEventListener('click', e => {
  const a = e.target.closest('[data-i]');
  if (!a) return;
  e.preventDefault();
  const p = posts[a.dataset.i];
  document.getElementById('mTitulo').textContent = p.titulo;
  const link = /^https?:\/\//.test(p.link || '') ? `<a class="btn btn-vinho mt-3" href="${esc(p.link)}" target="_blank" rel="noopener">Abrir o arquivo ou o link</a>` : '';
  document.getElementById('mCorpo').innerHTML =
    `<small class="text-muted">${fmt(p.created_at)}</small>` +
    (p.imagens || []).map(u => `<img class="img-fluid d-block my-3" src="${esc(u)}" alt="">`).join('') +
    `<div class="texto-post">${esc(p.texto)}</div>${link}`;
  bootstrap.Modal.getOrCreateInstance(document.getElementById('modalPost')).show();
});

carregar();
