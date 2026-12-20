import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) Inyectar CSS avanzado para tarjetas e íconos SVG premium
css = """
<style id="premium-saturn-v2">
  .saturn-card {
    position: relative;
    border-radius: 1.5rem !important;
    padding: 1.5rem 1.25rem 1.65rem !important;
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

  /* Medalla / contenedor de icono SVG sin emoji */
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
  .saturn-icon-badge.blue {
    color: #ffd54a;
  }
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

if 'id="premium-saturn-v2"' in s:
    s = re.sub(r'<style id="premium-saturn-v2">.*?</style>', '', s, flags=re.S)
if 'id="premium-saturn-cards"' in s:
    s = re.sub(r'<style id="premium-saturn-cards">.*?</style>', '', s, flags=re.S)

s = s.replace("</head>", css + "\n</head>")

# 2) Eliminar emojis de Saturno/Tormenta/Corona y sustituirlos por SVGs vectoriales
svg_ring = '''<div class="saturn-icon-badge blue">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="12" cy="12" r="5.5"/>
    <ellipse cx="12" cy="12" rx="10.5" ry="3.8" transform="rotate(-22 12 12)"/>
  </svg>
</div>'''

svg_storm = '''<div class="saturn-icon-badge gold">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
    <path d="M12 3a7 7 0 0 1 7 7c0 2.4-1.2 4-2.6 5.1L12 19l-4.4-3.9C6.2 14 5 12.4 5 10a7 7 0 0 1 7-7z"/>
    <path d="M9.5 10.5a2.5 2.5 0 0 1 5 0"/>
    <path d="M12 19v2"/>
  </svg>
</div>'''

svg_crown = '''<div class="saturn-icon-badge dark">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
    <path d="M3 8l4.2 3.2L12 5l4.8 6.2L21 8l-1.6 10.2H4.6L3 8z"/>
    <path d="M4.6 18.2h14.8"/>
  </svg>
</div>'''

# Reemplazar bloques de emoji (con o sin clases previas)
s = re.sub(r'<div[^>]*>\s*🪐\s*</div>', svg_ring, s)
s = re.sub(r'<div[^>]*>\s*🌪️?\s*</div>', svg_storm, s)
s = re.sub(r'<div[^>]*>\s*👑\s*</div>', svg_crown, s)

# También si están sueltos como texto/span
s = s.replace('🪐', '')
s = s.replace('🌪️', '').replace('🌪', '')
s = s.replace('👑', '')

# 3) Aplicar clases de tarjeta y multiplicador a los contenedores existentes
s = s.replace('bg-[#0b2e59]', 'saturn-card saturn-card-blue bg-[#0b2e59]')
s = s.replace('bg-[#f5b800]', 'saturn-card saturn-card-gold bg-[#f5b800]')
s = s.replace('bg-[#1a1a1a]', 'saturn-card saturn-card-dark bg-[#1a1a1a]')
s = s.replace('bg-[#121417]', 'saturn-card saturn-card-dark bg-[#121417]')
s = s.replace('bg-[#0f1115]', 'saturn-card saturn-card-dark bg-[#0f1115]')
s = s.replace('bg-black', 'saturn-card saturn-card-dark bg-black')

# 4) Multiplicadores 1x / 1.5x / 2x en cápsula
s = re.sub(r'(<div[^>]*class="[^"]*text-4xl[^"]*font-black[^"]*text-yellow-400[^"]*"[^>]*>)(1x|1\.5x|2x)(</div>)',
           r'<div class="saturn-multiplier multiplier-gold">\2</div>', s)
s = re.sub(r'(<div[^>]*class="[^"]*text-4xl[^"]*font-black[^"]*text-\[#0b2e59\][^"]*"[^>]*>)(1x|1\.5x|2x)(</div>)',
           r'<div class="saturn-multiplier multiplier-dark">\2</div>', s)
s = re.sub(r'(<div[^>]*class="[^"]*text-4xl[^"]*font-black[^"]*text-\[#f5b800\][^"]*"[^>]*>)(1x|1\.5x|2x)(</div>)',
           r'<div class="saturn-multiplier multiplier-black">\2</div>', s)

# 5) Espaciado entre tarjetas
s = s.replace('space-y-4', 'space-y-6')

open(p, "w", encoding="utf-8").write(s)
print("✅ Emojis eliminados y reemplazados por íconos SVG premium")
