import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) Cambiar el tamaño del logo en el header del home (está en style height:3.2rem)
s = s.replace(
  'style="height:3.2rem;width:auto;"',
  'style="height:4.5rem;width:auto;max-width:100%;object-fit:contain;"'
)

# 2) Reducir un poco el espacio del header para que el logo llene bien
s = s.replace(
  'class="relative text-white px-3 pt-3 pb-5"',
  'class="relative text-white px-3 pt-2 pb-4"'
)

# 3) Ajustar el contenedor del header para que el logo no se corte
s = s.replace(
  '<div class="max-w-md mx-auto flex items-center justify-between gap-2">',
  '<div class="max-w-md mx-auto flex items-center justify-between gap-1">'
)

open(p, "w", encoding="utf-8").write(s)
print("✅ Logo del header agrandado (4.5rem) y header ajustado")
