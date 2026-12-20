import re

p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Quitar el logo absoluto que se encima (si está en position absolute)
s = re.sub(r'<div class="absolute[^"]*">\s*<img[^>]*logo-login\.png[^>]*>\s*</div>', '', s, flags=re.S)

# 2) Insertar el logo en flujo normal arriba a la izquierda, dentro del hero
s = s.replace(
  '<div class="hero-azul text-white pt-4 pb-12 px-4 relative overflow-hidden w-full">',
  '''<div class="hero-azul text-white pt-4 pb-8 px-4 relative overflow-hidden w-full">
    <div class="max-w-md mx-auto">
      <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" style="height:5rem;width:auto;" class="mb-3">
    </div>'''
)

# 3) Quitar cualquier otro logo duplicado dentro del hero
s = re.sub(r'<div class="flex justify-center[^"]*">\s*<img[^>]*logo-login\.png[^>]*>\s*</div>', '', s, flags=re.S)

# 4) Compactar tarjetas Clínicas y Particulares (menos padding, texto más chico)
s = s.replace('class="card btn-clinicas relative block p-5 mb-4"', 'class="card btn-clinicas relative block p-4 mb-3"')
s = s.replace('class="card btn-particulares block p-5 mb-6"', 'class="card btn-particulares block p-4 mb-4"')
s = s.replace('text-lg font-black leading-tight', 'text-base font-black leading-tight')
s = s.replace('text-sm font-bold text-[#F5B914]', 'text-xs font-bold text-[#F5B914]')
s = s.replace('text-xs text-white/80', 'text-[11px] text-white/80')
s = s.replace('w-14 h-14 rounded-full', 'w-12 h-12 rounded-full')
s = s.replace('w-8 h-8', 'w-6 h-6')
s = s.replace('w-10 h-10 rounded-full', 'w-8 h-8 rounded-full')
s = s.replace('w-5 h-5', 'w-4 h-4')

# 5) Ajustar el texto de bienvenida para que no se encime (sin pt-16)
s = s.replace('class="max-w-md mx-auto relative z-10 text-center pt-4"', 'class="max-w-md mx-auto relative z-10 text-center pt-2"')
s = s.replace('<h1 class="text-3xl font-black mb-2">Bienvenido</h1>', '<h1 class="text-2xl font-black mb-1">Bienvenido</h1>')

open(p, "w", encoding="utf-8").write(s)
print("✅ Logo en flujo normal + botones Clínicas/Particulares más chicos")
