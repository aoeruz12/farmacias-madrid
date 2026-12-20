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
    body {
      font-family: 'Inter', sans-serif;
      background: #F4F7FB;
      color: #092D62;
      min-height: 100vh;
      overflow-x: hidden;
    }
    .bg-ondas {
      position: absolute;
      inset: 0;
      z-index: -1;
      background:
        radial-gradient(circle at 90% 10%, rgba(8,121,201,.25), transparent 45%),
        radial-gradient(circle at 10% 90%, rgba(7,87,166,.20), transparent 50%),
        linear-gradient(180deg, #EAF3FD 0%, #F4F7FB 55%, #FFFFFF 100%);
    }
    .btn-particulares {
      background: linear-gradient(135deg, #F5B914, #e0a500);
      color: #092D62;
      font-weight: 800;
      border-radius: 1.25rem;
    }
    .btn-clinicas {
      background: linear-gradient(135deg, #092D62, #0757A6);
      color: #fff;
      font-weight: 800;
      border-radius: 1.25rem;
    }
  </style>
</head>
<body class="min-h-screen flex flex-col relative">

  <div class="bg-ondas"></div>

  <main class="flex-1 px-4 py-8 flex flex-col items-center">
    <div class="max-w-md w-full">

      <!-- Logo -->
      <div class="flex justify-center mb-6">
        <img src="static/img/logos/logo-madrid.png" alt="Farmacias Madrid" class="h-16 w-auto">
      </div>

      <!-- Bienvenido -->
      <h1 class="text-3xl font-black text-center mb-1">Bienvenido</h1>
      <p class="text-center text-slate-600 mb-2">Accede a tu cuenta<br>y continúa</p>
      <div class="w-12 h-1 bg-[#F5B914] rounded mx-auto mb-8"></div>

      <!-- Botón Particulares -->
      <a href="login_particular.html"
         class="btn-particulares w-full flex items-center gap-4 p-4 mb-4 shadow-lg">
        <div class="w-12 h-12 rounded-full bg-white flex items-center justify-center">
          <i data-lucide="user" class="w-6 h-6 text-[#092D62]"></i>
        </div>
        <div class="flex-1 text-left">
          <p class="text-lg font-black leading-tight">PARTICULARES</p>
          <p class="text-xs font-normal text-[#092D62]/70">Precios público</p>
        </div>
        <i data-lucide="chevron-right" class="w-6 h-6"></i>
      </a>

      <!-- Botón Clínicas y Hospitales -->
      <a href="registro_mayoreo.html"
         class="btn-clinicas w-full flex items-center gap-4 p-4 mb-6 shadow-lg">
        <div class="w-12 h-12 rounded-full bg-white flex items-center justify-center">
          <i data-lucide="building-2" class="w-6 h-6 text-[#092D62]"></i>
        </div>
        <div class="flex-1 text-left">
          <p class="text-lg font-black leading-tight">CLÍNICAS Y HOSPITALES</p>
          <p class="text-xs font-normal text-white/80">- Precios mayoreo</p>
        </div>
        <i data-lucide="chevron-right" class="w-6 h-6"></i>
      </a>

      <!-- Crear cuenta -->
      <div class="text-center mb-4">
        <a href="crear_cuenta.html" class="text-[#092D62] font-black text-lg">Crear tu cuenta</a>
        <div class="w-10 h-1 bg-[#F5B914] rounded mx-auto mt-1"></div>
      </div>

      <!-- Invitado -->
      <a href="index_v2.html"
         class="w-full flex items-center justify-center gap-2 py-3 border border-slate-300 rounded-full text-sm font-bold text-[#092D62] mb-8">
        <i data-lucide="user-plus" class="w-5 h-5"></i> Entrar como invitado
      </a>

      <!-- Redes -->
      <div class="flex items-center gap-2 mb-4">
        <div class="flex-1 h-px bg-slate-200"></div>
        <span class="text-xs text-slate-400">O CONTINÚA CON</span>
        <div class="flex-1 h-px bg-slate-200"></div>
      </div>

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

      <!-- Footer -->
      <p class="text-center text-xs text-slate-500">Tu salud, nuestra prioridad</p>
      <div class="w-6 h-0.5 bg-[#F5B914] rounded mx-auto my-2"></div>
      <p class="text-center text-[11px] text-slate-400">© 2025 Farmacias Madrid</p>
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
print("✅ login.html creado con el diseño y botones funcionales")
