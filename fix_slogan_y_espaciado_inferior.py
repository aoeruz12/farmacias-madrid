p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Logo un poco más grande para que se lea el slogan (de 5.5rem a 6.5rem aprox)
s = s.replace('style="height:5.5rem;width:auto;"', 'style="height:6.5rem;width:auto;"')
s = s.replace('style="height:4.2rem;width:auto;"', 'style="height:6.5rem;width:auto;"')

# 2) Dar respiro abajo del bloque de redes y separar footer
s = s.replace('Ingresa con', 'Ingresa con')

# 3) Separar la sección de redes y footer con margen inferior y superior
s = s.replace(
  '<div class="grid grid-cols-3 gap-4 mb-2 text-center">',
  '<div class="grid grid-cols-3 gap-4 mt-3 mb-4 text-center">'
)
s = s.replace(
  '<div class="grid grid-cols-3 gap-2 mb-2 text-center">',
  '<div class="grid grid-cols-3 gap-2 mt-3 mb-4 text-center">'
)

# 4) Footer con margen superior y padding inferior
s = s.replace(
  '<p class="text-center text-xs font-bold text-[#092D62]">Farmacias Madrid © 2024</p>',
  '<p class="text-center text-xs font-bold text-[#092D62] mt-4">Farmacias Madrid © 2024</p>'
)
s = s.replace(
  '<p class="text-center text-[11px] text-slate-500">Alta especialidad · Atención confiable · Logística express</p>',
  '<p class="text-center text-[11px] text-slate-500 mb-4">Alta especialidad · Atención confiable · Logística express</p>'
)

# 5) Asegurar padding bottom en el main para que no se pegue al borde
s = s.replace('<main class="px-3 -mt-3 pb-2 w-full">', '<main class="px-3 -mt-3 pb-8 w-full">')
s = s.replace('<main class="px-3 -mt-4 pb-2 w-full">', '<main class="px-3 -mt-4 pb-8 w-full">')

open(p, "w", encoding="utf-8").write(s)
print("✅ Slogan más grande y espaciado inferior corregido")
