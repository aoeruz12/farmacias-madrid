html = '''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Farmacias Madrid — Bienvenido</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
  <script src="https://unpkg.com/lucide@latest"></script>
  <style>
    body { font-family:'Inter',sans-serif; background:#F4F7FB; color:#092D62; min-height:100vh; overflow-x:hidden; }
    .hero-azul {
      background:
        radial-gradient(circle at 85% 30%, rgba(8,121,201,.45), transparent 55%),
        linear-gradient(180deg, #092D62 0%, #0757A6 65%, #0879C9 100%);
      clip-path: ellipse(130% 100% at 50% 0%);
    }
    .btn-clinicas { background: linear-gradient(135deg,#092D62,#0757A6); color:#fff; }
    .btn-particulares { background: linear-gradient(135deg,#F5B914,#e0a500); color:#092D62; }
    .card { border-radius:1.25rem; box-shadow:0 8px 28px rgba(9,45,98,.18); }
  </style>
</head>
<body class="relative">

  <!-- HERO AZUL -->
  <div class="hero-azul text-white pt-8 pb-20 px-4 relative overflow-hidden">
    <!-- avión de fondo sutil -->
    <img src="static/img/hero/hero-avion.webp" alt="" class="absolute right-0 top-10 w-72 opacity-20 pointer-events-none">
    <div class="max-w-md mx-auto text-center relative z-10">
      <img src="static/img/logos/logo-madrid.png" alt="Farmacias Madrid" class="h-14 mx-auto mb-4 brightness-0 invert">
      <div class="inline-flex items-center gap-2 border border-white/30 rounded-full px-4 py-1 text-xs font-bold mb-3">
        <i data-lucide="user" class="w-4 h-4"></i> ENTRADA 2
      </div>
      <h1 class="text-3xl font-black mb-2">Bienvenido</h1>
      <div class="w-10 h-1 bg-[#F5B914] rounded mx-auto mb-3"></div>
      <p class="text-sm text-white/80">Elige cómo quieres ingresar y accede a los mejores precios de especialidad en México.</p>
    </div>
  </div>

  <!-- CONTENIDO -->
  <main class="px-4 -mt-10 pb-10">
    <div class="max-w-md mx-auto">

      <!-- CLÍNICAS Y HOSPITALES -->
      <a href="registro_mayoreo.html" class="card btn-clinicas relative block p-5 mb-4">
        <span class="absolute -top-3 right-4 bg-[#F5B914] text-[#092D62] text-[10px] font-black px-3 py-1 rounded-full">RECOMENDADO</span>
        <div class="flex items-center gap-4">
          <div class="w-14 h-14 rounded-full bg-white/10 flex items-center justify-center">
            <i data-lucide="building-2" class="w-8 h-8"></i>
          </div>
          <div class="flex-1">
            <p class="text-lg font-black leading-tight">CLÍNICAS Y HOSPITALES</p>
            <p class="text-sm font-bold text-[#F5B914]">Precios mayoreo / especial</p>
            <p class="text-xs text-white/80">Precios para clínicas, hospitales y otras farmacias</p>
          </div>
          <div class="w-10 h-10 rounded-full bg-[#F5B914] text-[#092D62] flex items-center justify-center">
            <i data-lucide="arrow-right" class="w-5 h-5"></i>
          </div>
        </div>
      </a>

      <!-- PARTICULARES -->
      <a href="login_particular.html" class="card btn-particulares block p-5 mb-6">
        <div class="flex items-center gap-4">
          <div class="w-14 h-14 rounded-full bg-white/40 flex items-center justify-center">
            <i data-lucide="user" class="w-8 h-8"></i>
          </div>
          <div class="flex-1">
            <p class="text-lg font-black leading-tight">PARTICULARES</p>
            <p class="text-sm font-bold">Precios público</p>
          </div>
          <div class="w-10 h-10 rounded-full bg-white text-[#092D62] flex items-center justify-center">
            <i data-lucide="arrow-right" class="w-5 h-5"></i>
          </div>
        </div>
      </a>

      <div class="flex items-center gap-2 mb-4">
        <div class="flex-1 h-px bg-slate-200"></div>
        <span class="text-xs text-slate-400">o continúa con</span>
        <div class="flex-1 h-px bg-slate-200"></div>
      </div>

      <!-- Crear cuenta -->
      <a href="crear_cuenta.html" class="card bg-white flex items-center justify-between px-5 py-4 mb-4">
        <div class="flex items-center gap-3">
          <i data-lucide="user-plus" class="w-6 h-6 text-[#092D62]"></i>
          <span class="font-black">Crear tu cuenta</span>
        </div>
        <i data-lucide="chevron-right" class="w-5 h-5 text-[#092D62]"></i>
      </a>

      <!-- Invitado -->
      <div class="text-center mb-6">
        <a href="index_v2.html" class="text-[#092D62] font-bold underline">Entrar como invitado</a>
        <i data-lucide="arrow-right" class="inline w-4 h-4"></i>
      </div>

      <div class="flex items-center gap-2 mb-4">
        <div class="flex-1 h-px bg-slate-200"></div>
        <span class="text-xs text-slate-400">Ingresa con</span>
        <div class="flex-1 h-px bg-slate-200"></div>
      </div>

      <!-- Redes -->
      <div class="grid grid-cols-3 gap-4 mb-8 text-center">
        <button onclick="loginSocial('Google')" class="flex flex-col items-center gap-1">
          <div class="w-12 h-12 rounded-full bg-white shadow flex items-center justify-center">
            <img src="https://developers.google.com/identity/images/g-logo.png" class="w-6 h-6" alt="Google">
          </div>
          <span class="text-xs font-bold">Google</span>
        </button>
        <button onclick="loginSocial('Apple')" class="flex flex-col items-center gap-1">
          <div class="w-12 h-12 rounded-full bg-white shadow flex items-center justify-center">
            <img src="https://upload.wikimedia.org/wikipedia/commons/f/fa/Apple_logo_black.svg" class="w-6 h-6" alt="Apple">
          </div>
          <span class="text-xs font-bold">Apple</span>
        </button>
        <button onclick="loginSocial('Facebook')" class="flex flex-col items-center gap-1">
          <div class="w-12 h-12 rounded-full bg-white shadow flex items-center justify-center">
            <img src="https://upload.wikimedia.org/wikipedia/commons/5/51/Facebook_f_logo_%282019%29.svg" class="w-6 h-6" alt="Facebook">
          </div>
          <span class="text-xs font-bold">Facebook</span>
        </button>
      </div>

      <p class="text-center text-xs font-bold text-[#092D62]">Farmacias Madrid © 2024</p>
      <p class="text-center text-[11px] text-slate-500">Alta especialidad · Atención confiable · Logística express</p>
      <div class="w-6 h-0.5 bg-[#F5B914] rounded mx-auto mt-2"></div>
    </div>
  </main>

  <script>
    lucide.createIcons();
    function loginSocial(red) {
      alert('Login con ' + red + ' — pendiente de configurar credenciales OAuth');
    }
  </script>
</body>
</html>'''
open("login.html", "w", encoding="utf-8").write(html)
print("✅ login.html recreado estilo ENTRADA 2 con tarjetas y botones funcionales")
