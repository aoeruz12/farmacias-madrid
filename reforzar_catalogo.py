p = "index_v2.html"
s = open(p, encoding="utf-8").read()

js = """
<script id="fm-catalogo-robusto">
(function(){
  async function loadCatalogo(){
    const cat = document.getElementById('catalogo-list');
    const des = document.getElementById('destacados-list');
    if (!cat) return;
    try {
      const r = await fetch('/api/productos?limit=20', {cache:'no-store'});
      const data = await r.json();
      const items = data.productos || data.products || (Array.isArray(data) ? data : []);
      if (!items.length) return;
      const html = items.map(p => `
        <div class="card p-3 flex flex-col min-w-[150px] cursor-pointer" onclick="verFicha('${encodeURIComponent(p.nombre||'')}')">
          <div class="bg-slate-50 rounded-lg h-28 flex items-center justify-center mb-2">
            <img src="${p.imagen_principal||''}" class="max-h-24 object-contain" onerror="this.src='static/img/logos/logo-madrid.png'">
          </div>
          <span class="pill-green text-[10px] px-2 py-0.5 rounded-full w-max mb-1">En stock</span>
          <p class="text-xs font-black leading-snug mb-1 line-clamp-2">${p.nombre||''}</p>
          <p class="text-[10px] text-slate-500 mb-1">${p.principio_activo||''}</p>
          <p class="text-sm font-black text-[#092D62] mb-2">$${Number(p.precio_venta_mxn||0).toLocaleString('es-MX')} MXN</p>
          <button class="btn-blue text-xs py-1.5 flex items-center justify-center gap-1"><i data-lucide="shopping-cart" class="w-3.5 h-3.5"></i>Agregar</button>
        </div>`).join('');
      cat.innerHTML = html;
      if (des) des.innerHTML = html;
      if (window.lucide) lucide.createIcons();
    } catch(e) { console.error('catálogo:', e); }
  }
  document.addEventListener('DOMContentLoaded', loadCatalogo);
  window.addEventListener('load', loadCatalogo);
  setTimeout(loadCatalogo, 500);
})();
</script>
"""

if 'id="fm-catalogo-robusto"' not in s:
    s = s.replace("</body>", js + "\n</body>")
    open(p, "w", encoding="utf-8").write(s)
    print("✅ Catálogo reforzado")
else:
    print("ℹ️ Ya estaba")
