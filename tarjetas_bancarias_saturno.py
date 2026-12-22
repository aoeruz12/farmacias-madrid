import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) Limpiar estilos y clases basura de intentos anteriores
s = re.sub(r'<style id="[^"]*(?:saturn|wallet)[^"]*">.*?</style>', '', s, flags=re.S)
s = re.sub(r'\bsaturn-card(?:-(?:blue|gold|dark))?\b', '', s)
s = re.sub(r'\bsaturn-icon-badge(?:\s+(?:blue|gold|dark))?\b', '', s)
s = re.sub(r'\s{2,}', ' ', s)

# 2) CSS de tarjetas bancarias
css = """
<style id="fm-saturn-bank-cards">
  .fm-cards-grid{
    display:grid;
    grid-template-columns:1fr;
    gap:1.15rem;
    margin-top:.75rem;
  }
  @media (min-width:900px){
    .fm-cards-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:1.25rem}
  }

  .fm-bank-card{
    position:relative;
    width:100%;
    aspect-ratio:1.58 / 1;
    min-height:212px;
    border-radius:18px;
    padding:16px 18px 14px;
    overflow:hidden;
    display:flex;
    flex-direction:column;
    justify-content:space-between;
    color:#fff;
    box-shadow:0 20px 35px -12px rgba(2,12,30,.65), 0 6px 12px rgba(0,0,0,.2), inset 0 1px 0 rgba(255,255,255,.28);
    transition:transform .25s ease, box-shadow .25s ease;
    font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  }
  .fm-bank-card:active{transform:scale(.985)}

  /* Brillos y textura de tarjeta */
  .fm-bank-card::before{
    content:"";
    position:absolute;
    inset:0;
    background:linear-gradient(115deg, rgba(255,255,255,.18) 0%, rgba(255,255,255,.03) 28%, transparent 42%);
    pointer-events:none;
    z-index:1;
  }

  /* Fondos de cada nivel */
  .fm-card-blue{
    background:
      radial-gradient(circle at 85% 25%, rgba(0,140,255,.55) 0%, transparent 55%),
      linear-gradient(135deg, #042452 0%, #0a4ca8 48%, #03193d 100%);
  }
  .fm-card-gold{
    background:
      radial-gradient(circle at 82% 30%, rgba(255,245,180,.55) 0%, transparent 55%),
      linear-gradient(135deg, #ffd742 0%, #f5b914 52%, #d89300 100%);
    color:#092D62;
    box-shadow:0 20px 35px -12px rgba(180,120,0,.55), 0 6px 12px rgba(0,0,0,.18), inset 0 1px 0 rgba(255,255,255,.75);
  }
  .fm-card-black{
    background:
      radial-gradient(circle at 85% 30%, rgba(255,205,80,.16) 0%, transparent 55%),
      linear-gradient(135deg, #262626 0%, #101010 52%, #050505 100%);
    border:1px solid rgba(245,185,20,.25);
  }

  /* Franja diagonal inferior */
  .fm-card-ribbon{
    position:absolute;
    left:32%;
    bottom:-28%;
    width:46%;
    height:58%;
    transform:rotate(-32deg);
    pointer-events:none;
    z-index:1;
    opacity:.85;
  }
  .fm-card-blue .fm-card-ribbon{
    background:linear-gradient(90deg, rgba(0,153,255,.75), rgba(245,185,20,.75));
  }
  .fm-card-black .fm-card-ribbon{
    background:linear-gradient(90deg, rgba(245,185,20,.08), rgba(245,185,20,.78), rgba(255,230,140,.9));
  }
  .fm-card-gold .fm-card-ribbon{display:none}

  /* Ilustración grande derecha (cápsula + anillo) */
  .fm-card-art{
    position:absolute;
    right:-14px;
    top:14%;
    width:52%;
    height:82%;
    pointer-events:none;
    z-index:2;
    display:flex;
    align-items:center;
    justify-content:center;
  }
  .fm-card-art svg{
    width:100%;
    height:100%;
    filter:drop-shadow(0 10px 18px rgba(0,0,0,.38));
  }
  .fm-card-gold .fm-card-art svg{
    opacity:.26;
    filter:none;
  }

  /* Círculos Mastercard abajo derecha */
  .fm-mc{
    position:absolute;
    right:16px;
    bottom:12px;
    width:48px;
    height:30px;
    z-index:3;
    pointer-events:none;
  }
  .fm-mc span{
    position:absolute;
    top:0;
    width:28px;
    height:28px;
    border-radius:50%;
  }
  .fm-mc span:first-child{left:0;background:#eb001b}
  .fm-mc span:last-child{right:0;background:#f79e1b;mix-blend-mode:screen}
  .fm-card-gold .fm-mc span:last-child{mix-blend-mode:multiply;opacity:.85}

  /* Contenido en capas superiores */
  .fm-row{
    position:relative;
    z-index:4;
    display:flex;
    align-items:center;
    justify-content:space-between;
    gap:.5rem;
  }

  /* Top izquierda: logo + FARMACIAS MADRID */
  .fm-brand{
    display:flex;
    align-items:center;
    gap:.45rem;
  }
  .fm-brand-logo{
    width:30px;
    height:30px;
    flex-shrink:0;
  }
  .fm-brand-text{
    display:flex;
    flex-direction:column;
    line-height:1;
  }
  .fm-brand-text .farm{
    font-size:.48rem;
    font-weight:800;
    letter-spacing:.24em;
    opacity:.9;
  }
  .fm-brand-text .madrid{
    font-size:.86rem;
    font-weight:900;
    letter-spacing:.04em;
    margin-top:2px;
  }

  /* Top derecha: Mi Cuenta */
  .fm-account{
    display:flex;
    align-items:center;
    gap:.45rem;
    font-size:.68rem;
    font-weight:800;
    letter-spacing:.01em;
    opacity:.95;
  }
  .fm-account-divider{
    width:1px;
    height:18px;
    background:currentColor;
    opacity:.45;
  }
  .fm-account svg{width:17px;height:17px}

  /* Corona Titán arriba derecha */
  .fm-crown-wrap{
    display:flex;
    flex-direction:column;
    align-items:center;
    line-height:1;
    margin-right:.2rem;
  }
  .fm-crown-wrap svg{
    width:20px;
    height:20px;
    color:#f5b914;
    margin-bottom:2px;
  }

  /* Chip + Contactless */
  .fm-chip-row{
    position:relative;
    z-index:4;
    display:flex;
    align-items:center;
    gap:.55rem;
    margin-top:.15rem;
  }
  .fm-chip{
    width:42px;
    height:30px;
    filter:drop-shadow(0 2px 3px rgba(0,0,0,.3));
  }
  .fm-nfc{
    width:22px;
    height:22px;
    opacity:.92;
  }
  .fm-card-gold .fm-nfc{color:#092D62}

  /* Línea principal tipo número de tarjeta */
  .fm-number-row{
    position:relative;
    z-index:4;
    display:flex;
    align-items:baseline;
    gap:.55rem;
    margin-top:.1rem;
  }
  .fm-number{
    font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
    font-size:clamp(1.05rem, 3.8vw, 1.35rem);
    font-weight:800;
    letter-spacing:.08em;
    line-height:1.1;
    text-shadow:0 1.5px 1px rgba(0,0,0,.38), 0 -1px 0 rgba(255,255,255,.22);
    white-space:nowrap;
  }
  .fm-card-gold .fm-number{
    text-shadow:0 1px 0 rgba(255,255,255,.65), 0 -1px 1px rgba(9,45,98,.3);
  }
  .fm-tier-pill{
    font-size:.62rem;
    font-weight:900;
    letter-spacing:.08em;
    text-transform:uppercase;
    padding:2px 7px;
    border-radius:6px;
    background:rgba(255,255,255,.16);
    border:1px solid rgba(255,255,255,.25);
  }
  .fm-card-gold .fm-tier-pill{
    background:rgba(9,45,98,.12);
    border-color:rgba(9,45,98,.22);
  }
  .fm-card-black .fm-tier-pill{
    background:rgba(245,185,20,.16);
    border-color:rgba(245,185,20,.35);
    color:#f5b914;
  }

  /* Pie: vigencia / nivel y beneficio */
  .fm-footer{
    position:relative;
    z-index:4;
    padding-right:58px;
  }
  .fm-valid-label{
    font-size:.46rem;
    font-weight:800;
    letter-spacing:.12em;
    text-transform:uppercase;
    opacity:.78;
    line-height:1.1;
  }
  .fm-valid-value{
    font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
    font-size:.68rem;
    font-weight:800;
    letter-spacing:.05em;
    margin-top:1px;
  }
  .fm-holder{
    font-size:.68rem;
    font-weight:800;
    letter-spacing:.05em;
    text-transform:uppercase;
    margin-top:5px;
    opacity:.95;
    white-space:nowrap;
    overflow:hidden;
    text-overflow:ellipsis;
  }
</style>
"""
s = s.replace("</head>", css + "\n</head>")

# 3) SVG reutilizables
logo_mini = '''<svg class="fm-brand-logo" viewBox="0 0 64 64" aria-hidden="true">
  <defs>
    <linearGradient id="lgRing" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#fff3a6"/>
      <stop offset="50%" stop-color="#f5b914"/>
      <stop offset="100%" stop-color="#996600"/>
    </linearGradient>
    <linearGradient id="lgPillBlue" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#4db8ff"/>
      <stop offset="55%" stop-color="#0066cc"/>
      <stop offset="100%" stop-color="#002b66"/>
    </linearGradient>
  </defs>
  <circle cx="32" cy="32" r="25" fill="none" stroke="url(#lgRing)" stroke-width="5"/>
  <g transform="rotate(-38 32 32)">
    <rect x="16" y="23" width="32" height="18" rx="9" fill="url(#lgPillBlue)"/>
    <path d="M16 32a9 9 0 0 1 9-9h7v18h-7a9 9 0 0 1-9-9z" fill="#eef6ff"/>
    <ellipse cx="32" cy="32" rx="29" ry="9" fill="none" stroke="url(#lgRing)" stroke-width="3" transform="rotate(24 32 32)"/>
  </g>
</svg>'''

wallet_svg = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
  <path d="M20 7H5a2 2 0 0 1 0-4h13v4"/>
  <path d="M4 5v14a2 2 0 0 0 2 2h14V7"/>
  <path d="M16 13h4v4h-4a2 2 0 0 1 0-4z"/>
</svg>'''

crown_svg = '''<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
  <path d="M3 8l4.3 3.2L12 4.5l4.7 6.7L21 8l-1.6 10.5H4.6L3 8zm5 8.5a1 1 0 1 0 2 0 1 1 0 0 0-2 0zm3-1a1 1 0 1 0 2 0 1 1 0 0 0-2 0zm3 1a1 1 0 1 0 2 0 1 1 0 0 0-2 0z"/>
</svg>'''

chip_svg = '''<svg class="fm-chip" viewBox="0 0 46 34" aria-hidden="true">
  <defs>
    <linearGradient id="chipGold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#fff0a6"/>
      <stop offset="50%" stop-color="#e6b422"/>
      <stop offset="100%" stop-color="#9c6e08"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="44" height="32" rx="6" fill="url(#chipGold)" stroke="#7d5b06" stroke-width="1"/>
  <path d="M15 1v32M31 1v32M1 11h44M1 23h44" stroke="#7a5806" stroke-width="1.1" opacity=".65"/>
  <rect x="15" y="11" width="16" height="12" rx="2" fill="none" stroke="#7a5806" stroke-width="1.1" opacity=".85"/>
</svg>'''

nfc_svg = '''<svg class="fm-nfc" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">
  <path d="M7.5 9a4.5 4.5 0 0 1 0 6"/>
  <path d="M11 6.2a8.8 8.8 0 0 1 0 11.6"/>
  <path d="M14.6 3.5a13 13 0 0 1 0 17"/>
</svg>'''

def pill_art_svg(mode="blue"):
    if mode == "gold_watermark":
        stroke = "#9c6e08"
        fill1 = "rgba(255,255,255,.35)"
        fill2 = "rgba(160,105,0,.28)"
        ring = "rgba(156,110,8,.45)"
        return f'''<svg viewBox="0 0 220 200" aria-hidden="true">
          <circle cx="125" cy="100" r="68" fill="none" stroke="{ring}" stroke-width="14"/>
          <g transform="rotate(-38 125 100)">
            <rect x="68" y="76" width="114" height="48" rx="24" fill="{fill1}"/>
            <path d="M68 100a24 24 0 0 1 24-24h33v48H92a24 24 0 0 1-24-24z" fill="{fill2}"/>
          </g>
          <ellipse cx="125" cy="100" rx="88" ry="26" fill="none" stroke="{stroke}" stroke-width="6" opacity=".55" transform="rotate(20 125 100)"/>
        </svg>'''
    if mode == "black":
        pill_top = "#1c1c1c"
        pill_bot = "#a8842c"
        pill_hi = "rgba(255,225,130,.35)"
        ring1, ring2, ring3 = "#fff0a8", "#d49b1a", "#6b4800"
    else:
        pill_top = "#44b3ff"
        pill_bot = "#f4f8ff"
        pill_hi = "rgba(255,255,255,.65)"
        ring1, ring2, ring3 = "#fff4b0", "#f5b914", "#8f5f00"
    return f'''<svg viewBox="0 0 220 200" aria-hidden="true">
      <defs>
        <linearGradient id="ringG_{mode}" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="{ring1}"/>
          <stop offset="48%" stop-color="{ring2}"/>
          <stop offset="100%" stop-color="{ring3}"/>
        </linearGradient>
        <linearGradient id="pillTop_{mode}" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="{pill_top}"/>
          <stop offset="100%" stop-color="#002b66"/>
        </linearGradient>
        <linearGradient id="pillBot_{mode}" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#ffffff"/>
          <stop offset="100%" stop-color="{pill_bot}"/>
        </linearGradient>
      </defs>
      <circle cx="120" cy="100" r="72" fill="none" stroke="url(#ringG_{mode})" stroke-width="15"/>
      <circle cx="120" cy="100" r="72" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3"/>
      <g transform="rotate(-38 120 100)">
        <rect x="62" y="72" width="116" height="56" rx="28" fill="url(#pillBot_{mode})"/>
        <path d="M62 100a28 28 0 0 1 28-28h30v56H90a28 28 0 0 1-28-28z" fill="url(#pillTop_{mode})"/>
        <rect x="74" y="78" width="22" height="8" rx="4" fill="{pill_hi}"/>
        <rect x="110" y="84" width="38" height="7" rx="3.5" fill="{pill_hi}" opacity=".55"/>
      </g>
      <ellipse cx="120" cy="100" rx="92" ry="27" fill="none" stroke="url(#ringG_{mode})" stroke-width="7" transform="rotate(22 120 100)"/>
    </svg>'''

# 4) Bloque HTML de las 3 tarjetas
nuevo_grid = f'''<div class="fm-cards-grid">

      <!-- SATURNO ANILLO (Azul) -->
      <div class="fm-bank-card fm-card-blue">
        <div class="fm-card-ribbon"></div>
        <div class="fm-card-art">{pill_art_svg("blue")}</div>
        <div class="fm-mc"><span></span><span></span></div>

        <div class="fm-row">
          <div class="fm-brand">
            {logo_mini}
            <div class="fm-brand-text">
              <span class="farm">FARMACIAS</span>
              <span class="madrid">MADRID</span>
            </div>
          </div>
          <div class="fm-account">
            <span class="fm-account-divider"></span>
            {wallet_svg}
            <span>Mi Cuenta</span>
          </div>
        </div>

        <div class="fm-chip-row">
          {chip_svg}
          {nfc_svg}
        </div>

        <div class="fm-number-row">
          <span class="fm-number">1x SATURNO</span>
          <span class="fm-tier-pill">Anillo</span>
        </div>

        <div class="fm-footer">
          <div class="fm-valid-label">Nivel / Beneficio</div>
          <div class="fm-valid-value">ANILLO · 1x</div>
          <div class="fm-holder">Gana 1 Saturno por compra</div>
        </div>
      </div>

      <!-- SATURNO TORMENTA (Dorado con relieve) -->
      <div class="fm-bank-card fm-card-gold">
        <div class="fm-card-art">{pill_art_svg("gold_watermark")}</div>
        <div class="fm-mc"><span></span><span></span></div>

        <div class="fm-row">
          <div class="fm-brand">
            {logo_mini}
            <div class="fm-brand-text">
              <span class="farm">FARMACIAS</span>
              <span class="madrid">MADRID</span>
            </div>
          </div>
          <div class="fm-account">
            <span class="fm-account-divider"></span>
            {wallet_svg}
            <span>Mi Cuenta</span>
          </div>
        </div>

        <div class="fm-chip-row">
          {chip_svg}
          {nfc_svg}
        </div>

        <div class="fm-number-row">
          <span class="fm-number">1.5x SATURNO</span>
          <span class="fm-tier-pill">Tormenta</span>
        </div>

        <div class="fm-footer">
          <div class="fm-valid-label">Nivel / Beneficio</div>
          <div class="fm-valid-value">TORMENTA · 1.5x</div>
          <div class="fm-holder">Tus Saturnos valen 50% más</div>
        </div>
      </div>

      <!-- SATURNO TITÁN (Negro/Oro con corona) -->
      <div class="fm-bank-card fm-card-black">
        <div class="fm-card-ribbon"></div>
        <div class="fm-card-art">{pill_art_svg("black")}</div>
        <div class="fm-mc"><span></span><span></span></div>

        <div class="fm-row">
          <div class="fm-brand">
            {logo_mini}
            <div class="fm-brand-text">
              <span class="farm">FARMACIAS</span>
              <span class="madrid">MADRID</span>
            </div>
          </div>
          <div class="fm-account">
            <div class="fm-crown-wrap">
              {crown_svg}
              <span>Mi Cuenta</span>
            </div>
          </div>
        </div>

        <div class="fm-chip-row">
          {chip_svg}
          {nfc_svg}
        </div>

        <div class="fm-number-row">
          <span class="fm-number">2x SATURNO</span>
          <span class="fm-tier-pill">Titán</span>
        </div>

        <div class="fm-footer">
          <div class="fm-valid-label">Nivel / Beneficio</div>
          <div class="fm-valid-value">TITÁN · 2x</div>
          <div class="fm-holder">Duplica tus Saturnos en cada compra</div>
        </div>
      </div>

    </div>'''

# 5) Reemplazo seguro del grid usando balanceo de <div>
def replace_grid_after(html, marker, replacement):
    idx = html.find(marker)
    if idx == -1:
        return html, 0
    grid_start = html.find('<div class="grid', idx)
    if grid_start == -1:
        return html, 0
    open_end = html.find('>', grid_start)
    depth = 1
    pos = open_end + 1
    for m in re.finditer(r'</?div\b[^>]*>', html[pos:], flags=re.I):
        token = m.group(0).lower()
        abs_end = pos + m.end()
        if token.startswith('</div'):
            depth -= 1
            if depth == 0:
                return html[:grid_start] + replacement + html[abs_end:], 1
        else:
            depth += 1
    return html, 0

s, n = replace_grid_after(s, "Elige tu nivel y gana recompensas", nuevo_grid)
if n == 0:
    s, n = replace_grid_after(s, "Monederos Saturno", nuevo_grid)

open(p, "w", encoding="utf-8").write(s)
print(f"✅ Tarjetas bancarias insertadas: {n} bloque(s)")
