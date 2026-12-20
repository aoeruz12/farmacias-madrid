p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Cambiar el contenedor del logo de centrado a esquina superior izquierda y agrandarlo ~40%
s = s.replace(
  '<div class="max-w-md mx-auto text-center relative z-10">',
  '<div class="max-w-md mx-auto relative z-10">'
)

# Reemplazar el logo centrado por logo grande a la izquierda
import re
s = re.sub(
  r'<img src="static/img/logos/logo-login\.png"[^>]*>',
  '<img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" class="h-22 sm:h-24 w-auto mb-3 ml-0">',
  s
)

# Ajustar el bloque "ENTRADA 2", "Bienvenido" y texto para que sigan centrados (si quieres que todo quede alineado a la izquierda, quitamos text-center)
s = s.replace(
  '<div class="inline-flex items-center gap-2 border border-white/30 rounded-full px-4 py-1 text-xs font-bold mb-3">',
  '<div class="inline-flex items-center gap-2 border border-white/30 rounded-full px-4 py-1 text-xs font-bold mb-3 mt-2">'
)

# 2) Asegurar que el logo tenga tamaño correcto (h-22 no existe por defecto en Tailwind, usar h-20/h-24 o style)
s = s.replace('class="h-22 sm:h-24 w-auto mb-3 ml-0"', 'class="w-auto mb-3 ml-0" style="height: 5.5rem;"')

open(p, "w", encoding="utf-8").write(s)
print("✅ Logo agrandado 40% y movido a la esquina superior izquierda")
