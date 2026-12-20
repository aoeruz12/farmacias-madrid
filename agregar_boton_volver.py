import re

archivos = ["crear_cuenta.html", "login_particular.html", "registro_mayoreo.html"]

boton = '''
  <div class="absolute top-4 left-4 z-20">
    <a href="login.html" class="inline-flex items-center gap-1 bg-white/90 text-[#092D62] text-xs font-bold px-3 py-1.5 rounded-full shadow">
      <i data-lucide="chevron-left" class="w-4 h-4"></i> Volver
    </a>
  </div>
'''

for p in archivos:
    s = open(p, encoding="utf-8").read()

    # Insertar el botón justo después de abrir el body, dentro de un contenedor relative
    if 'href="login.html"' not in s:
        s = s.replace('<body>', '<body class="relative">')
        s = s.replace('<body class="relative">', '<body class="relative">' + boton, 1)

    # Asegurar que el hero tenga relative para que el botón quede encima
    s = s.replace('class="hero-azul', 'class="hero-azul relative', 1)

    open(p, "w", encoding="utf-8").write(s)
    print(f"✅ Botón Volver agregado en {p}")
