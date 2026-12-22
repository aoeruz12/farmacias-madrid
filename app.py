import os
import re
import json
import unicodedata
import sqlite3
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

@app.after_request
def add_no_cache(resp):
    resp.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    resp.headers['Pragma'] = 'no-cache'
    resp.headers['Expires'] = '0'
    return resp

DATABASE = 'productos.db'

def get_db_connection():
    import sqlite3
    conn = sqlite3.connect("productos.db", timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute("PRAGMA journal_mode = WAL;")
    conn.execute("PRAGMA synchronous = NORMAL;")
    conn.execute("PRAGMA busy_timeout = 5000;")
    return conn



def normalizar_texto(s):
    if not s:
        return ''
    s = s.lower()
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode('ascii')
    s = re.sub(r'[^a-z0-9]', '', s)
    return s

# Carpetas donde buscar fotos
CARPETAS_FOTOS = [
    'catalogo',
    'imagenes_medicamentos',
    'MEDICAMENTOS',
    'FOTOS_MEDICAMENTOS_FINAL',
    'MEDICAMENTOS_LIMPIOS',
    'farmacias_madrid_backend-v01/static/importaciones',
    'static/importaciones',
]

def buscar_imagen(nombre_producto, ruta_guardada):
    """
    1. Si ruta_guardada ya es /static/ o URL válida, usarla directamente
    2. Si no, buscar en carpetas locales
    3. Si no, devolver None
    """
    if ruta_guardada:
        if (ruta_guardada.startswith('/static/') or ruta_guardada.startswith('static/')):
            local_path = ruta_guardada.lstrip('/')
            if os.path.exists(local_path):
                return '/' + local_path
        if ruta_guardada.startswith('http') and 'placehold' not in ruta_guardada and 'countryicon' not in ruta_guardada:
            return ruta_guardada

    # ========== CASO 1: BUSCAR EN TODAS LAS CARPETAS (LOCAL) ==========
    palabras = [p.lower() for p in re.findall(r'[A-Za-z0-9.]+', nombre_producto)]
    palabras = [p for p in palabras if len(p) >= 2]
    palabras_norm = [normalizar_texto(p) for p in palabras if normalizar_texto(p)]
    
    # Si no hay palabras clave, usar las primeras 2 palabras
    if not palabras_norm:
        palabras_norm = [normalizar_texto(p) for p in re.findall(r'[A-Za-z0-9]+', nombre_producto)[:2]]
    
    if palabras_norm:
        mejor_match = None
        mejor_score = 0
        mejor_carpeta = None
        
        for carpeta_base in CARPETAS_FOTOS:
            if not os.path.exists(carpeta_base):
                continue
            
            for carpeta in os.listdir(carpeta_base):
                carpeta_path = os.path.join(carpeta_base, carpeta)
                if not os.path.isdir(carpeta_path):
                    continue
                
                carpeta_norm = normalizar_texto(carpeta)
                tiene_archivos = any(f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) for f in os.listdir(carpeta_path))
                if not tiene_archivos:
                    continue
                score = sum(1 for p in palabras_norm if p in carpeta_norm)
                
                if score > mejor_score:
                    mejor_score = score
                    mejor_match = carpeta
                    mejor_carpeta = carpeta_base
        
        # Match con al menos 2 palabras clave (o 1 si el nombre es corto)
        umbral = 2 if len(palabras_norm) >= 3 else 1
        
        if mejor_match and mejor_score >= umbral:
            carpeta_path = os.path.join(mejor_carpeta, mejor_match)
            archivos = sorted([f for f in os.listdir(carpeta_path)
                              if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))])
            if archivos:
                return f'/{mejor_carpeta}/{mejor_match}/{archivos[0]}'
    
    # ========== CASO 2: URL EXTERNA ==========
    if ruta_guardada and ruta_guardada.startswith('http'):
        return ruta_guardada
    
    # ========== CASO 3: ruta local explícita ==========
    if ruta_guardada and not ruta_guardada.startswith('http'):
        if os.path.exists(ruta_guardada):
            return '/' + ruta_guardada
        for carpeta_base in CARPETAS_FOTOS:
            ruta_alt = os.path.join(carpeta_base, ruta_guardada)
            if os.path.exists(ruta_alt):
                return '/' + ruta_alt
    
    return None



@app.route('/<path:filename>')
def static_files(filename):
    # Buscar en todas las carpetas de fotos primero
    for carpeta_base in CARPETAS_FOTOS:
        ruta = os.path.join(carpeta_base, filename)
        if os.path.exists(ruta):
            return send_from_directory(carpeta_base, filename)
    return send_from_directory('.', filename)

@app.route('/imagenes_medicamentos/<path:filename>')
def imagenes_medicamentos(filename):
    return send_from_directory('imagenes_medicamentos', filename)

@app.route('/MEDICAMENTOS/<path:filename>')
def medicamentos(filename):
    return send_from_directory('MEDICAMENTOS', filename)

@app.route('/FOTOS_MEDICAMENTOS_FINAL/<path:filename>')
def fotos_medicamentos(filename):
    return send_from_directory('FOTOS_MEDICAMENTOS_FINAL', filename)



def productos_buscar_codigo():
    codigo = (request.args.get('codigo') or '').strip()
    if not codigo:
        return jsonify({"ok": False, "error": "Código vacío"}), 400
    import sqlite3
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    row = cur.execute("SELECT * FROM productos WHERE codigo_barras=? LIMIT 1", (codigo,)).fetchone()
    conn.close()
    if not row:
        return jsonify({"ok": False, "error": "Producto no encontrado"}), 404
    p = dict(row)
    return jsonify({"ok": True, "producto": {
        "id_producto": p.get("id_producto"),
        "nombre": p.get("nombre"),
        "principio_activo": p.get("principio_activo") or "",
        "precio_unitario": p.get("precio_venta_mxn") or 0,
        "imagen": p.get("imagen_principal") or "",
        "codigo_barras": p.get("codigo_barras")
    }})


# ============ SCANNER: búsqueda y administración de códigos ============
def _normalizar_codigo(codigo):
    return (codigo or '').strip().replace(' ', '').replace('-', '')

@app.route('/api/productos/buscar-codigo', methods=['GET'])
def productos_buscar_codigo():
    codigo = _normalizar_codigo(request.args.get('codigo'))
    if not codigo:
        return jsonify({"ok": False, "error": "Código vacío"}), 400
    import sqlite3
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    row = cur.execute("SELECT * FROM productos WHERE codigo_barras=? LIMIT 1", (codigo,)).fetchone()
    if not row and len(codigo) == 12:
        row = cur.execute("SELECT * FROM productos WHERE codigo_barras=? LIMIT 1", ('0' + codigo,)).fetchone()
    if not row and len(codigo) == 13 and codigo.startswith('0'):
        row = cur.execute("SELECT * FROM productos WHERE codigo_barras=? LIMIT 1", (codigo[1:],)).fetchone()
    if not row and len(codigo) >= 6:
        row = cur.execute("SELECT * FROM productos WHERE codigo_barras LIKE ? LIMIT 1", ('%' + codigo + '%',)).fetchone()

    conn.close()
    if not row:
        return jsonify({"ok": False, "error": "Producto no encontrado", "codigo": codigo}), 404
    p = dict(row)
    return jsonify({"ok": True, "producto": {
        "id_producto": p.get("id_producto"),
        "nombre": p.get("nombre"),
        "principio_activo": p.get("principio_activo") or "",
        "categoria": p.get("categoria") or "",
        "presentacion": p.get("presentacion") or "",
        "precio_unitario": p.get("precio_venta_mxn") or 0,
        "imagen": p.get("imagen_principal") or "",
        "codigo_barras": p.get("codigo_barras"),
        "disponibilidad": p.get("disponibilidad") or "",
    }})

@app.route('/api/productos/asignar-codigo', methods=['POST'])
def productos_asignar_codigo():
    data = request.get_json(force=True, silent=True) or {}
    pid = data.get('id_producto')
    codigo = _normalizar_codigo(data.get('codigo_barras'))
    if not pid or not codigo:
        return jsonify({"ok": False, "error": "Faltan id_producto o codigo_barras"}), 400
    import sqlite3
    conn = sqlite3.connect("productos.db")
    cur = conn.cursor()
    cur.execute("UPDATE productos SET codigo_barras=? WHERE id_producto=?", (codigo, pid))
    if cur.rowcount == 0:
        conn.close()
        return jsonify({"ok": False, "error": "Producto no existe"}), 404
    conn.commit(); conn.close()
    return jsonify({"ok": True, "id_producto": pid, "codigo_barras": codigo})

@app.route('/api/productos/sin-codigo', methods=['GET'])
def productos_sin_codigo():
    import sqlite3
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT id_producto, nombre, principio_activo FROM productos WHERE codigo_barras IS NULL OR codigo_barras='' ORDER BY nombre LIMIT 500").fetchall()
    conn.close()
    return jsonify({"ok": True, "total": len(rows), "productos": [dict(r) for r in rows]})
# ============ FIN SCANNER ============


# ============ PRECIOS MANUALES Y OFERTAS POR CÓDIGO ============
@app.route('/api/precios/codigo/<codigo>', methods=['GET'])
def precios_por_codigo_get(codigo):
    import sqlite3
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    row = cur.execute("SELECT * FROM precios_por_codigo WHERE codigo_barras=?", (codigo,)).fetchone()
    prod = cur.execute("SELECT id_producto, nombre, precio_venta_mxn, imagen_principal FROM productos WHERE codigo_barras=? LIMIT 1", (codigo,)).fetchone()
    conn.close()
    return jsonify({"ok": True, "precios": dict(row) if row else None, "producto": dict(prod) if prod else None})

@app.route('/api/precios/codigo', methods=['POST'])
def precios_por_codigo_set():
    data = request.get_json(force=True, silent=True) or {}
    codigo = (data.get("codigo_barras") or "").strip()
    if not codigo:
        return jsonify({"ok": False, "error": "Falta codigo_barras"}), 400
    import sqlite3, datetime
    conn = sqlite3.connect("productos.db")
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO precios_por_codigo (codigo_barras, precio_guadalajara, precio_ahorro, precio_madrid, precio_oferta, oferta_inicio, oferta_fin, updated_at)
        VALUES (?,?,?,?,?,?,?,?)
        ON CONFLICT(codigo_barras) DO UPDATE SET
            precio_guadalajara=excluded.precio_guadalajara,
            precio_ahorro=excluded.precio_ahorro,
            precio_madrid=excluded.precio_madrid,
            precio_oferta=excluded.precio_oferta,
            oferta_inicio=excluded.oferta_inicio,
            oferta_fin=excluded.oferta_fin,
            updated_at=excluded.updated_at
    """, (
        codigo,
        float(data.get("precio_guadalajara") or 0),
        float(data.get("precio_ahorro") or 0),
        float(data.get("precio_madrid") or 0),
        float(data.get("precio_oferta") or 0),
        data.get("oferta_inicio") or "",
        data.get("oferta_fin") or "",
        datetime.datetime.now().isoformat()
    ))
    conn.commit(); conn.close()
    return jsonify({"ok": True, "codigo_barras": codigo})
# ============ FIN PRECIOS ============


# ============ OFERTAS Y SATURNOS ============
def _ensure_promociones_table():
    import sqlite3
    conn = sqlite3.connect("productos.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS promociones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            tipo TEXT,
            aplica_a TEXT,
            activa INTEGER DEFAULT 1,
            inicio TEXT,
            fin TEXT,
            regla_json TEXT
        )
    """)
    conn.commit(); conn.close()

def _saturnos_por_precio(total, multiplicador=1.0):
    return int(round((float(total or 0) // 100) * float(multiplicador or 1)))

@app.route('/api/ofertas', methods=['GET'])
def api_ofertas():
    _ensure_promociones_table()
    import sqlite3
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    rows = cur.execute("""
        SELECT * FROM productos
        WHERE (precio_oferta IS NOT NULL AND precio_oferta > 0)
           OR (promo_3x2 IS NOT NULL AND promo_3x2 = 1)
           OR (precio_lista IS NOT NULL AND precio_lista > precio_venta_mxn)
        ORDER BY prioridad DESC, precio_venta_mxn DESC
        LIMIT 200
    """).fetchall()
    promos = cur.execute("SELECT * FROM promociones WHERE activa=1").fetchall()
    conn.close()
    ofertas = []
    for r in rows:
        d = dict(r)
        precio = float(d.get("precio_oferta") or d.get("precio_venta_mxn") or 0)
        lista = float(d.get("precio_lista") or 0)
        d["precio_mostrar"] = precio
        d["precio_tachado"] = lista if lista > precio else 0
        d["saturnos_genera"] = _saturnos_por_precio(precio, 1.0)
        ofertas.append(d)
    return jsonify({"ok": True, "ofertas": ofertas, "promociones": [dict(x) for x in promos]})

@app.route('/api/productos/<int:pid>/saturnos', methods=['GET'])
def api_producto_saturnos(pid):
    import sqlite3
    uid = request.args.get('usuario_id') or 'demo'
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    row = cur.execute("SELECT precio_venta_mxn, precio_oferta FROM productos WHERE id_producto=?", (pid,)).fetchone()
    mult = 1.0
    try:
        w = cur.execute("SELECT nivel FROM wallet_saturnos WHERE usuario_id=?", (uid,)).fetchone()
        if w:
            niv = (w[0] or 'Anillo').lower()
            mult = 2.0 if ('titan' in niv or 'titán' in niv) else (1.5 if 'tormenta' in niv else 1.0)
    except Exception:
        pass
    conn.close()
    if not row:
        return jsonify({"ok": False, "error": "Producto no encontrado"}), 404
    precio = float(row["precio_oferta"] or row["precio_venta_mxn"] or 0)
    return jsonify({"ok": True, "precio": precio, "multiplicador": mult, "saturnos_genera": _saturnos_por_precio(precio, mult)})

# Asegurar tabla al importar la app
try:
    _ensure_promociones_table()
except Exception:
    pass
# ============ FIN OFERTAS ============

@app.route('/api/productos', methods=['GET'])
def get_productos():
    categoria = request.args.get('categoria', '')
    search = request.args.get('search', '') or request.args.get('q', '')
    pais = request.args.get('pais', '')
    destacados = request.args.get('destacados', '')
    limit = int(request.args.get('limit', 12))
    offset = int(request.args.get('offset', 0))

    conn = get_db_connection()
    cursor = conn.cursor()

    # Excluir duplicados de Mounjaro de forma rápida
    cursor.execute("""
        SELECT id_producto FROM productos
        WHERE categoria = 'Importación' AND nombre LIKE '%Mounjaro%'
        GROUP BY nombre
    """)
    mounjaro_validos = {row[0] for row in cursor.fetchall()}

    query = "SELECT * FROM productos WHERE 1=1"
    params = []

    if categoria and categoria.lower() != 'todas':
        query += " AND categoria LIKE ?"
        params.append(f"%{categoria}%")

    if search:
        query += " AND (LOWER(nombre) LIKE LOWER(?) OR LOWER(principio_activo) LIKE LOWER(?) OR CAST(id_producto AS TEXT) LIKE ?)"
        like = f"%{search}%"
        params.extend([like, like, like])

    order_by = " ORDER BY id_producto ASC"
    if pais:
        if pais.lower() in ('méxico', 'mexico'):
            query += " AND categoria = ?"
            params.append('Nacional')
            order_by = " ORDER BY prioridad DESC, id_producto ASC"
        else:
            query += " AND categoria = ?"
            params.append('Importación')
            order_by = " ORDER BY CASE WHEN destacado = '1' THEN 0 ELSE 1 END, prioridad DESC, id_producto DESC"

    if destacados and destacados.lower() in ('1', 'true', 'si'):
        query += " AND destacado = '1'"

    query += order_by + " LIMIT ? OFFSET ?"
    params.extend([limit, offset])

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()

    productos = []
    for row in rows:
        p = dict(row)
        # Filtrar Mounjaro duplicado en memoria (rápido)
        if (p.get('categoria') == 'Importación'
                and 'Mounjaro' in (p.get('nombre') or '')
                and p.get('id_producto') not in mounjaro_validos):
            continue
        productos.append(p)

    return jsonify({
        "limit": limit,
        "offset": offset,
        "productos": productos
    })

@app.route('/')
def home_root():
    resp = send_from_directory('.', 'index_v2.html')
    resp.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    return resp

@app.route('/index_v2.html')
def home_v2():
    resp = send_from_directory('.', 'index_v2.html')
    resp.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    return resp


# ================= ARES AI =================
try:
    import ares_ai
except Exception:
    ares_ai = None

@app.route('/api/ares/config', methods=['GET', 'POST'])
def ares_config():
    import sqlite3, json, datetime
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    if request.method == 'POST':
        data = request.get_json(force=True, silent=True) or {}
        campos = ['activo','whatsapp','umbral_caro','bienvenida','horario','respuestas_frecuentes']
        sets, vals = [], []
        for c in campos:
            if c in data:
                v = data[c]
                if c == 'respuestas_frecuentes' and not isinstance(v, str):
                    v = json.dumps(v, ensure_ascii=False)
                sets.append(f"{c}=?")
                vals.append(v)
        if sets:
            sets.append("updated_at=?")
            vals.append(datetime.datetime.now().isoformat())
            cur.execute(f"UPDATE ares_config SET {', '.join(sets)} WHERE id=1", vals)
            conn.commit()
        conn.close()
        return jsonify({"ok": True, "config": ares_ai.get_config() if ares_ai else {}})
    cur.execute("SELECT * FROM ares_config WHERE id=1")
    row = cur.fetchone()
    conn.close()
    return jsonify(dict(row) if row else {})

@app.route('/api/ares/chat', methods=['POST'])
def ares_chat():
    if not ares_ai:
        return jsonify({"reply": "ARES no está disponible.", "handoff": False}), 503
    data = request.get_json(force=True, silent=True) or {}
    texto = data.get('mensaje') or data.get('texto') or ''
    usuario_id = data.get('usuario_id') or request.args.get('usuario_id')
    sesion_id = data.get('sesion_id') or request.args.get('sesion_id') or 'anon'
    resp = ares_ai.chat(texto, usuario_id=usuario_id, sesion_id=sesion_id)
    # Guardar conversación/mensajes (opcional, ligero)
    try:
        import sqlite3
        conn = sqlite3.connect("productos.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO ares_conversaciones (sesion_id) VALUES (?)", (sesion_id,))
        cid = cur.lastrowid
        cur.execute("INSERT INTO ares_mensajes (conversacion_id, rol, contenido) VALUES (?,?,?)", (cid, 'user', texto))
        cur.execute("INSERT INTO ares_mensajes (conversacion_id, rol, contenido) VALUES (?,?,?)", (cid, 'ares', resp.get('reply','')))
        conn.commit()
        conn.close()
    except Exception:
        pass
    return jsonify(resp)

@app.route('/api/ares/productos')
def ares_productos():
    q = request.args.get('q', '')
    if not q:
        return jsonify({"productos": []})
    if ares_ai:
        return jsonify({"productos": ares_ai.buscar_productos(q, limit=int(request.args.get('limit', 6)))})
    return jsonify({"productos": []})

@app.route('/api/ares/wallet')
def ares_wallet():
    usuario_id = request.args.get('usuario_id')
    if not usuario_id or not ares_ai:
        return jsonify({"error": "usuario_id requerido"}), 400
    return jsonify(ares_ai.get_wallet(usuario_id))

@app.route('/api/ares/anticipa')
def ares_anticipa():
    usuario_id = request.args.get('usuario_id')
    if not usuario_id or not ares_ai:
        return jsonify({"error": "usuario_id requerido"}), 400
    return jsonify(ares_ai.get_anticipa(usuario_id))

@app.route('/api/ares/handoff', methods=['POST'])
def ares_handoff():
    data = request.get_json(force=True, silent=True) or {}
    motivo = data.get('motivo', '')
    if ares_ai:
        return jsonify({"url": ares_ai.handoff_url(motivo)})
    return jsonify({"url": "https://wa.me/527751450221"})
# ================= FIN ARES =================


@app.route('/api/ares/tarjeta/<tipo>')
def ares_tarjeta(tipo):
    import sqlite3
    usuario_id = request.args.get('usuario_id', 'demo')
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("""
        SELECT * FROM tarjetas_socio
        WHERE usuario_id=? AND tipo=? AND activa=1
        ORDER BY id DESC LIMIT 1
    """, (usuario_id, tipo.lower()))
    row = cur.fetchone()
    conn.close()
    if not row:
        return jsonify({"error": "tarjeta no encontrada"}), 404
    return jsonify(dict(row))


@app.route('/login')
def login_page():
    return send_from_directory('.', 'login.html')

@app.route('/login-particular')
def login_particular_page():
    return send_from_directory('.', 'login_particular.html')


@app.route('/api/auth/enviar-codigo', methods=['POST'])
def auth_enviar_codigo():
    import sqlite3, random, datetime
    data = request.get_json(force=True, silent=True) or {}
    telefono = (data.get('telefono') or '').strip()
    if len(telefono) < 10:
        return jsonify({"ok": False, "error": "Teléfono inválido"}), 400
    codigo = f"{random.randint(0, 9999):04d}"
    expira = (datetime.datetime.now() + datetime.timedelta(minutes=10)).isoformat()
    conn = sqlite3.connect("productos.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO codigos_verificacion (telefono, codigo, expira) VALUES (?,?,?)",
                (telefono, codigo, expira))
    conn.commit()
    conn.close()
    print(f"[OTP] {telefono} -> {codigo}")
    # En modo demo/local devolvemos el código para mostrarlo en pantalla
    return jsonify({"ok": True, "modo": "demo", "codigo": codigo})

@app.route('/api/auth/verificar-codigo', methods=['POST'])
def auth_verificar_codigo():
    import sqlite3, datetime
    data = request.get_json(force=True, silent=True) or {}
    telefono = (data.get('telefono') or '').strip()
    codigo = (data.get('codigo') or '').strip()
    conn = sqlite3.connect("productos.db")
    cur = conn.cursor()
    cur.execute("""
        SELECT id, codigo, expira FROM codigos_verificacion
        WHERE telefono=? AND usado=0
        ORDER BY id DESC LIMIT 1
    """, (telefono,))
    row = cur.fetchone()
    if not row:
        conn.close()
        return jsonify({"ok": False, "error": "Sin código pendiente"}), 400
    _, codigo_guardado, expira = row
    if codigo != codigo_guardado:
        conn.close()
        return jsonify({"ok": False, "error": "Código incorrecto"}), 400
    if expira < datetime.datetime.now().isoformat():
        conn.close()
        return jsonify({"ok": False, "error": "Código expirado"}), 400
    cur.execute("UPDATE codigos_verificacion SET usado=1 WHERE id=?", (row[0],))
    conn.commit()
    conn.close()
    usuario_id = "u_" + telefono[-4:]
    return jsonify({"ok": True, "usuario_id": usuario_id})


@app.route('/api/auth/asegurar-usuario', methods=['POST'])
def asegurar_usuario():
    import sqlite3, datetime
    data = request.get_json(force=True, silent=True) or {}
    uid = (data.get('usuario_id') or '').strip() or 'demo'
    nombre = (data.get('nombre') or 'Socio Farmacias Madrid').strip()
    now = datetime.datetime.now().isoformat()

    conn = sqlite3.connect("productos.db")
    cur = conn.cursor()

    cur.execute("SELECT usuario_id FROM wallet_saturnos WHERE usuario_id=?", (uid,))
    if not cur.fetchone():
        cur.execute("INSERT INTO wallet_saturnos (usuario_id, saturnos, nivel, updated_at) VALUES (?,?,?,?)",
                    (uid, 0, 'Anillo', now))

    cur.execute("SELECT COUNT(*) FROM tarjetas_socio WHERE usuario_id=?", (uid,))
    if cur.fetchone()[0] == 0:
        base = [
            (uid, "anillo", f"FM-{uid[-5:]:>05}", nombre, "Saturno Anillo", "1x", 0, 8, "12/2026", f"{uid}|ANILLO|1x", now),
            (uid, "tormenta", f"FM-{uid[-5:]:>05}", nombre, "Saturno Tormenta", "1.5x", 0, 8, "12/2026", f"{uid}|TORMENTA|1.5x", now),
            (uid, "titan", f"FM-{uid[-5:]:>05}", nombre, "Saturno Titán", "2x", 0, 8, "12/2026", f"{uid}|TITAN|2x", now),
        ]
        cur.executemany("""
            INSERT INTO tarjetas_socio
            (usuario_id, tipo, no_socio, nombre_titular, nivel, multiplicador, saturnos, recompensa_pct, vigencia, qr_payload, updated_at)
            VALUES (?,?,?,?,?,?,?,?,?,?,?)
        """, base)

    conn.commit()
    conn.close()
    return jsonify({"ok": True, "usuario_id": uid})


@app.route('/api/carrito/confirmar', methods=['POST'])
def carrito_confirmar():
    import sqlite3, datetime
    data = request.get_json(force=True, silent=True) or {}
    uid = (data.get('usuario_id') or 'demo').strip()
    items = data.get('items') or []
    if not items:
        return jsonify({"ok": False, "error": "Carrito vacío"}), 400

    
    total = 0.0
    for i in items:
        cant = int(i.get('cantidad') or 1)
        pu = float(i.get('precio_unitario') or i.get('precio') or 0)
        promo = int(i.get('promo_3x2') or 0)
        if promo:
            pagas = (cant // 3) * 2 + (cant % 3)
            total += pu * pagas
        else:
            total += pu * cant

    if total <= 0:
        return jsonify({"ok": False, "error": "Total inválido"}), 400

    conn = sqlite3.connect("productos.db")
    conn.execute("PRAGMA foreign_keys = ON;")
    cur = conn.cursor()

    # Asegurar usuario en wallet_saturnos
    cur.execute("SELECT nivel FROM wallet_saturnos WHERE usuario_id=?", (uid,))
    row = cur.fetchone()
    if not row:
        cur.execute("INSERT INTO wallet_saturnos (usuario_id, saturnos, nivel, updated_at) VALUES (?,?,?,?)",
                    (uid, 0, 'Anillo', datetime.datetime.now().isoformat()))
        nivel = 'anillo'
    else:
        nivel = (row[0] or 'Anillo').lower()

    mult = 2.0 if 'titan' in nivel or 'titán' in nivel else (1.5 if 'tormenta' in nivel else 1.0)
    saturnos_base = int(total // 100)
    saturnos_ganados = int(round(saturnos_base * mult))

    cur.execute("INSERT INTO pedidos (usuario_id, total, saturnos_ganados) VALUES (?,?,?)", (uid, total, saturnos_ganados))
    pid = cur.lastrowid

    for i in items:
        cur.execute("""
            INSERT INTO pedido_items (pedido_id, id_producto, nombre, cantidad, precio_unitario, subtotal)
            VALUES (?,?,?,?,?,?)
        """, (pid, i.get('id_producto'), i.get('nombre'), int(i.get('cantidad') or 1),
              float(i.get('precio_unitario') or i.get('precio') or 0),
              float(i.get('precio_unitario') or i.get('precio') or 0) * int(i.get('cantidad') or 1)))

    cur.execute("UPDATE wallet_saturnos SET saturnos = saturnos + ?, updated_at=? WHERE usuario_id=?",
                (saturnos_ganados, datetime.datetime.now().isoformat(), uid))
    cur.execute("INSERT INTO wallet_movimientos (usuario_id, tipo, monto, descripcion) VALUES (?,?,?,?)",
                (uid, 'compra', saturnos_ganados, f'Pedido #{pid} por ${total:.2f} MXN'))

    conn.commit()
    conn.close()
    return jsonify({"ok": True, "pedido_id": pid, "total": total, "saturnos_ganados": saturnos_ganados, "multiplicador": mult})

def carrito_confirmar():
    import sqlite3, datetime
    data = request.get_json(force=True, silent=True) or {}
    uid = (data.get('usuario_id') or '').strip() or 'demo'
    items = data.get('items') or []
    if not items:
        return jsonify({"ok": False, "error": "Carrito vacío"}), 400

    total = sum(float(i.get('precio_unitario') or i.get('precio') or 0) * int(i.get('cantidad') or 1) for i in items)
    if total <= 0:
        return jsonify({"ok": False, "error": "Total inválido"}), 400

    conn = sqlite3.connect("productos.db")
    cur = conn.cursor()

    # Nivel actual del usuario
    cur.execute("SELECT nivel FROM wallet_saturnos WHERE usuario_id=?", (uid,))
    row = cur.fetchone()
    nivel = (row[0] if row else 'Anillo').lower()
    mult = 2.0 if 'titan' in nivel or 'titán' in nivel else (1.5 if 'tormenta' in nivel else 1.0)

    # Saturnos ganados: 1 por cada $100 MXN * multiplicador (ajustable)
    saturnos_base = int(total // 100)
    saturnos_ganados = int(round(saturnos_base * mult))

    cur.execute("INSERT INTO pedidos (usuario_id, total, saturnos_ganados) VALUES (?,?,?)", (uid, total, saturnos_ganados))
    pid = cur.lastrowid

    for i in items:
        cur.execute("""
            INSERT INTO pedido_items (pedido_id, id_producto, nombre, cantidad, precio_unitario, subtotal)
            VALUES (?,?,?,?,?,?)
        """, (pid, i.get('id_producto'), i.get('nombre'), int(i.get('cantidad') or 1),
              float(i.get('precio_unitario') or i.get('precio') or 0),
              float(i.get('precio_unitario') or i.get('precio') or 0) * int(i.get('cantidad') or 1)))

    # Actualizar wallet
    now = datetime.datetime.now().isoformat()
    cur.execute("SELECT saturnos FROM wallet_saturnos WHERE usuario_id=?", (uid,))
    wrow = cur.fetchone()
    if wrow:
        cur.execute("UPDATE wallet_saturnos SET saturnos = saturnos + ?, updated_at=? WHERE usuario_id=?",
                    (saturnos_ganados, now, uid))
    else:
        cur.execute("INSERT INTO wallet_saturnos (usuario_id, saturnos, nivel, updated_at) VALUES (?,?,?,?)",
                    (uid, saturnos_ganados, 'Anillo', now))

    cur.execute("INSERT INTO wallet_movimientos (usuario_id, tipo, monto, descripcion) VALUES (?,?,?,?)",
                (uid, 'compra', saturnos_ganados, f'Pedido #{pid} por ${total:.2f} MXN'))

    conn.commit()
    conn.close()
    return jsonify({"ok": True, "pedido_id": pid, "total": total, "saturnos_ganados": saturnos_ganados, "multiplicador": mult})

@app.route('/api/carrito/historial')
def carrito_historial():
    import sqlite3
    uid = request.args.get('usuario_id', 'demo')
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT id, total, saturnos_ganados, estado, created_at FROM pedidos WHERE usuario_id=? ORDER BY id DESC LIMIT 20", (uid,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return jsonify({"pedidos": rows})


# ============ PROMOS 3x2 (agregado) ============
def _ensure_promociones_table():
    import sqlite3
    conn = sqlite3.connect("productos.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS promociones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            tipo TEXT,
            aplica_a TEXT,
            activa INTEGER DEFAULT 1,
            inicio TEXT,
            fin TEXT,
            regla_json TEXT
        )
    """)
    conn.commit(); conn.close()

@app.route('/api/promos', methods=['GET'])
def promos_list():
    _ensure_promociones_table()
    import sqlite3
    conn = sqlite3.connect("productos.db")
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM promociones WHERE activa=1").fetchall()
    conn.close()
    return jsonify({"ok": True, "promos": [dict(r) for r in rows]})

@app.route('/api/promos/3x2', methods=['POST'])
def promo_3x2_set():
    data = request.get_json(force=True, silent=True) or {}
    categoria = data.get("categoria") or "TODAS"
    activa = int(data.get("activa", 1))
    fin = data.get("fin") or ""
    import sqlite3, datetime
    _ensure_promociones_table()
    conn = sqlite3.connect("productos.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM promociones WHERE tipo='3x2' AND aplica_a=?", (categoria,))
    cur.execute("INSERT INTO promociones (nombre, tipo, aplica_a, activa, inicio, fin, regla_json) VALUES (?,?,?,?,?,?,?)",
                (f"3x2 en {categoria}", "3x2", categoria, activa, datetime.datetime.now().isoformat(), fin, '{"paga":2,"lleva":3}'))
    conn.commit(); conn.close()
    return jsonify({"ok": True, "categoria": categoria, "activa": activa})
# ============ FIN PROMOS ============

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
