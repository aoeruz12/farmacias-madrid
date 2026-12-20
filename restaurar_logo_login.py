p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Insertar el logo al inicio del hero si no está o quedó invisible
if 'logo-login.png' not in s:
    s = s.replace(
      '<div class="hero-azul',
      '''<div class="absolute top-4 left-4 z-30">
        <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" style="height:6rem;width:auto;">
      </div>
      <div class="hero-azul''',
      1
    )

# 2) Si existe pero está oculto o con clase rara, forzar visibilidad
s = s.replace('class="w-auto mb-3 ml-0"', 'style="height:6rem;width:auto;"')
s = s.replace('class="w-auto"', 'style="height:6rem;width:auto;"')

open(p, "w", encoding="utf-8").write(s)
print("✅ Logo restaurado visible arriba a la izquierda")
