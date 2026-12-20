import re

p = "login.html"
s = open(p, encoding="utf-8").read()

body_nuevo = '''<body class="bg-[#F4F7FB] text-[#092D62]">
  <div style="height:100dvh; display:flex; flex-direction:column; overflow:hidden;">

    <!-- HERO con logo grande y buen aire -->
    <div class="hero-azul text-white px-4 pt-5 pb-7 shrink-0">
      <div class="max-w-md mx-auto flex flex-col items-center">
        <img src="static/img/logos/logo-login.png" alt="Farmacias Madrid"
             style="height:6.5rem; width:auto; max-width:100%; object-fit:contain;" class="mb-3">
        <h1 class="text-lg font-black leading-tight text-center">Medicamentos de especialidad<br>y hospitalarios</h1>
        <div class="w-10 h-1 bg-[#F5B914] rounded mx-auto mt-2"></div>
      </div>
    </div>

    <!-- CONTENIDO: reparte el aire de forma uniforme y pega el footer abajo -->
    <main class="flex-1 flex flex-col justify-evenly px-3 py-2 overflow-hidden">
      <div class="max-w-md w-full mx-auto flex flex-col gap-2.5">

        <a href="registro_mayoreo.html" class="card btn-clinicas relative block p-3.5">
          <span class="absolute -top-2 right-3 bg-[#F5B914] text-[#092D62] text-[9px] font-black px-2 py-0.5 rounded-full">RECOMENDADO</span>
          <div class="flex items-center gap-2.5">
            <div class="w-10 h-10 rounded-full bg-white/10 flex items-center justify-center"><i data-lucide="building-2" class="w-5 h-5"></i></div>
            <div class="flex-1">
              <p class="text-xs font-black leading-tight">CLÍNICAS Y HOSPITALES</p>
              <p class="text-[10px] font-bold text-[#F5B914]">Precios mayoreo / especial</p>
            </div>
            <div class="w-8 h-8 rounded-full bg-[#F5B914] text-[#092D62] flex items-center justify-center"><i data-lucide="arrow-right" class="w-4 h-4"></i></div>
          </div>
        </a>

        <a href="login_particular.html" class="card btn-particulares block p-3.5">
          <div class="flex items-center gap-2.5">
            <div class="w-10 h-10 rounded-full bg-white/40 flex items-center justify-center"><i data-lucide="user" class="w-5 h-5"></i></div>
            <div class="flex-1">
              <p class="text-xs font-black leading-tight">PARTICULARES</p>
              <p class="text-[10px] font-bold">Precios público</p>
            </div>
            <div class="w-8 h-8 rounded-full bg-white text-[#092D62] flex items-center justify-center"><i data-lucide="arrow-right" class="w-4 h-4"></i></div>
          </div>
        </a>

        <p class="text-center text-[10px] text-slate-400">o continúa con</p>

        <a href="crear_cuenta.html" class="card bg-white flex items-center justify-between px-4 py-3.5">
          <div class="flex items-center gap-2.5">
            <i data-lucide="user-plus" class="w-5 h-5"></i>
            <span class="text-sm font-black">Crear tu cuenta</span>
          </div>
          <i data-lucide="chevron-right" class="w-4 h-4"></i>
        </a>

        <div class="text-center">
          <a href="index_v2.html" class="text-xs font-bold underline">Entrar como invitado <i data-lucide="arrow-right" class="inline w-3 h-3"></i></a>
        </div>

        <p class="text-center text-[10px] text-slate-400">Ingresa con</p>

        <div class="grid grid-cols-3 gap-3 text-center">
          <button onclick="loginSocial('Google')" class="flex flex-col items-center gap-1.5">
            <div class="w-11 h-11 rounded-full bg-white shadow flex items-center justify-center"><img src="https://developers.google.com/identity/images/g-logo.png" class="w-5 h-5" alt="Google"></div>
            <span class="text-[10px] font-bold">Google</span>
          </button>
          <button onclick="loginSocial('Apple')" class="flex flex-col items-center gap-1.5">
            <div class="w-11 h-11 rounded-full bg-white shadow flex items-center justify-center"><img src="https://upload.wikimedia.org/wikipedia/commons/f/fa/Apple_logo_black.svg" class="w-5 h-5" alt="Apple"></div>
            <span class="text-[10px] font-bold">Apple</span>
          </button>
          <button onclick="loginSocial('Facebook')" class="flex flex-col items-center gap-1.5">
            <div class="w-11 h-11 rounded-full bg-white shadow flex items-center justify-center"><img src="https://upload.wikimedia.org/wikipedia/commons/5/51/Facebook_f_logo_%282019%29.svg" class="w-5 h-5" alt="Facebook"></div>
            <span class="text-[10px] font-bold">Facebook</span>
          </button>
        </div>

      </div>

      <!-- Footer pegado al fondo real -->
      <div class="text-center shrink-0">
        <p class="text-[11px] font-black">Farmacias Madrid © 2024</p>
        <p class="text-[10px] text-slate-500">Alta especialidad · Atención confiable · Logística express</p>
        <div class="w-6 h-0.5 bg-[#F5B914] rounded mx-auto mt-1"></div>
      </div>
    </main>
  </div>

  <script>
    lucide.createIcons();
    function loginSocial(red) { alert('Login con ' + red + ' — pendiente de configurar credenciales OAuth'); }
  </script>
</body>'''

s = re.sub(r'<body.*?</body>', body_nuevo, s, flags=re.S)
open(p, "w", encoding="utf-8").write(s)
print("✅ Login balanceado: logo grande, botones con aire y footer al fondo")
