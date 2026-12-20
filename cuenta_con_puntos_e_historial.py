import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) Quitar sección de donaciones del home si quedó
s = re.sub(r'<!-- DONACIONES \(en Mi Cuenta\) -->.*?</section>', '', s, flags=re.S)
s = re.sub(r'<section[^>]*id="cuenta-donaciones"[^>]*>.*?</section>', '', s, flags=re.S)

# 2) Crear la tarjeta de Mi Cuenta con puntos, historial y donaciones
cuenta = '''
<!-- MI CUENTA -->
<section id="mi-cuenta" class="max-w-6xl mx-auto px-4 py-6">
  <div class="flex items-center gap-2 mb-1">
    <span class="w-1.5 h-6 bg-[#F5B914] rounded"></span>
    <h2 class="text-xl font-black">Mi Cuenta</h2>
  </div>
  <p class="text-sm text-slate-500 mb-4">Tus puntos Saturno, historial y donaciones</p>

  <!-- Tarjeta de puntos -->
  <div class="rounded-2xl p-5 bg-white border-2 border-[#F5B914] shadow-xl mb-4">
    <div class="flex items-center justify-between mb-2">
      <h3 class="text-lg font-black text-[#092D62]">Saturnos acumulados</h3>
      <span class="text-2xl font-black text-[#079B78]" id="puntos-total">0</span>
    </div>
    <p class="text-xs text-slate-500 mb-3">Gana Saturnos con cada compra. Sube de nivel (Anillo → Tormenta → Titán) para multiplicar tus puntos.</p>
    <div class="grid grid-cols-3 gap-2 text-center text-[11px]">
      <div class="bg-slate-50 rounded-xl p-2">
        <p class="font-black text-[#092D62]">1x</p>
        <p class="text-slate-500">Saturno Anillo</p>
      </div>
      <div class="bg-slate-50 rounded-xl p-2">
        <p class="font-black text-[#F5B914]">1.5x</p>
        <p class="text-slate-500">Saturno Tormenta</p>
      </div>
      <div class="bg-slate-50 rounded-xl p-2">
        <p class="font-black text-[#1c1c1c]">2x</p>
        <p class="text-slate-500">Saturno Titán</p>
      </div>
    </div>
  </div>

  <!-- Historial de puntos -->
  <div class="rounded-2xl p-5 bg-white border border-slate-200 shadow-xl mb-4">
    <h3 class="text-lg font-black text-[#092D62] mb-2">Historial de puntos</h3>
    <div id="historial-puntos" class="text-xs text-slate-600 space-y-2">
      <p class="text-slate-400">Aún no tienes movimientos de Saturnos.</p>
    </div>
  </div>

  <!-- Donaciones -->
  <div class="rounded-2xl p-5 bg-white border-2 border-[#F5B914] shadow-xl">
    <h3 class="text-lg font-black text-[#092D62] mb-1">Donaciones</h3>
    <p class="text-xs text-slate-500 mb-3">Apoya a pacientes que lo necesitan y recibe una tarjeta especial de agradecimiento.</p>
    <a href="https://wa.me/527751450221?text=Quiero%20hacer%20una%20donaci%C3%B3n%20de%20medicamento%20de%20especialidad" target="_blank"
       class="btn-gold px-5 py-3 text-sm inline-flex items-center gap-2">
      Donar ahora <i data-lucide="heart" class="w-4 h-4"></i>
    </a>
  </div>
</section>
'''

# Insertar la sección de Mi Cuenta antes del footer
if 'id="mi-cuenta"' not in s:
    s = s.replace('<!-- FOOTER -->', cuenta + '\n<!-- FOOTER -->')

# 3) El botón "Mi Cuenta" del nav inferior debe llevar a #mi-cuenta
s = s.replace(
  '<a href="#" class="flex flex-col items-center text-[10px]"><i data-lucide="user" class="w-5 h-5"></i>Mi Cuenta</a>',
  '<a href="#mi-cuenta" class="flex flex-col items-center text-[10px]"><i data-lucide="user" class="w-5 h-5"></i>Mi Cuenta</a>'
)

open(p, "w", encoding="utf-8").write(s)
print("✅ Sección Mi Cuenta con puntos, historial y donaciones creada")
