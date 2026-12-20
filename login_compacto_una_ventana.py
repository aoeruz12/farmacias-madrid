import re

p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Quitar cualquier logo que esté en flujo o absoluto dentro del hero
s = re.sub(r'<img[^>]*logo-login\.png[^>]*>', '', s)
s = re.sub(r'<div class="absolute[^"]*">\s*</div>', '', s, flags=re.S)

# 2) Compactar tamaños globales
s = s.replace('px-4 py-8', 'px-3 py-3')
s = s.replace('px-4 py-4', 'px-3 py-2')
s = s.replace('py-8', 'py-3')
s = s.replace('py-6', 'py-2')
s = s.replace('py-5', 'py-2')
s = s.replace('p-5', 'p-3')
s = s.replace('p-4', 'p-3')
s = s.replace('mb-8', 'mb-3')
s = s.replace('mb-6', 'mb-2')
s = s.replace('mb-4', 'mb-2')
s = s.replace('mb-3', 'mb-1.5')
s = s.replace('mt-2', 'mt-1')
s = s.replace('pt-8', 'pt-3')
s = s.replace('pb-16', 'pb-6')
s = s.replace('pt-6', 'pt-2')
s = s.replace('pb-12', 'pb-6')
s = s.replace('h-16', 'h-12')
s = s.replace('w-14 h-14', 'w-10 h-10')
s = s.replace('w-12 h-12', 'w-9 h-9')
s = s.replace('w-10 h-10', 'w-8 h-8')
s = s.replace('text-3xl', 'text-2xl')
s = s.replace('text-lg', 'text-sm')
s = s.replace('text-base', 'text-sm')
s = s.replace('gap-4', 'gap-2')
s = s.replace('text-xs', 'text-[10px]')
s = s.replace('text-sm', 'text-xs')

# 3) Insertar el logo visible arriba a la izquierda (flujo normal, no absolute)
if 'logo-login.png' not in s:
    s = s.replace(
      '<div class="hero-azul',
      '''<div class="hero-azul'''
    )
    # meter logo dentro del hero, al inicio
    idx = s.find('<div class="hero-azul')
    if idx != -1:
        end_hero = s.find('>', idx) + 1
        s = s[:end_hero] + '''
    <div class="max-w-md mx-auto px-3 pt-3">
      <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" style="height:4.2rem;width:auto;">
    </div>''' + s[end_hero:]

# 4) Ajustar el contenedor principal a 100dvh sin scroll
s = s.replace('min-height:100dvh;', 'height:100dvh; overflow:hidden;')
s = s.replace('min-height:100vh;', 'height:100dvh; overflow:hidden;')
s = s.replace('<main class="px-3 -mt-8 pb-8 w-full">', '<main class="px-3 -mt-4 pb-2 w-full">')
s = s.replace('<main class="px-4 -mt-10 pb-10">', '<main class="px-3 -mt-4 pb-2 w-full">')
s = s.replace('<main class="flex-1 px-4 py-3 flex flex-col items-center">', '<main class="flex-1 px-3 py-2 flex flex-col items-center">')

open(p, "w", encoding="utf-8").write(s)
print("✅ Logo visible arriba izquierda + login compactado a una sola ventana")
