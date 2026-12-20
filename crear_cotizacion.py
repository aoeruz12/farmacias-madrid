html = '''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Solicita tu cotización — Farmacias Madrid</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<script src="https://unpkg.com/lucide@latest"></script>
<style>
  body { font-family:'Inter',sans-serif; background:#F4F7FB; color:#092D62; height:100dvh; overflow:hidden; display:flex; flex-direction:column; margin:0; }
  .hero-azul { background: radial-gradient(circle at 85% 30%, rgba(8,121,201,.45), transparent 55%), linear-gradient(180deg,#092D62 0%,#0757A6 65%,#0879C9 100%); clip-path: ellipse(130% 100% at 50% 0%); }
  .card { border-radius:1.25rem; box-shadow:0 8px 28px rgba(9,45,98,.18); background:#fff; }
  .btn-blue { background:linear-gradient(135deg,#0757A6,#0879C9); color:#fff; font-weight:800; border-radius:9999px; }
  .btn-gold { background:#F5B914; color:#092D62; font-weight:800; border-radius:9999px; }
</style>
</head>
<body>
  <div class="hero-azul text-white px-4 pt-4 pb-6 shrink-0">
    <div class="max-w-md mx-auto flex flex-col items-center">
      <a href="index_v2.html" class="absolute top-4 left-4 inline-flex items-center gap-1 bg-white/90 text-[#092D62] text-xs font-bold px-3 py-1.5 rounded-full shadow">
        <i data-lucide="chevron-left" class="w-4 h-4"></i> Volver
      </a>
      <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" style="height:5rem;width:auto;" class="mb-2">
      <h1 class="text-base font-black leading-tight text-center">Solicita tu cotización</h1>
      <div class="w-10 h-1 bg-[#F5B914] rounded mx-auto mt-2"></div>
    </div>
  </div>

  <main class="flex-1 flex flex-col justify-evenly px-3 py-2 overflow-hidden">
    <div class="max-w-md w-full mx-auto flex flex-col gap-2">
      <div class="card p-3 flex flex-col gap-2">
        <input id="nombre" placeholder="Nombre completo" class="border rounded-xl px-3 py-2 text-xs">
        <input id="tel" type="tel" placeholder="Teléfono / WhatsApp" class="border rounded-xl px-3 py-2 text-xs">
        <input id="producto" placeholder="Medicamento o producto que necesitas" class="border rounded-xl px-3 py-2 text-xs">
        <input id="cantidad" type="number" placeholder="Cantidad" class="border rounded-xl px-3 py-2 text-xs">
        <textarea id="notas" placeholder="Notas (presentación, dosis, etc.)" class="border rounded-xl px-3 py-2 text-xs" rows="2"></textarea>
      </div>
      <button onclick="enviarCotizacion()" class="btn-blue py-2.5 text-xs">Enviar cotización</button>
      <p class="text-[10px] text-slate-500 text-center">Al enviar, abriremos WhatsApp con tu solicitud para que un asesor te atienda.</p>
    </div>

    <div class="text-center">
      <p class="text-[10px] font-black">Farmacias Madrid © 2024</p>
      <p class="text-[9px] text-slate-500">Alta especialidad · Atención confiable · Logística express</p>
      <div class="w-5 h-0.5 bg-[#F5B914] rounded mx-auto mt-1"></div>
    </div>
  </main>

  <script>
    lucide.createIcons();
    function enviarCotizacion() {
      const nombre = document.getElementById('nombre').value.trim();
      const tel = document.getElementById('tel').value.trim();
      const producto = document.getElementById('producto').value.trim();
      const cantidad = document.getElementById('cantidad').value.trim();
      const notas = document.getElementById('notas').value.trim();

      if (!nombre || tel.length < 10 || !producto) {
        alert('Completa nombre, teléfono y producto');
        return;
      }

      const msg = `Hola, quiero una cotización:\\nNombre: ${nombre}\\nTeléfono: ${tel}\\nProducto: ${producto}\\nCantidad: ${cantidad || '1'}\\nNotas: ${notas || '-'}`;
      window.location.href = 'https://wa.me/527751450221?text=' + encodeURIComponent(msg);
    }
  </script>
</body>
</html>'''
open("cotizacion.html", "w", encoding="utf-8").write(html)
print("✅ cotizacion.html creada con el flow del login")
