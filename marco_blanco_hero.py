import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) Envolver el hero en un contenedor blanco con padding y borde redondeado
patron = r'<!-- HERO AVION -->\s*<section[^>]*>.*?</section>'
nuevo = '''
<!-- HERO AVION con marco blanco -->
<section class="max-w-6xl mx-auto mt-3 px-3">
  <div class="bg-white rounded-2xl p-2 shadow-lg">
    <div class="relative rounded-xl overflow-hidden">
      <img src="static/img/hero/hero-avion.webp" alt="Envíos exprés Farmacias Madrid" class="w-full h-56 sm:h-72 md:h-80 object-cover">
      <div class="absolute inset-0 bg-gradient-to-r from-[#092D62]/90 via-[#092D62]/40 to-transparent flex flex-col justify-center px-5 md:px-8">
        <h1 class="text-xl sm:text-3xl md:text-4xl font-black text-white leading-tight max-w-lg">
          Envíos exprés en menos de <span class="text-[#F5B914]">24 hrs</span>
        </h1>
        <p class="text-xs md:text-sm text-white/80 mt-1 max-w-md">
          Productos de especialidad al mejor precio de México.
        </p>
        <a href="https://wa.me/527751450221?text=Hola%2C%20quiero%20solicitar%20una%20cotizaci%C3%B3n%20de%20medicamentos%20de%20especialidad."
           target="_blank"
           class="btn-gold mt-3 px-4 py-2 text-xs inline-flex items-center gap-1.5 w-max">
          Solicita tu cotización <i data-lucide="arrow-right" class="w-3.5 h-3.5"></i>
        </a>
      </div>
    </div>
  </div>
</section>
'''

s2, n = re.subn(patron, nuevo, s, flags=re.S)
if n == 0:
    # Si el comentario no está, buscar el bloque que contiene hero-avion.webp
    s2 = re.sub(r'<section[^>]*>.*?hero-avion\.webp.*?</section>', nuevo, s, flags=re.S)
    print("Hero reemplazado por búsqueda de imagen")
else:
    print("Hero reemplazado por comentario")

open(p, "w", encoding="utf-8").write(s2)
print("✅ Marco blanco agregado al hero")
