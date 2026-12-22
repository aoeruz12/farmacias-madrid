import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# Quitar scripts viejos aislados que puedan estar chocando
s = re.sub(r'<script id="fm-render-aislado">.*?</script>', '', s, flags=re.S)
s = re.sub(r'<script id="fm-render-aislado">.*?</script>', '', s, flags=re.S)

js = """
<script id="fm-productos-visible">
(function(){
  function esc(t){ return String(t||'').replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }

  function tarjeta(p){
    const nombre = esc(p.nombre || '');
    const img = esc(p.imagen_principal || p.imagen_catalogo || '');
    const precio = Number(p.precio_venta_mxn || p.precio_particular || p.precio_lista || 0).toLocaleString('es-MX');
    const principio = esc(p.principio_activo || '');
    const nombreJs = encodeURIComponent(p.nombre || '').replace(/'/g, '%27');
    return '<div class="card p-3 flex flex-col min-w-[150px] cursor-pointer" onclick="verFicha(\\'' + nombreJs + '\\')">' +
      '<div class="bg-slate-50 rounded-lg h-28 flex items-center justify-center mb-2">' +
      '<img src="' + img + '" class="max-h-24 object-contain" onerror="this.src=\\'static/img/logos/logo-madrid.png\\'">' +
      '</div>' +
      '<span class="pill-green text-[10px] px-2 py-0.5 rounded-full w-max mb-1">En stock</span>' +
      '<p class="text-xs font-black leading-snug mb-1 line-clamp-2">' + nombre + '</p>' +
      '<p class="text-[10px] text-slate-500 mb-1">' + principio + '</p>' +
      '<p class="text-sm font-black text-[#092D62] mb-2">$' + precio + ' MXN</p>' +
      '<button class="btn-blue text-xs py-1.5 flex items-center justify-center gap-1"><i data-lucide="shopping-cart" class="w-3.5 h-3.5"></i>Agregar</button>' +
      '</div>';
  }

  async function cargar(){
    const cat = document.getElementById('catalogo-list');
    const des = document.getElementById('destacados-list');
    const msg = '<p style="font-size:12px;color:#092D62;padding:8px;">Cargando productos...</p>';
    if (cat) cat.innerHTML = msg;
    if (des) des.innerHTML = msg;

    try {
      const res = await fetch('/api/productos?limit=20&t=' + Date.now());
      if (!res.ok) throw new Error('HTTP ' + res.status);
      const data = await res.json();
      const items = Array.isArray(data.productos) ? data.productos : (Array.isArray(data) ? data : []);
      if (!items.length) {
        const vacio = '<p style="font-size:12px;color:#b00;padding:8px;">La API devolvió 0 productos</p>';
        if (cat) cat.innerHTML = vacio;
        if (des) des.innerHTML = vacio;
        return;
      }
      const html = items.map(tarjeta).join('');
      if (cat) cat.innerHTML = html;
      if (des) des.innerHTML = html;
      if (window.lucide) lucide.createIcons();
    } catch(e) {
      const err = '<p style="font-size:12px;color:#b00;padding:8px;">Error JS: ' + esc(e.message || e) + '</p>';
      if (cat) cat.innerHTML = err;
      if (des) des.innerHTML = err;
    }
  }

  document.addEventListener('DOMContentLoaded', cargar);
  window.addEventListener('load', cargar);
  setTimeout(cargar, 700);
})();
</script>
"""

if 'id="fm-productos-visible"' not in s:
    s = s.replace("</body>", js + "\n</body>")
    open(p, "w", encoding="utf-8").write(s)
    print("✅ Render visible agregado")
else:
    print("ℹ️ Ya estaba")
