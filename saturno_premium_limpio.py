import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) Borrar TODOS los estilos saturn previos para no ensuciar
s = re.sub(r'<style id="[^"]*saturn[^"]*">.*?</style>', '', s, flags=re.S)

css = """
<style id="saturno-premium">
  .sat-card{position:relative;border-radius:1.6rem!important;padding:1.7rem 1.25rem!important;overflow:hidden;transition:transform .25s ease;box-shadow:0 22px 45px -16px rgba(2,12,30,.6),inset 0 1px 0 rgba(255,255,255,.25)!important}
  .sat-card::before{content:"";position:absolute;top:0;left:0;right:0;height:52%;background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,0));pointer-events:none}
  .sat-card::after{content:"";position:absolute;width:200px;height:200px;border-radius:50%;top:-100px;right:-70px;background:radial-gradient(circle,rgba(255,255,255,.14),rgba(255,255,255,0) 70%);pointer-events:none}
  .sat-blue{background:linear-gradient(150deg,#0a2a55 0%,#134785 50%,#061a33 100%)!important;border:1px solid rgba(245,185,20,.35)!important;border-bottom:4px solid #F5B914!important}
  .sat-gold{background:linear-gradient(150deg,#ffd75e 0%,#f5b914 55%,#c98d00 100%)!important;border:1px solid rgba(255,255,255,.6)!important;border-bottom:4px solid #092D62!important}
  .sat-black{background:linear-gradient(150deg,#262a31 0%,#14161a 55%,#060708 100%)!important;border:1px solid rgba(245,185,20,.3)!important;border-bottom:4px solid #F5B914!important}
  .sat-icon{display:inline-flex;align-items:center;justify-content:center;width:62px;height:62px;border-radius:20px;margin-bottom:.9rem;background:linear-gradient(145deg,rgba(255,255,255,.24),rgba(255,255,255,.06));border:1px solid rgba(255,255,255,.3);box-shadow:0 12px 24px rgba(0,0,0,.3),inset 0 1px 1px rgba(255,255,255,.4);backdrop-filter:blur(6px)}
  .sat-icon svg{width:32px;height:32px;stroke-width:1.75}
  .sat-icon.blue{color:#F5B914}
  .sat-icon.gold{color:#092D62;background:linear-gradient(145deg,rgba(9,45,98,.14),rgba(9,45,98,.04));border-color:rgba(9,45,98,.25)}
  .sat-icon.black{color:#F5B914;background:linear-gradient(145deg,rgba(245,185,20,.18),rgba(245,185,20,.04));border-color:rgba(245,185,20,.35)}
  .sat-title{font-size:1.35rem!important;font-weight:900!important;letter-spacing:-.02em}
  .sat-mult{display:inline-block;font-size:1.9rem!important;font-weight:900!important;line-height:1;padding:.25rem 1rem;border-radius:9999px;margin:.4rem 0;letter-spacing:-.02em}
  .mult-gold{color:#F5B914;background:rgba(0,0,0,.3);border:1px solid rgba(245,185,20,.35)}
  .mult-dark{color:#092D62;background:rgba(255,255,255,.42);border:1px solid rgba(9,45,98,.15)}
  .mult-black{color:#F5B914;background:rgba(245,185,20,.12);border:1px solid rgba(245,185,20,.35)}
</style>
"""
s = s.replace("</head>", css + "\n</head>")

# 2) Reemplazar el bloque exacto de las 3 tarjetas por su título
patron = re.compile(
    r'<!-- Saturno Anillo.*?<p class="text-\[11px\] text-white/60 mt-2">Duplica tus Saturnos en cada compra\.</p>\s*</div>',
    re.S
)

nuevo = '''<!-- Saturno Anillo -->
        <div class="sat-card sat-blue text-white text-center">
          <div class="sat-icon blue">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="5.5"/><ellipse cx="12" cy="12" rx="10.5" ry="3.8" transform="rotate(-22 12 12)"/>
            </svg>
          </div>
          <h3 class="sat-title">Saturno Anillo</h3>
          <p class="text-xs text-white/75 mb-2">El inicio de tu órbita</p>
          <p class="sat-mult mult-gold">1x</p>
          <p class="text-[11px] text-white/70 mt-2">Gana 1 Saturno por compra.</p>
        </div>

        <!-- Saturno Tormenta -->
        <div class="sat-card sat-gold text-[#092D62] text-center">
          <div class="sat-icon gold">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
              <path d="M3 6h18"/><path d="M5.5 10h13"/><path d="M8 14h8"/><path d="M10 18h4"/><path d="M12 21v-1"/>
            </svg>
          </div>
          <h3 class="sat-title">Saturno Tormenta</h3>
          <p class="text-xs text-[#092D62]/75 mb-2">Más peso en cada compra</p>
          <p class="sat-mult mult-dark">1.5x</p>
          <p class="text-[11px] text-[#092D62]/70 mt-2">Tus Saturnos valen 50% más.</p>
        </div>

        <!-- Saturno Titán -->
        <div class="sat-card sat-black text-white text-center">
          <div class="sat-icon black">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
              <path d="M3 8l4.2 3.2L12 5l4.8 6.2L21 8l-1.6 10.2H4.6L3 8z"/><path d="M4.6 18.2h14.8"/>
            </svg>
          </div>
          <h3 class="sat-title">Saturno Titán</h3>
          <p class="text-xs text-white/65 mb-2">El máximo poder de recompensa</p>
          <p class="sat-mult mult-black">2x</p>
          <p class="text-[11px] text-white/60 mt-2">Duplica tus Saturnos en cada compra.</p>
        </div>'''

s, n = patron.subn(nuevo, s, count=1)
open(p, "w", encoding="utf-8").write(s)
print(f"✅ Tarjetas reemplazadas: {n}")
