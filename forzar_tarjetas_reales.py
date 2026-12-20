import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) CSS premium definitivo
css = """
<style id="premium-saturn-v3">
  .saturn-card {
    position: relative;
    border-radius: 1.5rem !important;
    padding: 1.6rem 1.25rem 1.7rem !important;
    overflow: hidden;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    box-shadow: 0 20px 40px -14px rgba(2, 12, 30, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.22) !important;
  }
  .saturn-card::before {
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 50%;
    background: linear-gradient(180deg, rgba(255,255,255,0.14) 0%, rgba(255,255,255,0) 100%);
    pointer-events: none;
  }
  .saturn-card::after {
    content: "";
    position: absolute;
    width: 180px; height: 180px;
    border-radius: 50%;
    top: -90px; right: -60px;
    background: radial-gradient(circle, rgba(255,255,255,0.12) 0%, rgba(255,255,255,0) 70%);
    pointer-events: none;
  }
  .saturn-card-blue {
    background: linear-gradient(145deg, #09264c 0%, #134785 55%, #071c38 100%) !important;
    border: 1px solid rgba(255, 210, 70, 0.32) !important;
    border-bottom: 4px solid #f5b800 !important;
  }
  .saturn-card-gold {
    background: linear-gradient(145deg, #ffd44d 0%, #f5b400 55%, #d48c00 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.55) !important;
    border-bottom: 4px solid #0b2e59 !important;
    box-shadow: 0 20px 40px -14px rgba(212, 140, 0, 0.45), inset 0 1px 0 rgba(255,255,255,0.65) !important;
  }
  .saturn-card-dark {
    background: linear-gradient(145deg, #232830 0%, #12151a 55%, #07090c 100%) !important;
    border: 1px solid rgba(255, 210, 70, 0.28) !important;
    border-bottom: 4px solid #d4af37 !important;
  }

  .saturn-icon-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 58px;
    height: 58px;
    border-radius: 18px;
    margin-bottom: 0.9rem;
    background: linear-gradient(145deg, rgba(255,255,255,0.22), rgba(255,255,255,0.06));
    border: 1px solid rgba(255,255,255,0.28);
    box-shadow: 0 10px 22px rgba(0,0,0,0.28), inset 0 1px 1px rgba(255,255,255,0.35);
    backdrop-filter: blur(6px);
  }
  .saturn-icon-badge svg {
    width: 30px;
    height: 30px;
    stroke-width: 1.75;
  }
  .saturn-icon-badge.gold {
    background: linear-gradient(145deg, rgba(11,46,89,0.16), rgba(11,46,89,0.06));
    border-color: rgba(11,46,89,0.25);
    color: #0b2e59;
  }
  .saturn-icon-badge.blue { color: #ffd54a; }
  .saturn-icon-badge.dark {
    color: #f5c542;
    background: linear-gradient(145deg, rgba(245,197,66,0.18), rgba(245,197,66,0.04));
    border-color: rgba(245,197,66,0.35);
  }
  .saturn-title {
    font-size: 1.35rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em;
  }
  .saturn-multiplier {
    display: inline-block;
    font-size: 1.9rem !important;
    font-weight: 900 !important;
    line-height: 1;
    padding: 0.28rem 1rem;
    border-radius: 9999px;
    margin: 0.45rem 0;
    letter-spacing: -0.02em;
  }
  .multiplier-gold {
    color: #ffd700;
    background: rgba(0, 0, 0, 0.28);
    border: 1px solid rgba(255, 215, 0, 0.28);
    text-shadow: 0 0 14px rgba(255, 215, 0, 0.45);
  }
  .multiplier-dark {
    color: #0b2e59;
    background: rgba(255, 255, 255, 0.38);
    border: 1px solid rgba(11, 46, 89, 0.15);
  }
  .multiplier-black {
    color: #ffd700;
    background: rgba(255, 215, 0, 0.12);
    border: 1px solid rgba(255, 215, 0, 0.35);
    text-shadow: 0 0 12px rgba(255, 215, 0, 0.5);
  }
</style>
"""

for old_id in ["premium-saturn-cards", "premium-saturn-v2", "premium-saturn-v3"]:
    s = re.sub(rf'<style id="{old_id}">.*?</style>', '', s, flags=re.S)

s = s.replace("</head>", css + "\n</head>")

# 2) SVGs reales (anillo orbital, tornado real, corona)
svg_ring = '''<div class="saturn-icon-badge blue"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"/><ellipse cx="12" cy="12" rx="10.5" ry="3.6" transform="rotate(-22 12 12)"/></svg></div>'''

svg_storm = '''<div class="saturn-icon-badge gold"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M3 6h18"/><path d="M5.5 10h13"/><path d="M8 14h8"/><path d="M10 18h4"/><path d="M12 21v-1"/></svg></div>'''

svg_crown = '''<div class="saturn-icon-badge dark"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8l4.2 3.2L12 5l4.8 6.2L21 8l-1.6 10.2H4.6L3 8z"/><path d="M4.6 18.2h14.8"/></svg></div>'''

# 3) Reemplazar los emojis literalmente donde sea que estén (incluyendo JS strings)
s = s.replace("🪐", svg_ring)
s = s.replace("🌪️", svg_storm).replace("🌪", svg_storm)
s = s.replace("👑", svg_crown)

# 4) Limpiar badges antiguos duplicados que hayan quedado del intento anterior
s = re.sub(
    r'<div class="saturn-icon-badge[^"]*">\s*<svg[^>]*>.*?</svg>\s*</div>\s*(<div class="saturn-icon-badge)',
    r'\2', s, flags=re.S
)

# 5) Aplicar clases a las tarjetas reales por color de fondo y por títulos
s = re.sub(r'class="([^"]*bg-\[#0b2e59\][^"]*)"', r'class="saturn-card saturn-card-blue \1"', s)
s = re.sub(r'class="([^"]*bg-\[#f5b800\][^"]*)"', r'class="saturn-card saturn-card-gold \1"', s)
s = re.sub(r'class="([^"]*bg-\[#1a1a1a\][^"]*)"', r'class="saturn-card saturn-card-dark \1"', s)
s = re.sub(r'class="([^"]*bg-\[#121417\][^"]*)"', r'class="saturn-card saturn-card-dark \1"', s)
s = re.sub(r'class="([^"]*bg-black[^"]*)"', r'class="saturn-card saturn-card-dark \1"', s)

# Evitar duplicar clases
s = s.replace('saturn-card saturn-card-blue saturn-card', 'saturn-card saturn-card-blue')
s = s.replace('saturn-card saturn-card-gold saturn-card', 'saturn-card saturn-card-gold')
s = s.replace('saturn-card saturn-card-dark saturn-card', 'saturn-card saturn-card-dark')

# 6) Multiplicadores como cápsula
s = re.sub(r'(<div[^>]*class="[^"]*text-4xl[^"]*font-black[^"]*text-yellow-400[^"]*"[^>]*>)(1x|1\.5x|2x)(</div>)',
           r'<div class="saturn-multiplier multiplier-gold">\2</div>', s)
s = re.sub(r'(<div[^>]*class="[^"]*text-4xl[^"]*font-black[^"]*text-\[#0b2e59\][^"]*"[^>]*>)(1x|1\.5x|2x)(</div>)',
           r'<div class="saturn-multiplier multiplier-dark">\2</div>', s)
s = re.sub(r'(<div[^>]*class="[^"]*text-4xl[^"]*font-black[^"]*text-\[#f5b800\][^"]*"[^>]*>)(1x|1\.5x|2x)(</div>)',
           r'<div class="saturn-multiplier multiplier-black">\2</div>', s)

open(p, "w", encoding="utf-8").write(s)
print("✅ Reemplazo forzado completado. Verifica con: grep -n -E '🪐|🌪|👑' index_v2.html")
