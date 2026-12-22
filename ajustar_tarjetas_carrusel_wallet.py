import re, shutil, datetime

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# Backup automático por seguridad
ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
shutil.copy(p, f"backups/index_v2_auto_{ts}.html")

# =========================================================
# 1) SVG del logo circular (reutilizable en las 3 tarjetas)
# =========================================================
logo_svg = '''<svg class="fm-brand-logo" viewBox="0 0 64 64" aria-hidden="true">
  <defs>
    <linearGradient id="lgRingCard" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#fff4b0"/>
      <stop offset="50%" stop-color="#f5b914"/>
      <stop offset="100%" stop-color="#8f5f00"/>
    </linearGradient>
    <linearGradient id="lgPillCard" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#4db8ff"/>
      <stop offset="55%" stop-color="#0066cc"/>
      <stop offset="100%" stop-color="#002b66"/>
    </linearGradient>
  </defs>
  <circle cx="32" cy="32" r="25" fill="none" stroke="url(#lgRingCard)" stroke-width="5"/>
  <g transform="rotate(-38 32 32)">
    <rect x="16" y="23" width="32" height="18" rx="9" fill="url(#lgPillCard)"/>
    <path d="M16 32a9 9 0 0 1 9-9h7v18h-7a9 9 0 0 1-9-9z" fill="#eef6ff"/>
    <ellipse cx="32" cy="32" rx="29" ry="9" fill="none" stroke="url(#lgRingCard)" stroke-width="3" transform="rotate(24 32 32)"/>
  </g>
</svg>'''

# =========================================================
# 2) CSS: carrusel horizontal en Home + tarjetas compactas + logo en todas
# =========================================================
extra_css = """
<style id="fm-cards-carousel-logo">
  /* Carrusel horizontal de 3 tarjetas en una sola línea en el Home */
  .fm-cards-grid{
    display:flex !important;
    flex-wrap:nowrap !important;
    overflow-x:auto !important;
    scroll-snap-type:x mandatory;
    -webkit-overflow-scrolling:touch;
    gap:.75rem !important;
    padding:.25rem .15rem 1rem !important;
    grid-template-columns:none !important;
    scrollbar-width:none;
  }
  .fm-cards-grid::-webkit-scrollbar{display:none}

  .fm-cards-grid > .fm-bank-card{
    flex:0 0 76% !important;
    max-width:280px !important;
    min-width:230px !important;
    scroll-snap-align:center;
    aspect-ratio:1.58/1;
    border-radius:16px !important;
    padding:11px 13px 10px !important;
    min-height:0 !important;
  }

  /* Logo circular en las 3 tarjetas */
  .fm-brand-logo{
    width:28px !important;
    height:28px !important;
    flex-shrink:0;
  }
  .fm-brand{
    display:flex !important;
    align-items:center !important;
    gap:.42rem !important;
  }
  .fm-brand-text .farm{font-size:.42rem !important;letter-spacing:.2em !important}
  .fm-brand-text .madrid{font-size:.78rem !important}

  /* Ajustes finos para que no se vea apretado en móvil */
  .fm-chip{width:35px !important;height:25px !important}
  .fm-nfc{width:18px !important;height:18px !important}
  .fm-number{font-size:clamp(.92rem,3.4vw,1.12rem) !important}
  .fm-tier-pill{font-size:.54rem !important;padding:1px 6px !important}
  .fm-account{font-size:.6rem !important;gap:.32rem !important}
  .fm-account svg{width:14px !important;height:14px !important}
  .fm-holder{font-size:.6rem !important}
  .fm-valid-label,.fm-valid-value{font-size:.54rem !important}
  .fm-mc{width:40px !important;height:24px !important}
  .fm-mc span{width:23px !important;height:23px !important}
  .fm-card-art{right:-10px !important;width:48% !important;top:16% !important}
</style>
"""

s = re.sub(r'<style id="fm-cards-carousel-logo">.*?</style>', '', s, flags=re.S)
s = s.replace("</head>", extra_css + "\n</head>")

# =========================================================
# 3) Asegurar que el logo SVG esté en las 3 tarjetas del Home
# =========================================================
# Reemplazar el bloque .fm-brand vacío o sin SVG por uno con logo_svg
def add_logo_to_brand(html):
    pattern = re.compile(
        r'(<div class="fm-brand">\s*)(<div class="fm-brand-text">)',
        re.S
    )
    return pattern.sub(r'\1' + logo_svg + r'\n            \2', html)

s = add_logo_to_brand(s)

# Si alguna tarjeta no tiene .fm-brand, inyectar logo igual en el bloque de tarjetas del home
s = re.sub(
    r'(<div class="fm-account">\s*<span class="fm-account-divider"></span>)',
    logo_svg + r'\n          \1',
    s
)

# =========================================================
# 4) Sacar el bloque del Wallet del HOME (dejar solo en Mi Cuenta)
# =========================================================
# En tu HTML anterior, el Wallet insertado tenía class "fm-account-wallet".
# Como pediste que "Mi Cuenta se saque del home y quede en el módulo Mi Cuenta",
# eliminamos la primera aparición si está dentro del home (antes de la sección Mi Cuenta).
cuenta_pos = s.find('id="mi-cuenta"')
if cuenta_pos == -1:
    cuenta_pos = s.find("Mi Cuenta")

wallet_marker = '<div class="fm-account-wallet">'
first_wallet = s.find(wallet_marker)

if first_wallet != -1 and cuenta_pos != -1 and first_wallet < cuenta_pos:
    # Buscar el cierre balanceado de ese div
    depth = 1
    pos = first_wallet + len(wallet_marker)
    end_pos = -1
    for m in re.finditer(r'</?div\b[^>]*>', s[pos:], flags=re.I):
        tag = m.group(0).lower()
        abs_end = pos + m.end()
        if tag.startswith('</div'):
            depth -= 1
            if depth == 0:
                end_pos = abs_end
                break
        else:
            depth += 1
    if end_pos != -1:
        s = s[:first_wallet] + s[end_pos:]
        print("✅ Wallet eliminado del Home (se conserva en Mi Cuenta)")
else:
    print("ℹ️ No se encontró duplicado del wallet en el Home o ya está solo en Mi Cuenta")

# Asegurar que el bloque siga existiendo en Mi Cuenta (no lo tocamos si está después)

# =========================================================
# 5) Script JS para scroll tipo carrusel suave + indicadores
# =========================================================
js_carousel = """
<script id="fm-carousel-snap">
document.addEventListener('DOMContentLoaded', () => {
  const grid = document.querySelector('.fm-cards-grid');
  if (!grid) return;
  // Deslizamiento horizontal con snap suave ya activado por CSS
  grid.addEventListener('wheel', (e) => {
    if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
    grid.scrollLeft += e.deltaY;
    e.preventDefault();
  }, { passive: false });
});
</script>
"""
if 'id="fm-carousel-snap"' not in s:
    s = s.replace("</body>", js_carousel + "\n</body>")

open(p, "w", encoding="utf-8").write(s)
print("✅ Cambios aplicados: logo en las 3 tarjetas, carrusel en Home y wallet solo en Mi Cuenta")
