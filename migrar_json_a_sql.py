import sqlite3, json, os, re

DB = "productos.db"
JSON_IN = os.path.expanduser("~/catalogo_app.json")

if not os.path.exists(JSON_IN):
    print("ERROR: no existe", JSON_IN)
    raise SystemExit(1)

conn = sqlite3.connect(DB)
cur = conn.cursor()

# 1. Agregar columnas nuevas si no existen
cols = [r[1] for r in cur.execute("PRAGMA table_info(productos)").fetchall()]
nuevas = [
    ("precio_lista", "REAL DEFAULT 0"),
    ("precio_particular", "REAL DEFAULT 0"),
    ("precio_mayoreo", "REAL DEFAULT 0"),
    ("descuento_inauguracion", "TEXT DEFAULT ''"),
    ("imagen_catalogo", "TEXT DEFAULT ''"),
]
for nombre, tipo in nuevas:
    if nombre not in cols:
        cur.execute(f"ALTER TABLE productos ADD COLUMN {nombre} {tipo}")
        print("Columna agregada:", nombre)
conn.commit()

# 2. Leer JSON
with open(JSON_IN, encoding="utf-8") as f:
    productos = json.load(f)
print("Productos en JSON:", len(productos))

# 3. Clave para emparejar (nombre normalizado)
def clave(nombre, principio=""):
    s = (str(nombre) + " " + str(principio)).upper()
    return re.sub(r"[^A-Z0-9]+", "", s)

existentes = {}
for row in cur.execute("SELECT id_producto, nombre, principio_activo FROM productos").fetchall():
    existentes[clave(row[1], row[2])] = row[0]
    existentes[clave(row[1])] = row[0]

insertados = 0
actualizados = 0
max_id = cur.execute("SELECT COALESCE(MAX(id_producto), 15690) FROM productos").fetchone()[0]

for p in productos:
    nombre = p.get("nombre", "")
    principio = p.get("principio_activo", "")
    k1 = clave(nombre, principio)
    k2 = clave(nombre)
    id_existente = existentes.get(k1) or existentes.get(k2)

    vals = (
        float(p.get("precio_lista") or 0),
        float(p.get("precio_particular") or 0),
        float(p.get("precio_mayoreo") or 0),
        p.get("descuento_inauguracion") or "Particular +55% / Mayoreo +40%",
        p.get("imagen_catalogo") or "",
        p.get("imagen_principal") or "",
        p.get("imagen_2") or "",
        p.get("imagen_3") or "",
        p.get("presentacion") or "",
        p.get("categoria") or "Nacional",
        p.get("descripcion") or "",
        p.get("para_que_sirve") or "",
        p.get("disponibilidad") or "Disponible",
    )

    if id_existente:
        cur.execute("""
            UPDATE productos SET
                precio_venta_mxn = ?,
                precio_lista = ?, precio_particular = ?, precio_mayoreo = ?,
                descuento_inauguracion = ?,
                imagen_catalogo = ?, imagen_principal = ?, imagen_2 = ?, imagen_3 = ?,
                presentacion = ?, categoria = ?, descripcion = ?, para_que_sirve = ?, disponibilidad = ?
            WHERE id_producto = ?
        """, (
            float(p.get("precio_particular") or p.get("precio_venta_mxn") or 0),
            vals[0], vals[1], vals[2], vals[3], vals[4], vals[5], vals[6], vals[7],
            vals[8], vals[9], vals[10], vals[11], vals[12], id_existente
        ))
        actualizados += 1
    else:
        max_id += 1
        cur.execute("""
            INSERT INTO productos (
                id_producto, nombre, principio_activo, categoria, presentacion,
                precio_venta_mxn, requiere_receta, imagen_principal, disponibilidad, tiempo_entrega,
                pais_origen, prioridad, grupo_base, variantes, destacado,
                descripcion, para_que_sirve, imagen_2, imagen_3,
                precio_lista, precio_particular, precio_mayoreo, descuento_inauguracion, imagen_catalogo
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            max_id, nombre, principio, vals[9], vals[8],
            float(p.get("precio_particular") or 0), 1, vals[5], vals[12], p.get("tiempo_entrega") or "1 día",
            p.get("pais_origen") or "México", p.get("prioridad") or 0, p.get("grupo_base") or "", p.get("variantes") or "[]",
            str(p.get("destacado") or 0), vals[10], vals[11], vals[6], vals[7],
            vals[0], vals[1], vals[2], vals[3], vals[4]
        ))
        existentes[k1] = max_id
        existentes[k2] = max_id
        insertados += 1

conn.commit()
total = cur.execute("SELECT COUNT(*) FROM productos").fetchone()[0]
conn.close()

print(f"Actualizados: {actualizados}")
print(f"Insertados: {insertados}")
print(f"Total en productos.db: {total}")
