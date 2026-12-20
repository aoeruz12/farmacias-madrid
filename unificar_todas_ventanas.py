html_crear = '''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Crear cuenta — Farmacias Madrid</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<script src="https://unpkg.com/lucide@latest"></script>
<style>
body{font-family:'Inter',sans-serif;background:#F4F7FB;color:#092D62;height:100dvh;overflow:hidden;display:flex;flex-direction:column;margin:0;}
.hero-azul{background:radial-gradient(circle at 85% 30%,rgba(8,121,201,.45),transparent 55%),linear-gradient(180deg,#092D62 0%,#0757A6 65%,#0879C9 100%);clip-path:ellipse(130% 100% at 50% 0%);}
.card{border-radius:1.25rem;box-shadow:0 8px 28px rgba(9,45,98,.18);background:#fff;}
.btn-blue{background:linear-gradient(135deg,#0757A6,#0879C9);color:#fff;font-weight:800;border-radius:9999px;}
.step-num{background:#0757A6;color:#fff;width:24px;height:24px;border-radius:9999px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:11px;}
</style>
</head>
<body>
  <div class="hero-azul text-white px-4 pt-4 pb-6 shrink-0">
    <div class="max-w-md mx-auto flex flex-col items-center">
      <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" style="height:5.5rem;width:auto;" class="mb-2">
      <h1 class="text-base font-black leading-tight text-center">Crear tu cuenta normal</h1>
      <div class="w-10 h-1 bg-[#F5B914] rounded mx-auto mt-1"></div>
    </div>
  </div>
  <main class="flex-1 flex flex-col justify-evenly px-3 py-2 overflow-hidden">
    <div class="max-w-md w-full mx-auto flex flex-col gap-2">
      <div class="card p-3">
        <div class="flex items-center gap-2 mb-1"><span class="step-num">1</span><p class="text-xs font-black">Ingresa tu número de teléfono</p></div>
        <div class="flex items-center border rounded-xl px-2 py-1.5 gap-2">
          <i data-lucide="phone" class="w-4 h-4"></i>
          <input id="tel" type="tel" placeholder="Número de teléfono" class="flex-1 outline-none text-xs">
        </div>
      </div>
      <div class="card p-3">
        <div class="flex items-center gap-2 mb-1"><span class="step-num">2</span><p class="text-xs font-black">Código por SMS / WhatsApp</p></div>
        <div class="flex justify-center gap-2">
          <input class="w-10 h-10 border rounded-xl text-center text-lg font-black" maxlength="1">
          <input class="w-10 h-10 border rounded-xl text-center text-lg font-black" maxlength="1">
          <input class="w-10 h-10 border rounded-xl text-center text-lg font-black" maxlength="1">
          <input class="w-10 h-10 border rounded-xl text-center text-lg font-black" maxlength="1">
        </div>
      </div>
      <div class="card p-3 flex items-center gap-2">
        <span class="step-num">3</span>
        <div class="flex-1">
          <p class="text-xs font-black">Listo, tu cuenta queda creada</p>
          <p class="text-[10px] text-slate-500">Cliente Farmacias Madrid</p>
        </div>
        <img src="static/img/logos/logo-login.png" class="h-7">
      </div>
      <button onclick="generar()" class="btn-blue py-2.5 text-xs">Generar mi cuenta automáticamente</button>
      <p class="text-[10px] text-slate-500 text-center">Sin usuario, sin contraseña, solo con tu teléfono.</p>
    </div>
    <div class="text-center">
      <p class="text-[10px] font-black">Farmacias Madrid © 2024</p>
      <p class="text-[9px] text-slate-500">Alta especialidad · Atención confiable · Logística express</p>
      <div class="w-5 h-0.5 bg-[#F5B914] rounded mx-auto mt-1"></div>
    </div>
  </main>
  <script>
    lucide.createIcons();
    function generar(){
      const t=document.getElementById('tel').value.trim();
      if(t.length<10){alert('Ingresa un número válido');return;}
      localStorage.setItem('rol','particular');
      localStorage.setItem('telefono',t);
      window.location.href='index_v2.html';
    }
  </script>
</body>
</html>'''

html_part = '''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Acceso Particulares — Farmacias Madrid</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<script src="https://unpkg.com/lucide@latest"></script>
<style>
body{font-family:'Inter',sans-serif;background:#F4F7FB;color:#092D62;height:100dvh;overflow:hidden;display:flex;flex-direction:column;margin:0;}
.hero-azul{background:radial-gradient(circle at 85% 30%,rgba(8,121,201,.45),transparent 55%),linear-gradient(180deg,#092D62 0%,#0757A6 65%,#0879C9 100%);clip-path:ellipse(130% 100% at 50% 0%);}
.card{border-radius:1.25rem;box-shadow:0 8px 28px rgba(9,45,98,.18);background:#fff;}
.btn-blue{background:linear-gradient(135deg,#0757A6,#0879C9);color:#fff;font-weight:800;border-radius:9999px;}
</style>
</head>
<body>
  <div class="hero-azul text-white px-4 pt-4 pb-6 shrink-0">
    <div class="max-w-md mx-auto flex flex-col items-center">
      <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" style="height:5.5rem;width:auto;" class="mb-2">
      <h1 class="text-base font-black leading-tight text-center">Acceso Particulares</h1>
      <div class="w-10 h-1 bg-[#F5B914] rounded mx-auto mt-1"></div>
    </div>
  </div>
  <main class="flex-1 flex flex-col justify-evenly px-3 py-2 overflow-hidden">
    <div class="max-w-md w-full mx-auto flex flex-col gap-3">
      <p class="text-xs text-slate-500 text-center">Ingresa tu teléfono para recibir tu código</p>
      <div class="card p-3 flex items-center gap-2">
        <i data-lucide="phone" class="w-5 h-5"></i>
        <input id="tel" type="tel" placeholder="Número de teléfono" class="flex-1 outline-none text-sm">
      </div>
      <button onclick="pedirCodigo()" class="btn-blue py-2.5 text-xs">Continuar</button>
    </div>
    <div class="text-center">
      <p class="text-[10px] font-black">Farmacias Madrid © 2024</p>
      <p class="text-[9px] text-slate-500">Alta especialidad · Atención confiable · Logística express</p>
      <div class="w-5 h-0.5 bg-[#F5B914] rounded mx-auto mt-1"></div>
    </div>
  </main>
  <div id="modal" class="hidden fixed inset-0 bg-black/60 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-sm w-full p-5 text-center">
      <h2 class="text-base font-black mb-1">Código enviado</h2>
      <p class="text-[10px] text-slate-500 mb-3">Ingresa el código de 4 dígitos</p>
      <div class="flex justify-center gap-2 mb-3">
        <input class="w-10 h-10 border rounded-xl text-center text-lg font-black" maxlength="1">
        <input class="w-10 h-10 border rounded-xl text-center text-lg font-black" maxlength="1">
        <input class="w-10 h-10 border rounded-xl text-center text-lg font-black" maxlength="1">
        <input class="w-10 h-10 border rounded-xl text-center text-lg font-black" maxlength="1">
      </div>
      <button onclick="entrar()" class="btn-blue w-full py-2.5 text-xs">Entrar</button>
    </div>
  </div>
  <script>
    lucide.createIcons();
    function pedirCodigo(){
      const t=document.getElementById('tel').value.trim();
      if(t.length<10){alert('Ingresa un teléfono válido');return;}
      document.getElementById('modal').classList.remove('hidden');
    }
    function entrar(){
      localStorage.setItem('rol','particular');
      localStorage.setItem('telefono',document.getElementById('tel').value);
      window.location.href='index_v2.html';
    }
  </script>
</body>
</html>'''

html_may = '''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Registro Mayorista — Farmacias Madrid</title>
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<script src="https://unpkg.com/lucide@latest"></script>
<style>
body{font-family:'Inter',sans-serif;background:#F4F7FB;color:#092D62;height:100dvh;overflow:hidden;display:flex;flex-direction:column;margin:0;}
.hero-azul{background:radial-gradient(circle at 85% 30%,rgba(8,121,201,.45),transparent 55%),linear-gradient(180deg,#092D62 0%,#0757A6 65%,#0879C9 100%);clip-path:ellipse(130% 100% at 50% 0%);}
.card{border-radius:1.25rem;box-shadow:0 8px 28px rgba(9,45,98,.18);background:#fff;}
.btn-blue{background:linear-gradient(135deg,#0757A6,#0879C9);color:#fff;font-weight:800;border-radius:9999px;}
</style>
</head>
<body>
  <div class="hero-azul text-white px-4 pt-4 pb-6 shrink-0">
    <div class="max-w-md mx-auto flex flex-col items-center">
      <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid" style="height:5.5rem;width:auto;" class="mb-2">
      <h1 class="text-base font-black leading-tight text-center">Registro Mayorista</h1>
      <div class="w-10 h-1 bg-[#F5B914] rounded mx-auto mt-1"></div>
    </div>
  </div>
  <main class="flex-1 flex flex-col justify-evenly px-3 py-2 overflow-hidden">
    <div class="max-w-md w-full mx-auto flex flex-col gap-2">
      <div class="card p-3 flex flex-col gap-1.5">
        <input id="negocio" placeholder="Nombre del negocio" class="border rounded-xl px-2 py-1.5 text-xs">
        <input id="rfc" placeholder="RFC (opcional)" class="border rounded-xl px-2 py-1.5 text-xs">
        <input id="responsable" placeholder="Responsable" class="border rounded-xl px-2 py-1.5 text-xs">
        <input id="correo" placeholder="Correo" class="border rounded-xl px-2 py-1.5 text-xs">
        <input id="tel" placeholder="Teléfono" class="border rounded-xl px-2 py-1.5 text-xs">
        <input id="domicilio" placeholder="Domicilio comercial" class="border rounded-xl px-2 py-1.5 text-xs">
      </div>
      <button onclick="enviarSolicitud()" class="btn-blue py-2.5 text-xs">Enviar solicitud</button>
      <p class="text-[10px] text-slate-500 text-center">Tu solicitud será revisada y te contactaremos por WhatsApp.</p>
    </div>
    <div class="text-center">
      <p class="text-[10px] font-black">Farmacias Madrid © 2024</p>
      <p class="text-[9px] text-slate-500">Alta especialidad · Atención confiable · Logística express</p>
      <div class="w-5 h-0.5 bg-[#F5B914] rounded mx-auto mt-1"></div>
    </div>
  </main>
  <script>
    lucide.createIcons();
    function enviarSolicitud(){
      const negocio=document.getElementById('negocio').value.trim();
      const tel=document.getElementById('tel').value.trim();
      if(!negocio||tel.length<10){alert('Completa negocio y teléfono');return;}
      const msg=`Hola, quiero registro mayorista. Negocio: ${negocio}, Tel: ${tel}`;
      localStorage.setItem('rol','mayoreo');
      window.location.href='https://wa.me/527751450221?text='+encodeURIComponent(msg);
    }
  </script>
</body>
</html>'''

open("crear_cuenta.html","w",encoding="utf-8").write(html_crear)
open("login_particular.html","w",encoding="utf-8").write(html_part)
open("registro_mayoreo.html","w",encoding="utf-8").write(html_may)
print("✅ crear_cuenta, login_particular y registro_mayoreo con el mismo flow del login")
