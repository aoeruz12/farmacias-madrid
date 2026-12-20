import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) Quitar la sección de donaciones del home
s = re.sub(r'<!-- DONACIONES \(tarjeta blanca aparte\) -->.*?</section>', '', s, flags=re.S)
# Por si quedó con otro comentario o etiqueta
s = re.sub(r'<section[^>]*id="donaciones"[^>]*>.*?</section>', '', s, flags=re.S)

# 2) Dejar solo la sección de monederos Saturno (ya está bien)
# Asegurar que no quede el bloque de donaciones dentro de monederos
s = re.sub(r'<!-- Donaciones -->.*?</div>\s*</div>\s*</div>', '', s, flags=re.S)
s = re.sub(r'<div class="rounded-2xl p-5 bg-gradient-to-r from-\[#092D62\].*?</section>', '</section>', s, flags=re.S)

# 3) Insertar bloque de Donaciones dentro de "Mi Cuenta" (al final del body, oculto hasta abrir cuenta)
donaciones_cuenta = '''
<!-- DONACIONES (en Mi Cuenta) -->
<section id="cuenta-donaciones" class="hidden max-w-6xl mx-auto px-4 py-6">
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

  <div class="mt-6 rounded-2xl p-6 bg-white border-2 border-[#F5B914] shadow-xl text-center max-w-md mx-auto">
    <img src="static/img/logos/logo-madrid.png" class="h-10 mx-auto mb-3" alt="Farmacias Madrid">
    <h4 class="text-lg font-black text-[#092D62] mb-1">Gracias por tu donación</h4>
    <p class="text-xs text-slate-500">Tu apoyo ayuda a pacientes que lo necesitan. Recibe esta tarjeta especial como agradecimiento.</p>
  </div>
</section>
'''

if 'id="cuenta-donaciones"' not in s:
    s = s.replace('</body>', donaciones_cuenta + '\n</body>')

# 4) Agregar enlace en el nav inferior "Mi Cuenta" para mostrar donaciones al darle clic
s = s.replace(
  '<a href="#" class="flex flex-col items-center text-[10px]"><i data-lucide="user" class="w-5 h-5"></i>Mi Cuenta</a>',
  '<a href="#cuenta-donaciones" onclick="mostrarDonaciones()" class="flex flex-col items-center text-[10px]"><i data-lucide="user" class="w-5 h-5"></i>Mi Cuenta</a>'
)

# 5) Función para mostrar la sección de donaciones al ir a Mi Cuenta
extra_js = '''
<script>
  function mostrarDonaciones() {
    const sec = document.getElementById('cuenta-donaciones');
    if (sec) {
      sec.classList.remove('hidden');
      sec.scrollIntoView({ behavior: 'smooth' });
    }
  }
</script>
'''
if 'mostrarDonaciones' not in s:
    s = s.replace('</body>', extra_js + '\n</body>')

open(p, "w", encoding="utf-8").write(s)
print("✅ Donaciones quitadas del home y movidas a Mi Cuenta")
