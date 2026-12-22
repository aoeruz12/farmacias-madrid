import re

p = "index_v2.html"
s = open(p, encoding="utf-8").read()

# 1) CSS del wallet + tarjeta protagonista
css = """
<style id="fm-wallet-account">
  .fm-account-wallet{
    background:linear-gradient(180deg,#f4f7fc 0%,#eef2f8 100%);
    padding:1.35rem 1.15rem 2rem;
  }
  .fm-wallet-head{
    display:flex;
    align-items:center;
    justify-content:space-between;
    margin-bottom:1rem;
  }
  .fm-wallet-head h3{
    font-size:1.12rem;
    font-weight:900;
    color:#092D62;
    letter-spacing:-.01em;
  }
  .fm-wallet-head p{
    font-size:.74rem;
    color:#6b7a90;
  }
  .fm-wallet-badge{
    font-size:.62rem;
    font-weight:900;
    text-transform:uppercase;
    letter-spacing:.08em;
    color:#092D62;
    background:#F5B914;
    padding:.32rem .7rem;
    border-radius:9999px;
    box-shadow:0 4px 10px rgba(245,185,20,.35);
  }

  /* Tarjeta protagonista */
  .fm-wallet-hero{
    position:relative;
    margin:0 auto .9rem;
    max-width:390px;
    border-radius:20px;
    aspect-ratio:1.58/1;
    overflow:hidden;
    color:#fff;
    box-shadow:0 24px 45px -14px rgba(9,45,98,.65), 0 8px 16px rgba(0,0,0,.18);
    transition:transform .25s ease;
  }
  .fm-wallet-hero:active{transform:scale(.985)}
  .fm-wallet-hero.fm-card-blue{
    background:
      radial-gradient(circle at 85% 25%, rgba(0,140,255,.55) 0%, transparent 55%),
      linear-gradient(135deg,#042452 0%,#0a4ca8 48%,#03193d 100%);
  }
  .fm-wallet-hero.fm-card-gold{
    background:
      radial-gradient(circle at 82% 30%, rgba(255,245,180,.55) 0%, transparent 55%),
      linear-gradient(135deg,#ffd742 0%,#f5b914 52%,#d89300 100%);
    color:#092D62;
  }
  .fm-wallet-hero.fm-card-black{
    background:
      radial-gradient(circle at 85% 30%, rgba(255,205,80,.16) 0%, transparent 55%),
      linear-gradient(135deg,#262626 0%,#101010 52%,#050505 100%);
    border:1px solid rgba(245,185,20,.25);
  }

  /* Saldo sobre la tarjeta */
  .fm-wallet-hero .fm-balance-overlay{
    position:absolute;
    left:18px;
    bottom:14px;
    z-index:6;
    background:rgba(0,0,0,.28);
    backdrop-filter:blur(4px);
    padding:.42rem .75rem;
    border-radius:12px;
    border:1px solid rgba(255,255,255,.22);
  }
  .fm-card-gold .fm-balance-overlay{
    background:rgba(255,255,255,.42);
    border-color:rgba(9,45,98,.18);
  }
  .fm-balance-overlay small{
    display:block;
    font-size:.5rem;
    font-weight:800;
    letter-spacing:.12em;
    text-transform:uppercase;
    opacity:.85;
  }
  .fm-balance-overlay strong{
    font-size:1.25rem;
    font-weight:900;
    letter-spacing:-.02em;
    line-height:1.1;
  }
  .fm-balance-overlay span{
    font-size:.62rem;
    font-weight:800;
    opacity:.9;
    margin-left:4px;
  }

  /* Grid de métricas y acciones */
  .fm-wallet-stats{
    display:grid;
    grid-template-columns:repeat(3,minmax(0,1fr));
    gap:.6rem;
    max-width:390px;
    margin:0 auto 1rem;
  }
  .fm-wallet-stat{
    background:#fff;
    border-radius:14px;
    padding:.7rem .55rem;
    text-align:center;
    box-shadow:0 6px 14px rgba(9,45,98,.08);
    border:1px solid rgba(9,45,98,.06);
  }
  .fm-wallet-stat strong{
    display:block;
    font-size:.95rem;
    font-weight:900;
    color:#092D62;
  }
  .fm-wallet-stat span{
    font-size:.58rem;
    font-weight:800;
    text-transform:uppercase;
    letter-spacing:.06em;
    color:#7c8ba1;
  }

  .fm-wallet-actions{
    display:grid;
    grid-template-columns:1fr 1fr;
    gap:.65rem;
    max-width:390px;
    margin:0 auto 1rem;
  }
  .fm-wallet-btn{
    display:flex;
    align-items:center;
    justify-content:center;
    gap:.45rem;
    padding:.7rem .8rem;
    border-radius:14px;
    font-size:.78rem;
    font-weight:900;
    text-decoration:none;
    transition:transform .2s ease;
  }
  .fm-wallet-btn:active{transform:scale(.98)}
  .fm-wallet-btn.primary{
    background:linear-gradient(135deg,#092D62,#0a4ca8);
    color:#fff;
    box-shadow:0 10px 18px -8px rgba(9,45,98,.6);
  }
  .fm-wallet-btn.gold{
    background:linear-gradient(135deg,#ffd742,#f5b914);
    color:#092D62;
    box-shadow:0 10px 18px -8px rgba(245,185,20,.55);
  }

  /* Progreso de nivel */
  .fm-wallet-progress{
    max-width:390px;
    margin:0 auto 1rem;
    background:#fff;
    border-radius:16px;
    padding:.85rem .9rem;
    border:1px solid rgba(9,45,98,.07);
    box-shadow:0 8px 18px rgba(9,45,98,.07);
  }
  .fm-wallet-progress-head{
    display:flex;
    justify-content:space-between;
    font-size:.7rem;
    font-weight:800;
    color:#092D62;
    margin-bottom:.45rem;
  }
  .fm-progress-track{
    height:8px;
    border-radius:9999px;
    background:#e6ecf5;
    overflow:hidden;
  }
  .fm-progress-fill{
    height:100%;
    border-radius:9999px;
    background:linear-gradient(90deg,#092D62,#F5B914);
    width:62%;
  }
  .fm-wallet-progress small{
    display:block;
    margin-top:.4rem;
    font-size:.62rem;
    color:#6b7a90;
  }

  /* Lista de movimientos */
  .fm-wallet-moves{
    max-width:390px;
    margin:0 auto;
    background:#fff;
    border-radius:16px;
    padding:.4rem .8rem;
    border:1px solid rgba(9,45,98,.07);
    box-shadow:0 8px 18px rgba(9,45,98,.06);
  }
  .fm-move-item{
    display:flex;
    align-items:center;
    justify-content:space-between;
    padding:.65rem 0;
    border-bottom:1px solid #eef2f8;
  }
  .fm-move-item:last-child{border-bottom:none}
  .fm-move-item strong{
    display:block;
    font-size:.76rem;
    color:#092D62;
  }
  .fm-move-item span{
    font-size:.62rem;
    color:#7c8ba1;
  }
  .fm-move-amount{
    font-weight:900;
    color:#092D62;
  }
  .fm-move-amount.plus{color:#0e9f6e}
</style>
"""
if 'id="fm-wallet-account"' in s:
    s = re.sub(r'<style id="fm-wallet-account">.*?</style>', '', s, flags=re.S)
s = s.replace("</head>", css + "\n</head>")

# 2) Reutilizar el mismo diseño de tarjeta del home (si ya existe) o crearlo
# Buscamos la sección "Saturnos acumulados" en Mi Cuenta para insertar el wallet justo antes o dentro
wallet_block = '''
    <!-- WALLET SATURNO (TARJETA PRINCIPAL) -->
    <div class="fm-account-wallet">
      <div class="fm-wallet-head">
        <div>
          <h3>Mi Monedero Saturno</h3>
          <p>Tarjeta digital · Nivel activo</p>
        </div>
        <span class="fm-wallet-badge">Activo</span>
      </div>

      <!-- TARJETA PRINCIPAL (se clona visual del home, nivel dinámico) -->
      <div id="walletHeroCard" class="fm-wallet-hero fm-bank-card fm-card-blue">
        <div class="fm-card-ribbon"></div>
        <div class="fm-card-art">
          <!-- La cápsula se rellena o se mantiene por CSS/SVG del home -->
        </div>
        <div class="fm-mc"><span></span><span></span></div>
        <div class="fm-row">
          <div class="fm-brand">
            <div class="fm-brand-text">
              <span class="farm">FARMACIAS</span>
              <span class="madrid">MADRID</span>
            </div>
          </div>
          <div class="fm-account">
            <span class="fm-account-divider"></span>
            <span>Mi Cuenta</span>
          </div>
        </div>
        <div class="fm-chip-row">
          <div class="fm-chip" style="width:42px;height:30px;border-radius:6px;background:linear-gradient(135deg,#fff0a6,#e6b422,#9c6e08);border:1px solid #7d5b06;"></div>
          <span class="fm-nfc">)))</span>
        </div>
        <div class="fm-number-row">
          <span class="fm-number" id="walletNumber">1234 5678 9012 3456</span>
          <span class="fm-tier-pill" id="walletTierPill">Anillo</span>
        </div>
        <div class="fm-footer">
          <div class="fm-valid-label">Titular</div>
          <div class="fm-holder" id="walletHolder">TU NOMBRE AQUÍ</div>
        </div>
        <div class="fm-balance-overlay">
          <small>Saldo Saturno</small>
          <strong id="walletBalance">0</strong><span>pts</span>
        </div>
      </div>

      <!-- Métricas -->
      <div class="fm-wallet-stats">
        <div class="fm-wallet-stat"><strong id="statMultiplier">1x</strong><span>Multiplicador</span></div>
        <div class="fm-wallet-stat"><strong id="statLevel">Anillo</strong><span>Nivel</span></div>
        <div class="fm-wallet-stat"><strong id="statPurchases">0</strong><span>Compras</span></div>
      </div>

      <!-- Acciones -->
      <div class="fm-wallet-actions">
        <a href="#catalogo" class="fm-wallet-btn primary">Comprar y ganar</a>
        <a href="#historial" class="fm-wallet-btn gold">Ver movimientos</a>
      </div>

      <!-- Progreso -->
      <div class="fm-wallet-progress">
        <div class="fm-wallet-progress-head">
          <span>Progreso a Tormenta</span>
          <span id="walletProgressPct">62%</span>
        </div>
        <div class="fm-progress-track">
          <div class="fm-progress-fill" id="walletProgressFill" style="width:62%"></div>
        </div>
        <small>Compra más para subir de nivel y multiplicar tus Saturnos.</small>
      </div>

      <!-- Movimientos recientes (se llena con JS existente) -->
      <div class="fm-wallet-moves" id="walletRecentMoves">
        <div class="fm-move-item">
          <div><strong>Compra en Farmacias Madrid</strong><span>Hace un momento</span></div>
          <div class="fm-move-amount plus">+1 Saturno</div>
        </div>
        <div class="fm-move-item">
          <div><strong>Bono de bienvenida</strong><span>Hace 2 días</span></div>
          <div class="fm-move-amount plus">+5 Saturnos</div>
        </div>
      </div>
    </div>
'''

# 3) Insertar el bloque justo debajo de "Tus puntos Saturno, historial y donaciones"
anchor = "Tus puntos Saturno, historial y donaciones"
idx = s.find(anchor)
if idx != -1:
    close_p = s.find("</p>", idx)
    if close_p != -1:
        insert_at = close_p + 4
        s = s[:insert_at] + "\n" + wallet_block + "\n" + s[insert_at:]
        print("✅ Wallet insertado después del subtítulo de Mi Cuenta")
    else:
        print("⚠️ No se encontró cierre </p>")
else:
    print("⚠️ No se encontró el ancla 'Tus puntos Saturno, historial y donaciones'")

# 4) Script JS que actualiza la tarjeta del wallet con datos reales del usuario
js = """
<script id="fm-wallet-sync">
document.addEventListener('DOMContentLoaded', () => {
  const hero = document.getElementById('walletHeroCard');
  if (!hero) return;

  // Intenta leer datos globales existentes (ajusta según tu app)
  const user = window.usuarioActual || window.user || {};
  const saldo = user.saturnos ?? window.saturnos ?? 0;
  const nivel = (user.nivel || window.nivel || 'Anillo').toLowerCase();

  const holderEl = document.getElementById('walletHolder');
  if (holderEl && user.nombre) holderEl.textContent = user.nombre.toUpperCase();

  const balanceEl = document.getElementById('walletBalance');
  if (balanceEl) balanceEl.textContent = saldo;

  const tierPill = document.getElementById('walletTierPill');
  const statLevel = document.getElementById('statLevel');
  const statMult = document.getElementById('statMultiplier');
  const numEl = document.getElementById('walletNumber');

  hero.classList.remove('fm-card-blue','fm-card-gold','fm-card-black');
  if (nivel.includes('titan') || nivel.includes('titán')) {
    hero.classList.add('fm-card-black');
    if (tierPill) tierPill.textContent = 'Titán';
    if (statLevel) statLevel.textContent = 'Titán';
    if (statMult) statMult.textContent = '2x';
    if (numEl) numEl.textContent = '2x SATURNO';
  } else if (nivel.includes('tormenta')) {
    hero.classList.add('fm-card-gold');
    if (tierPill) tierPill.textContent = 'Tormenta';
    if (statLevel) statLevel.textContent = 'Tormenta';
    if (statMult) statMult.textContent = '1.5x';
    if (numEl) numEl.textContent = '1.5x SATURNO';
  } else {
    hero.classList.add('fm-card-blue');
    if (tierPill) tierPill.textContent = 'Anillo';
    if (statLevel) statLevel.textContent = 'Anillo';
    if (statMult) statMult.textContent = '1x';
    if (numEl) numEl.textContent = '1x SATURNO';
  }
});
</script>
"""
if 'id="fm-wallet-sync"' not in s:
    s = s.replace("</body>", js + "\n</body>")

open(p, "w", encoding="utf-8").write(s)
print("✅ Wallet completo insertado en Mi Cuenta")
