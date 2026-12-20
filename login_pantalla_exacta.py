p = "login.html"
s = open(p, encoding="utf-8").read()

# 1) Regresar el logo bueno
s = s.replace('static/img/logos/logo-madrid.png', 'static/img/logos/logo-login.png')

# 2) Que el body/main usen toda la altura de la pantalla y el contenido se reparta
s = s.replace('min-height:100dvh;', 'height:100dvh;')
s = s.replace('min-height:100vh;', 'height:100dvh;')

# Asegurar que el main ocupe todo y el footer quede abajo
s = s.replace('<main class="px-3 -mt-3 pb-12 w-full">', '<main class="flex-1 flex flex-col justify-between px-3 -mt-3 pb-4 w-full">')
s = s.replace('<main class="px-3 -mt-4 pb-12 w-full">', '<main class="flex-1 flex flex-col justify-between px-3 -mt-4 pb-4 w-full">')
s = s.replace('<main class="flex-1 px-3 py-2 flex flex-col items-center">', '<main class="flex-1 px-3 py-2 flex flex-col justify-between items-center">')

# 3) Ajustar el hero para que no tenga tanto padding inferior
s = s.replace('pb-20', 'pb-10')
s = s.replace('pt-3 pb-20', 'pt-3 pb-10')

# 4) Reducir un poco el título si es necesario para que quepa
s = s.replace('text-2xl font-black mb-1 text-center', 'text-xl font-black mb-1 text-center')

# 5) Asegurar que el bloque de redes y footer queden al fondo sin sobrar espacio
s = s.replace('mb-6 text-center', 'mb-3 text-center')
s = s.replace('mt-2 mb-6', 'mt-2 mb-3')

open(p, "w", encoding="utf-8").write(s)
print("✅ Logo bueno restaurado y login ajustado exacto al alto de pantalla")
