import re

p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Quitar el logo de su posición actual (dentro del contenedor centrado)
s = re.sub(r'<img[^>]*src="static/img/logos/logo-login\.png"[^>]*>', '', s)

# 2) Quitar el centrado del contenedor principal del hero para permitir logo a la izq y texto centrado
s = s.replace(
  '<div class="max-w-md mx-auto relative z-10">',
  '<div class="max-w-md mx-auto relative z-10">'
)

# 3) Insertar el logo grande en la esquina superior izquierda del hero, antes del bloque de ENTRADA 2
logo_izq = '''
      <div class="absolute -top-2 -left-2 sm:left-0 z-20">
        <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" class="w-auto" style="height: 6.5rem;">
      </div>
'''
# Insertar el logo justo después de abrir el div del hero
s = s.replace(
  '<div class="hero-azul text-white pt-6 pb-16 px-4 relative overflow-hidden w-full">',
  '<div class="hero-azul text-white pt-6 pb-16 px-4 relative overflow-hidden w-full">\n' + logo_izq
)

# 4) Asegurar que los textos (ENTRADA 2, Bienvenido, subtítulo) sigan centrados
s = s.replace(
  '<div class="max-w-md mx-auto relative z-10">',
  '<div class="max-w-md mx-auto relative z-10 text-center pt-16">'
)

open(p, "w", encoding="utf-8").write(s)
print("✅ Logo grande en esquina superior izquierda; Bienvenido y textos centrados")
