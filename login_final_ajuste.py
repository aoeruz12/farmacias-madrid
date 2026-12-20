import re

p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Borrar la frase completa
s = re.sub(r'<p[^>]*>Accede a los mejores precios.*?</p>', '', s, flags=re.S)

# 2) Quitar el img del avión (da 404, estorba)
s = re.sub(r'<!-- avión de fondo sutil -->\s*<img[^>]*hero-avion\.webp[^>]*>', '', s, flags=re.S)

# 3) Arreglar el CSS del body: flex column + altura exacta de pantalla
s = re.sub(
  r'body\s*\{[^}]*\}',
  'body { font-family:\'Inter\',sans-serif; background:#F4F7FB; color:#092D62; height:100dvh; overflow:hidden; display:flex; flex-direction:column; margin:0; }',
  s, count=1
)

# 4) El hero sin flex-1, pero con padding compacto
s = s.replace(
  '<div class="hero-azul text-white pt-2 pb-6 px-4 relative overflow-hidden">',
  '<div class="hero-azul text-white pt-3 pb-5 px-4 relative overflow-hidden shrink-0">'
)

# 5) El main debe ocupar el resto del alto y repartir contenido
s = s.replace(
  '<main class="flex-1 flex flex-col justify-between px-3 -mt-3 pb-4 w-full">',
  '<main class="flex-1 flex flex-col justify-between px-3 -mt-3 pb-3 w-full overflow-hidden">'
)

# 6) Quitar cualquier margen inferior de más en el bloque final
s = s.replace('mb-4">Alta especialidad', 'mb-1">Alta especialidad')

open(p, "w", encoding="utf-8").write(s)
print("✅ Frase borrada, avión 404 quitado, body flex column 100dvh y main repartido")
