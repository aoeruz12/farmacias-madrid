p = "index_v2.html"
s = open(p, encoding="utf-8").read()

extra = """
<style id="fm-ocultar-cuenta-home">
  /* Mi Cuenta oculta en Home, visible solo cuando se activa vista cuenta */
  #mi-cuenta{display:none!important}
  body.fm-ver-cuenta #mi-cuenta{display:block!important}
  body.fm-ver-cuenta > main > section:not(#mi-cuenta),
  body.fm-ver-cuenta #carousel,
  body.fm-ver-cuenta #monederos{display:none!important}
</style>
<script id="fm-btn-cuenta-fix">
(function(){
  window.mostrarDonaciones = function(){
    document.body.classList.add('fm-ver-cuenta');
    document.getElementById('mi-cuenta')?.scrollIntoView({behavior:'smooth'});
  };
  window.volverInicio = function(){
    document.body.classList.remove('fm-ver-cuenta');
    window.scrollTo({top:0,behavior:'smooth'});
  };
  document.addEventListener('DOMContentLoaded', () => {
    // Botón Inicio de la barra inferior -> quita vista cuenta
    document.querySelectorAll('nav a').forEach(a => {
      if ((a.textContent||'').toLowerCase().includes('inicio')) {
        a.addEventListener('click', (e) => { e.preventDefault(); window.volverInicio(); });
      }
    });
  });
})();
</script>
"""

if 'id="fm-ocultar-cuenta-home"' not in s:
    s = s.replace("</body>", extra + "\n</body>")
    open(p, "w", encoding="utf-8").write(s)
    print("✅ Mi Cuenta oculta del Home y botón corregido")
else:
    print("ℹ️ Ya estaba aplicado")
