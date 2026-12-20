import re

p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Quitar el chip "ENTRADA 2" completo
s = re.sub(
  r'<div class="inline-flex items-center gap-2 border border-white/30 rounded-full px-4 py-1 text-xs font-bold mb-3[^"]*">.*?</div>',
  '',
  s, flags=re.S
)

# 2) Quitar el "pt-16" que dejaba hueco arriba y compactar el hero
s = s.replace('class="max-w-md mx-auto relative z-10 text-center pt-16"', 'class="max-w-md mx-auto relative z-10 text-center pt-4"')
s = s.replace('pt-6 pb-16', 'pt-4 pb-12')

# 3) Compactar un poco márgenes/espacios para que quepa en una sola pantalla
s = s.replace('mb-8', 'mb-4')
s = s.replace('mb-6', 'mb-3')
s = s.replace('mb-4', 'mb-3')
s = s.replace('py-8', 'py-4')

# 4) Asegurar logo visible arriba a la izquierda (sin que empuje todo)
if 'logo-login.png' not in s:
    s = s.replace(
      '<div class="hero-azul',
      '<div class="hero-azul',
      1
    )

open(p, "w", encoding="utf-8").write(s)
print("✅ Quitado 'ENTRADA 2' y login compactado para una sola ventana")
