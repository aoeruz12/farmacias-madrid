import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

css = """
<style id="fm-carrusel-fix">
  .fm-cards-grid{
    display:flex !important;
    flex-direction:row !important;
    flex-wrap:nowrap !important;
    overflow-x:auto !important;
    overflow-y:hidden !important;
    scroll-snap-type:x mandatory;
    -webkit-overflow-scrolling:touch;
    gap:.7rem !important;
    padding:.2rem .1rem .9rem !important;
    grid-template-columns:none !important;
    scrollbar-width:none;
  }
  .fm-cards-grid::-webkit-scrollbar{display:none}
  .fm-cards-grid > .fm-bank-card{
    flex:0 0 72% !important;
    max-width:260px !important;
    min-width:220px !important;
    scroll-snap-align:center;
    aspect-ratio:1.58/1;
    border-radius:15px !important;
    padding:10px 12px 9px !important;
    min-height:0 !important;
  }
  .fm-number{font-size:clamp(.85rem,3.1vw,1.05rem) !important;letter-spacing:.05em !important}
  .fm-tier-pill{font-size:.5rem !important;padding:1px 5px !important}
  .fm-chip{width:30px !important;height:22px !important}
  .fm-nfc{width:16px !important;height:16px !important}
  .fm-account{font-size:.54rem !important;gap:.25rem !important}
  .fm-account svg{width:13px !important;height:13px !important}
  .fm-holder,.fm-valid-value{font-size:.52rem !important}
  .fm-valid-label{font-size:.44rem !important}
  .fm-mc{width:34px !important;height:21px !important;right:10px !important;bottom:8px !important}
  .fm-mc span{width:20px !important;height:20px !important}
  .fm-card-art{width:44% !important;right:-8px !important;top:18% !important}
  .fm-brand-logo{width:24px !important;height:24px !important}
  .fm-brand-text .farm{font-size:.38rem !important}
  .fm-brand-text .madrid{font-size:.68rem !important}
</style>
"""
s = re.sub(r'<style id="fm-carrusel-fix">.*?</style>', '', s, flags=re.S)
s = s.replace("</head>", css + "\n</head>")
open(p, "w", encoding="utf-8").write(s)
print("✅ Tarjetas en una sola línea (carrusel)")
