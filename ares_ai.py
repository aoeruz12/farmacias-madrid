import os, json, sqlite3, urllib.parse, re

DB = "productos.db"
WHATSAPP_DEFAULT = "527751450221"

def get_config():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM ares_config WHERE id=1")
    row = cur.fetchone()
    conn.close()
    if not row:
        return {
            "activo": 1, "whatsapp": WHATSAPP_DEFAULT, "umbral_caro": 5000,
            "bienvenida": "¡Hola! Soy Ares, tu asistente de Farmacias Madrid.",
            "horario": "Lun a Sáb 9:00 a 19:00", "respuestas_frecuentes": "{}"
        }
    d = dict(row)
    try:
        d["respuestas_frecuentes"] = json.loads(d.get("respuestas_frecuentes") or "{}")
    except Exception:
        d["respuestas_frecuentes"] = {}
    return d

def handoff_url(motivo=""):
    cfg = get_config()
    num = cfg.get("whatsapp") or WHATSAPP_DEFAULT
    base = "Hola, vengo desde la aplicación de Farmacias Madrid. Me gustaría recibir atención personalizada."
    if motivo:
        base += f" Motivo: {motivo}"
    return f"https://wa.me/{num}?text={urllib.parse.quote(base)}"

def buscar_productos(q, limit=6):
    import unicodedata, re
    q_limpio = (q or "").lower()
    q_limpio = unicodedata.normalize("NFD", q_limpio)
    q_limpio = "".join(c for c in q_limpio if unicodedata.category(c) != "Mn")
    q_limpio = re.sub(r"[¿?¡!.,;:()\[\]\"']", " ", q_limpio)
    tokens = [t for t in q_limpio.split() if len(t) >= 3 and t not in (
        "tienen","tienes","precio","cuanto","cuesta","medicamento","producto",
        "busco","quiero","para","por","favor","sirve","que","como","donde","estan","ubicados"
    )]
    if not tokens:
        return []
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    condiciones, params = [], []
    for t in tokens[:4]:
        condiciones.append("(LOWER(nombre) LIKE ? OR LOWER(principio_activo) LIKE ?)")
        params.extend([f"%{t}%", f"%{t}%"])
    sql = ("SELECT id_producto, nombre, principio_activo, presentacion, precio_venta_mxn, "
           "imagen_principal, disponibilidad, categoria, para_que_sirve, descripcion "
           "FROM productos WHERE " + " OR ".join(condiciones) + " LIMIT ?")
    params.append(limit)
    cur.execute(sql, params)
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def get_wallet(usuario_id):
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT saturnos, nivel FROM wallet_saturnos WHERE usuario_id=?", (usuario_id,))
    row = cur.fetchone()
    if not row:
        row = {"saturnos": 0, "nivel": "Anillo"}
    cur.execute("SELECT tipo, monto, descripcion, created_at FROM wallet_movimientos WHERE usuario_id=? ORDER BY id DESC LIMIT 5", (usuario_id,))
    movs = [dict(r) for r in cur.fetchall()]
    conn.close()
    return {"saturnos": row["saturnos"], "nivel": row["nivel"], "movimientos": movs}

def get_anticipa(usuario_id):
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT folio, monto, estado, fecha FROM anticipa_abonos WHERE usuario_id=? ORDER BY id DESC LIMIT 10", (usuario_id,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    total = sum(float(r["monto"] or 0) for r in rows if (r["estado"] or "").lower() in ("pagado", "aplicado", "confirmado"))
    return {"abonos": rows, "total_aplicado": total}

def detectar_handoff(texto, productos=None):
    t = (texto or "").lower()
    palabras = ["asesor", "humano", "persona", "whatsapp", "cotizar", "cotización", "mayoreo", "negociar"]
    if any(p in t for p in palabras):
        return True, "Solicitud de atención humana o cotización"
    cfg = get_config()
    umbral = float(cfg.get("umbral_caro") or 5000)
    if productos:
        for p in productos:
            try:
                if float(p.get("precio_venta_mxn") or 0) >= umbral:
                    return True, f"Producto de precio alto: {p.get('nombre','')}"
            except Exception:
                pass
    return False, ""

def _respuesta_reglas(texto, usuario_id=None, sesion_id=None):
    t = (texto or "").strip().lower()
    cfg = get_config()
    if not t:
        return {"reply": cfg["bienvenida"], "quick_actions": ["Ver catálogo", "Mi Wallet", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}

    # Saludo
    if re.search(r"\b(hola|buenas|buenos d[ií]as|buenas tardes|buenas noches)\b", t):
        return {"reply": cfg["bienvenida"], "quick_actions": ["Buscar producto", "Mi Wallet", "Horario", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}

    # Horario
    if "horario" in t or "abren" in t or "cierran" in t:
        return {"reply": f"Nuestro horario de atención es: {cfg.get('horario')}. Si necesitas atención personalizada, puedo conectarte por WhatsApp.", "quick_actions": ["Hablar con asesor", "Ver catálogo"], "handoff": False, "handoff_url": None, "productos": []}

    # Wallet / Saturnos
    if any(k in t for k in ["saturno", "wallet", "monedero", "puntos", "recompensa"]):
        if not usuario_id:
            return {"reply": "Para consultar tus Saturnos necesito que inicies sesión en Mi Cuenta. Mientras tanto, puedo explicarte cómo funciona el programa Saturno.", "quick_actions": ["¿Cómo funciona Saturno?", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}
        w = get_wallet(usuario_id)
        reply = f"Tienes {w['saturnos']} Saturnos y tu nivel actual es {w['nivel']}. Recuerda que Anillo da 1x, Tormenta 1.5x y Titán 2x."
        return {"reply": reply, "quick_actions": ["Ver movimientos", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}

    # Anticipa tu compra
    if "anticipa" in t or "abono" in t or "abonos" in t:
        if not usuario_id:
            return {"reply": "Para consultar tus abonos de Anticipa tu compra necesito que autorices tu sesión desde Mi Cuenta.", "quick_actions": ["Iniciar sesión", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}
        a = get_anticipa(usuario_id)
        if not a["abonos"]:
            return {"reply": "No encontré abonos registrados en Anticipa tu compra para tu cuenta.", "quick_actions": ["Hablar con asesor", "Ver catálogo"], "handoff": False, "handoff_url": None, "productos": []}
        lista = "; ".join(f"Folio {x['folio']}: ${x['monto']} ({x['estado']})" for x in a["abonos"][:5])
        return {"reply": f"Tus últimos abonos son: {lista}. Total aplicado: ${a['total_aplicado']:.2f} MXN.", "quick_actions": ["Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}

    # Ubicación / local (antes de buscar productos)
    if any(k in t for k in ["donde estan", "dónde están", "ubicacion", "ubicación", "local", "sucursal", "direccion", "dirección"]):
        return {"reply": "Estamos en Tulancingo, Hidalgo. Puedes contactarnos al +52 775 320 024 o por WhatsApp para atención personalizada.", "quick_actions": ["Hablar con asesor", "Ver catálogo"], "handoff": False, "handoff_url": None, "productos": []}

    # Pregunta "para qué sirve" / información del producto
    if any(k in t for k in ["para que sirve", "para qué sirve", "que es", "qué es", "informacion", "información"]):
        productos = buscar_productos(texto, limit=3)
        if productos:
            p = productos[0]
            nombre = p.get("nombre", "")
            principio = p.get("principio_activo", "")
            sirve = (p.get("para_que_sirve") or "").strip()
            desc = (p.get("descripcion") or "").strip()
            reply = f"{nombre} (principio activo: {principio}).\n"
            if sirve:
                reply += f"Información del catálogo: {sirve}\n"
            elif desc:
                reply += f"Información del catálogo: {desc}\n"
            reply += "Esta información es orientativa del catálogo y no sustituye la indicación de tu médico."
            return {"reply": reply, "quick_actions": ["Ver precio", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": productos}
        return {"reply": "No encontré ese producto en el catálogo real. Puedes decirme el nombre completo o el principio activo.", "quick_actions": ["Buscar producto", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}

    # Pregunta de precio directa
    if any(k in t for k in ["cuanto cuesta", "cuánto cuesta", "precio", "cuanto vale", "cuánto vale"]):
        productos = buscar_productos(texto, limit=3)
        if productos:
            lineas = []
            for p in productos[:3]:
                precio = p.get("precio_venta_mxn") or 0
                lineas.append(f"{p['nombre']} — ${float(precio):,.2f} MXN ({p.get('presentacion') or 's/p'})")
            return {"reply": "Precios reales del catálogo:\n" + "\n".join(lineas), "quick_actions": ["Ver ficha", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": productos}
        return {"reply": "No encontré ese producto en el catálogo real.", "quick_actions": ["Buscar producto", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}

    # Búsqueda de producto
    productos = buscar_productos(texto, limit=6)
    if productos:
        handoff, motivo = detectar_handoff(texto, productos)
        lineas = []
        for p in productos[:3]:
            precio = p.get("precio_venta_mxn") or 0
            lineas.append(f"{p['nombre']} — ${float(precio):,.2f} MXN ({p.get('presentacion') or 's/p'})")
        reply = "Encontré estos productos en el catálogo real:\n" + "\n".join(lineas)
        if handoff:
            reply += "\n\nPor el tipo de producto, te recomiendo atención personalizada para confirmar disponibilidad y cotización."
            return {"reply": reply, "quick_actions": ["Contactar con un asesor", "Ver más productos"], "handoff": True, "handoff_url": handoff_url(motivo), "productos": productos}
        return {"reply": reply, "quick_actions": ["Ver ficha", "Agregar al carrito", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": productos}

    # Consulta clínica / médica
    if any(k in t for k in ["dosis", "tomar", "receta", "contraindicación", "embarazo", "síntoma", "diagnóstico"]):
        return {"reply": "No puedo dar diagnósticos, dosis personalizadas ni recomendaciones clínicas. Para tu seguridad, lo mejor es consultar a un profesional de la salud o a nuestro farmacéutico.", "quick_actions": ["Hablar con un asesor", "Ver productos"], "handoff": True, "handoff_url": handoff_url("Consulta clínica delicada"), "productos": []}

    # Transferencia por palabras clave
    handoff, motivo = detectar_handoff(texto)
    if handoff:
        return {"reply": "¡Claro! Para brindarte una mejor atención, puedo conectarte directamente con uno de nuestros asesores por WhatsApp.", "quick_actions": ["Contactar con un asesor"], "handoff": True, "handoff_url": handoff_url(motivo), "productos": []}

    # Cómo comprar
    if "comprar" in t or "compra" in t or "carrito" in t:
        return {"reply": "Para comprar: 1) busca el medicamento en Catálogo Nacional, 2) toca Agregar, 3) abre el carrito y confirma tu pedido. Si quieres, te ayudo a buscar un producto por nombre o principio activo.", "quick_actions": ["Buscar producto", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}

    # Fallback
    return {"reply": "Puedo ayudarte a buscar productos en nuestro catálogo real, revisar tu Wallet Saturno, consultar abonos de Anticipa tu compra o conectarte con un asesor humano por WhatsApp.", "quick_actions": ["Buscar producto", "Mi Wallet", "Anticipa tu compra", "Hablar con asesor"], "handoff": False, "handoff_url": None, "productos": []}

def _respuesta_ia(texto, usuario_id=None, sesion_id=None):
    # Hook opcional para OpenAI/Gemini; si no hay key, usa reglas
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return None
    try:
        import urllib.request
        # Placeholder seguro: se conecta cuando definas proveedor
        # Por ahora devuelve None para usar reglas reales con catálogo
        return None
    except Exception:
        return None

def chat(texto, usuario_id=None, sesion_id=None):
    cfg = get_config()
    if not int(cfg.get("activo", 1)):
        return {"reply": "ARES está desactivado temporalmente. Puedes contactar a un asesor por WhatsApp.", "quick_actions": ["Hablar con asesor"], "handoff": True, "handoff_url": handoff_url("ARES desactivado"), "productos": []}
    ia = _respuesta_ia(texto, usuario_id, sesion_id)
    if ia:
        return ia
    return _respuesta_reglas(texto, usuario_id, sesion_id)
