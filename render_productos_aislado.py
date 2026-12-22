p = "index_v2.html"
s = open(p, encoding="utf-8").read()

js = """
<script id="fm-render-aislado">
(function(){
  function tarjeta(p){
    const nombre = p.nombre || '';
    const img = p.imagen_principal || p.imagen_catalogo || '';
    const precio = Number(p.precio_venta_mxn || p.precio_particular || p.precio_lista || 0).toLocaleString('es-MX');
    return `<div class="card p-3 flex flex-col min-w-[150px] cursor-pointer" onclick="verFicha('${encodeURIComponent(nombre)}')">
      <div class="bg-slate-50 rounded-lg h-28 flex items-center justify-center mb-2">
        <img src="${img}" class="max-h-24 object-contain" onerror="this.src='static/img/logos/logo-madrid.png'">
      </div>
      <span class="pill-green text-[10px] px-2 py-0.5 rounded-full w-max mb-1">En stock</span>
      <p class="text-xs font-black leading-snug mb-1 line-clamp-2">${nombre}</p>
      <p class="text-[10px] text-slate-500 mb-1">${p.principio_activo||''}</p>
      <p class="text-sm font-black text-[#092D62] mb-2">$${precio} MXN</p>
      <button class="btn-blue text-xs py-1.5 flex items-center justify-center gap-1"><i data-lucide="shopping-cart" class="w-3.5 h-3.5"></i>Agregar</button>
    </div>`;
  }

  async function pintar(){
    const cat = document.getElementById('catalogo-list');
    const des = document.getElementById('destacados-list');
    console.log('Pintando productos...', {cat:!!cat, des:!!des});
    if (!cat && !des) return;
    try {
      const r = await fetch('/api/productos?limit=20&_=' + Date.now(), {cache:'no-store'});
      const data = await r.json();
      const items = data.productos || data.products || (Array.isArray(data) ? data : []);
      console.log('Items recibidos:', items.length);
      if (!items.length) return;
      const html = items.map(tarjeta).join('');
      if (cat) cat.innerHTML = html;
      if (des) des.innerHTML = html;
      if (window.lucide) lucide.createIcons();
    } catch(e) { console.error('Error pintando productos:', e); }
  }

  // Ejecutar cuando el DOM esté listo y de nuevo por si acaso
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', pintar);
  } else {
    pintar();
  }
  window.addEventListener('load', pintar);
  setTimeout(pintar, 600);
})();
</script>
"""

# Quitar cualquier script aislado previo
import re
s = re.sub(r'<script id="fm-render-aislado">.*?</script>', '', s, flags=re.S)
s = s.replace("</body>", js + "\n</body>")
open(p, "w", encoding="utf-8").write(s)
print("✅ Script aislado de productos insertado")
