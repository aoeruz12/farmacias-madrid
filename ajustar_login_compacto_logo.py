import re

p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Quitar el bloque del logo actual y reinsertarlo más grande arriba izquierda
s = re.sub(r'<img[^>]*logo-login\.png[^>]*>', '', s)

# 2) Hero más compacto
s = re.sub(
  r'<div class="hero-azul[^"]*">',
  '<div class="hero-azul text-white pt-2 pb-6 px-4 relative overflow-hidden">',
  s, count=1
)

# 3) Insertar logo grande justo al inicio del hero
logo_html = '''
  <div class="flex items-center justify-start mb-2">
    <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" style="height:5.5rem;width:auto;">
  </div>'''

idx = s.find('<div class="hero-azul')
if idx != -1:
    end_tag = s.find('>', idx) + 1
    s = s[:end_tag] + logo_html + s[end_tag:]

# 4) Compactar main y todo para una ventana
s = s.replace('<main class="px-3 -mt-8 pb-8 w-full">', '<main class="px-3 -mt-4 pb-2 w-full">')
s = s.replace('<main class="px-3 -mt-4 pb-2 w-full">', '<main class="px-3 -mt-3 pb-2 w-full">')
s = s.replace('px-4 py-3', 'px-3 py-1.5')
s = s.replace('py-8', 'py-2')
s = s.replace('mb-8', 'mb-2')
s = s.replace('mb-6', 'mb-2')
s = s.replace('mb-4', 'mb-1.5')
s = s.replace('mb-3', 'mb-1.5')
s = s.replace('p-5', 'p-3')
s = s.replace('p-4', 'p-3')

# 5) Tarjetas más chicas
s = s.replace('text-lg font-black', 'text-sm font-black')
s = s.replace('text-sm font-bold', 'text-xs font-bold')
s = s.replace('w-14 h-14', 'w-10 h-10')
s = s.replace('w-12 h-12', 'w-9 h-9')
s = s.replace('w-10 h-10', 'w-8 h-8')
s = s.replace('w-8 h-8', 'w-6 h-6')
s = s.replace('w-5 h-5', 'w-4 h-4')
s = s.replace('gap-4', 'gap-2')
s = s.replace('gap-3', 'gap-2')

# 6) Altura total sin scroll
s = s.replace('min-height:100dvh; overflow:hidden;', 'min-height:100dvh;')
s = s.replace('min-height:100vh;', 'min-height:100dvh;')

open(p, "w", encoding="utf-8").write(s)
print("✅ Logo más grande arriba izquierda, hero y contenido compactados para una ventana")
