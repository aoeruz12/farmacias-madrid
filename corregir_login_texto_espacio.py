import re

p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Cambiar el título "Bienvenido" por el de medicamentos
s = re.sub(
  r'<h1[^>]*>.*?</h1>',
  '<h1 class="text-2xl font-black mb-1 text-center">Medicamentos de especialidad y hospitalarios</h1>',
  s, count=1
)

# 2) Cambiar el subtítulo si dice "Elige cómo..." por algo acorde
s = s.replace(
  'Elige cómo quieres ingresar y accede a los mejores precios de especialidad en México.',
  'Accede a los mejores precios de especialidad y hospitalarios en México.'
)

# 3) Dar más aire abajo: separar "Ingresa con", redes y footer
s = s.replace('o continúa con', 'o continúa con')
s = s.replace('Ingresa con', 'Ingresa con')
# Añadir márgenes a los bloques
s = s.replace(
  '<div class="flex items-center gap-2 mb-2">',
  '<div class="flex items-center gap-2 mt-2 mb-2">'
)

# 4) Espaciado inferior del footer
s = s.replace(
  'Alta especialidad · Atención confiable · Logística express',
  'Alta especialidad · Atención confiable · Logística express'
)

# 5) Quitar el slogan minúsculo: si el logo tiene slogan chico, solo mostrar cápsula+MADRID
# En login.html, usar logo-madrid.png (sin slogan) o mantener logo-login.png pero más grande
s = s.replace('static/img/logos/logo-login.png', 'static/img/logos/logo-madrid.png')
s = s.replace('style="height:6.5rem;width:auto;"', 'style="height:5.5rem;width:auto;"')

# 6) Dar padding inferior al main y separar los iconos del footer
s = s.replace('<main class="px-3 -mt-3 pb-8 w-full">', '<main class="px-3 -mt-3 pb-12 w-full">')
s = s.replace('<main class="px-3 -mt-4 pb-8 w-full">', '<main class="px-3 -mt-4 pb-12 w-full">')
s = s.replace('<main class="px-3 -mt-3 pb-2 w-full">', '<main class="px-3 -mt-3 pb-12 w-full">')

# 7) Ajustar el espaciado de las redes sociales y el footer
s = s.replace('<div class="grid grid-cols-3 gap-4 mt-3 mb-4 text-center">', '<div class="grid grid-cols-3 gap-4 mt-2 mb-6 text-center">')
s = s.replace('<div class="grid grid-cols-3 gap-2 mt-3 mb-4 text-center">', '<div class="grid grid-cols-3 gap-2 mt-2 mb-6 text-center">')

open(p, "w", encoding="utf-8").write(s)
print("✅ Título cambiado a medicamentos, slogan minúsculo quitado y espacio inferior ajustado")
