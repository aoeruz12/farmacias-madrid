import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) Reemplazar el header actual por uno con el flow del login
header_nuevo = '''
<header class="sticky top-0 z-50 shadow-lg">
  <div class="relative text-white px-3 pt-3 pb-5"
       style="background: radial-gradient(circle at 85% 30%, rgba(8,121,201,.45), transparent 55%), linear-gradient(180deg,#092D62 0%,#0757A6 65%,#0879C9 100%); clip-path: ellipse(130% 100% at 50% 0%);">
    <div class="max-w-md mx-auto flex items-center justify-between gap-2">
      <div class="flex items-center gap-2">
        <button class="p-1.5 rounded-full bg-white/10 text-white">
          <i data-lucide="menu" class="w-5 h-5"></i>
        </button>
        <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" style="height:3.2rem;width:auto;">
      </div>
      <div class="flex items-center gap-2">
        <button id="btn-header-search" class="px-3 py-2 rounded-full bg-[#F5B914] text-[#092D62] text-xs font-black flex items-center gap-1 shadow">
          <i data-lucide="search" class="w-4 h-4"></i> Buscar
        </button>
        <button class="p-2 rounded-full bg-white/10 relative">
          <i data-lucide="bell" class="w-5 h-5"></i>
          <span class="absolute top-1 right-1 w-2 h-2 bg-yellow-400 rounded-full"></span>
        </button>
      </div>
    </div>
  </div>
</header>
'''

# Reemplazar cualquier header existente
s = re.sub(r'<header.*?</header>', header_nuevo, s, flags=re.S, count=1)

# 2) Ajustar los flotantes para que sean más chicos y con estilo app
s = re.sub(
  r'<div id="flotantes"[^>]*>.*?</div>\s*</div>',
  '''<div id="flotantes" class="fixed bottom-20 right-3 flex flex-col gap-2 z-[9999]">
    <a id="wa-float" href="https://wa.me/527751450221" target="_blank" title="Habla con un agente"
       class="w-10 h-10 rounded-full bg-[#25D366] text-white flex items-center justify-center shadow-lg ring-2 ring-white hover:scale-105 transition">
      <i data-lucide="message-circle" class="w-5 h-5"></i>
    </a>
    <button onclick="verCarrito()"
            class="w-10 h-10 rounded-full bg-[#092D62] text-white flex items-center justify-center shadow-lg ring-2 ring-white relative hover:scale-105 transition">
      <i data-lucide="shopping-cart" class="w-5 h-5"></i>
      <span id="carrito-count" class="absolute -top-1 -right-1 bg-[#F5B914] text-[#092D62] text-[9px] font-black rounded-full w-4 h-4 flex items-center justify-center">0</span>
    </button>
  </div>''',
  s, flags=re.S
)

open(p, "w", encoding="utf-8").write(s)
print("✅ Home header igual al flow del login y flotantes más chicos")
