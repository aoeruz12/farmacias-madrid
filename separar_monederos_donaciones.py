import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# Reemplazar toda la sección de monederos/donaciones por dos bloques separados
patron = r'<!-- MONEDEROS SATURNO -->.*?</section>'
nuevo = '''
<!-- MONEDEROS SATURNO (3 niveles) -->
<section id="monederos" class="max-w-6xl mx-auto px-4 py-6">
  <div class="flex items-center gap-2 mb-1">
    <span class="w-1.5 h-6 bg-[#F5B914] rounded"></span>
    <h2 class="text-xl font-black">Monederos Saturno</h2>
  </div>
  <p class="text-sm text-slate-500 mb-4">Elige tu nivel y gana recompensas en cada compra</p>

  <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
    <!-- Saturno Anillo (base azul+blanco) -->
    <div class="rounded-2xl p-5 text-center shadow-lg bg-gradient-to-b from-[#092D62] to-[#0757A6] text-white border-b-4 border-[#F5B914]">
      <div class="text-3xl mb-2">🪐</div>
      <h3 class="text-lg font-black">Saturno Anillo</h3>
      <p class="text-xs text-white/70 mb-2">El inicio de tu órbita</p>
      <p class="text-2xl font-black text-[#F5B914]">1x</p>
      <p class="text-[11px] text-white/70 mt-2">Gana 1 Saturno por compra.</p>
    </div>
    <!-- Saturno Tormenta (dorado) -->
    <div class="rounded-2xl p-5 text-center shadow-lg bg-gradient-to-b from-[#F5B914] to-[#d99f00] text-[#092D62] border-b-4 border-[#092D62]">
      <div class="text-3xl mb-2">🌪️</div>
      <h3 class="text-lg font-black">Saturno Tormenta</h3>
      <p class="text-xs text-[#092D62]/70 mb-2">Más peso en cada compra</p>
      <p class="text-2xl font-black">1.5x</p>
      <p class="text-[11px] text-[#092D62]/70 mt-2">Tus Saturnos valen 50% más.</p>
    </div>
    <!-- Saturno Titán (negro mate) -->
    <div class="rounded-2xl p-5 text-center shadow-lg bg-[#1c1c1c] text-white border-b-4 border-[#F5B914]">
      <div class="text-3xl mb-2">👑</div>
      <h3 class="text-lg font-black">Saturno Titán</h3>
      <p class="text-xs text-white/60 mb-2">El máximo poder de recompensa</p>
      <p class="text-2xl font-black text-[#F5B914]">2x</p>
      <p class="text-[11px] text-white/60 mt-2">Duplica tus Saturnos en cada compra.</p>
    </div>
  </div>
</section>

<!-- DONACIONES (tarjeta blanca aparte) -->
<section id="donaciones" class="max-w-6xl mx-auto px-4 py-6">
  <div class="flex items-center gap-2 mb-1">
    <span class="w-1.5 h-6 bg-[#F5B914] rounded"></span>
    <h2 class="text-xl font-black">Donaciones</h2>
  </div>
  <p class="text-sm text-slate-500 mb-4">Apoya a pacientes que lo necesitan</p>

  <div class="rounded-2xl p-5 bg-white border-2 border-[#F5B914] shadow-xl flex flex-col md:flex-row items-center justify-between gap-4">
    <div class="text-center md:text-left">
      <h3 class="text-lg font-black text-[#092D62]">Haz una donación de especialidad</h3>
      <p class="text-xs text-slate-500">Recibe una tarjeta especial de agradecimiento por tu apoyo.</p>
    </div>
    <a href="https://wa.me/527751450221?text=Quiero%20hacer%20una%20donaci%C3%B3n%20de%20medicamento%20de%20especialidad" target="_blank"
       class="btn-gold px-5 py-3 text-sm inline-flex items-center gap-2">
      Donar ahora <i data-lucide="heart" class="w-4 h-4"></i>
    </a>
  </div>

  <!-- Tarjeta de agradecimiento -->
  <div class="mt-6 rounded-2xl p-6 bg-white border-2 border-[#F5B914] shadow-xl text-center max-w-md mx-auto">
    <img src="static/img/logos/logo-madrid.png" class="h-10 mx-auto mb-3" alt="Farmacias Madrid">
    <h4 class="text-lg font-black text-[#092D62] mb-1">Gracias por tu donación</h4>
    <p class="text-xs text-slate-500">Tu apoyo ayuda a pacientes que lo necesitan. Recibe esta tarjeta especial como agradecimiento.</p>
  </div>
</section>
'''

s2, n = re.subn(patron, nuevo, s, flags=re.S)
print("Bloques reemplazados:", n)

open(p, "w", encoding="utf-8").write(s2)
print("✅ Niveles Saturno y Donaciones separados con tarjeta blanca")
