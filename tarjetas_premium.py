import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) Inyectar estilos CSS premium para las tarjetas (si no existen ya)
premium_css = """
<style id="premium-saturn-cards">
  .saturn-card {
    position: relative;
    border-radius: 1.75rem !important;
    padding: 1.75rem 1.25rem !important;
    overflow: hidden;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    box-shadow: 0 18px 35px -10px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.25) !important;
  }
  .saturn-card:active {
    transform: scale(0.98);
  }
  /* Brillo superior tipo cristal */
  .saturn-card::before {
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 45%;
    background: linear-gradient(180deg, rgba(255,255,255,0.18) 0%, rgba(255,255,255,0) 100%);
    pointer-events: none;
  }
  /* Tarjeta Azul (Anillo) */
  .saturn-card-blue {
    background: linear-gradient(145deg, #0b2e59 0%, #134785 50%, #0a2447 100%) !important;
    border: 1px solid rgba(255, 215, 0, 0.35) !important;
    border-bottom: 4px solid #f5b800 !important;
  }
  /* Tarjeta Dorada (Tormenta) */
  .saturn-card-gold {
    background: linear-gradient(145deg, #ffd13b 0%, #f5b400 55%, #d99600 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.5) !important;
    border-bottom: 4px solid #0b2e59 !important;
    box-shadow: 0 18px 35px -10px rgba(245, 180, 0, 0.35), inset 0 1px 0 rgba(255,255,255,0.6) !important;
  }
  /* Tarjeta Oscura (Titán) */
  .saturn-card-dark {
    background: linear-gradient(145deg, #1f2329 0%, #121417 55%, #050607 100%) !important;
    border: 1px solid rgba(255, 200, 50, 0.3) !important;
    border-bottom: 4px solid #d4af37 !important;
  }
  .saturn-icon-wrap {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 64px;
    height: 64px;
    border-radius: 9999px;
    margin-bottom: 0.75rem;
    font-size: 2rem;
    background: rgba(255,255,255,0.1);
    backdrop-filter: blur(6px);
    box-shadow: inset 0 1px 1px rgba(255,255,255,0.3), 0 8px 16px rgba(0,0,0,0.2);
  }
  .saturn-title {
    font-size: 1.45rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em;
    text-shadow: 0 2px 6px rgba(0,0,0,0.25);
  }
  .saturn-multiplier {
    display: inline-block;
    font-size: 2.1rem !important;
    font-weight: 900 !important;
    line-height: 1;
    padding: 0.2rem 0.9rem;
    border-radius: 9999px;
    margin: 0.5rem 0;
    letter-spacing: -0.03em;
  }
  .multiplier-gold {
    color: #ffd700;
    background: rgba(0, 0, 0, 0.25);
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.15);
    text-shadow: 0 0 12px rgba(255, 215, 0, 0.45);
  }
  .multiplier-dark {
    color: #0b2e59;
    background: rgba(255, 255, 255, 0.35);
    text-shadow: none;
  }
  .multiplier-black {
    color: #ffd700;
    background: rgba(255, 215, 0, 0.12);
    border: 1px solid rgba(255, 215, 0, 0.35);
    text-shadow: 0 0 12px rgba(255, 215, 0, 0.5);
  }
</style>
"""

if 'id="premium-saturn-cards"' not in s:
    s = s.replace("</head>", premium_css + "\n</head>")

# 2) Reemplazar visualmente las tarjetas mediante clases si el HTML las contiene
# Nota: Añadimos clases a los contenedores comunes de las 3 tarjetas.
s = s.replace('bg-[#0b2e59]', 'saturn-card saturn-card-blue bg-[#0b2e59]')
s = s.replace('bg-[#f5b800]', 'saturn-card saturn-card-gold bg-[#f5b800]')
s = s.replace('bg-[#1a1a1a]', 'saturn-card saturn-card-dark bg-[#1a1a1a]')
s = s.replace('bg-[#121417]', 'saturn-card saturn-card-dark bg-[#121417]')
s = s.replace('bg-black', 'saturn-card saturn-card-dark bg-black')

# 3) Hacer que los emojis/iconos de Saturno tengan contenedor premium
s = s.replace('text-4xl mb-2', 'saturn-icon-wrap text-4xl mb-2')
s = s.replace('text-5xl mb-2', 'saturn-icon-wrap text-5xl mb-2')

# 4) Reforzar los multiplicadores (1x, 1.5x, 2x) con etiquetas tipo cápsula
s = re.sub(
    r'(<div[^>]*class="[^"]*text-4xl[^"]*font-black[^"]*text-yellow-400[^"]*"[^>]*>)(1x|1\.5x|2x)(</div>)',
    r'<div class="saturn-multiplier multiplier-gold">\2</div>',
    s
)
s = re.sub(
    r'(<div[^>]*class="[^"]*text-4xl[^"]*font-black[^"]*text-\[#0b2e59\][^"]*"[^>]*>)(1x|1\.5x|2x)(</div>)',
    r'<div class="saturn-multiplier multiplier-dark">\2</div>',
    s
)

# 5) Añadir un espaciado más limpio entre tarjetas
s = s.replace('space-y-4', 'space-y-6')

open(p, "w", encoding="utf-8").write(s)
print("✅ Tarjetas de Saturno actualizadas con estilo premium")
