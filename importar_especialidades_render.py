import requests, sqlite3, time, re

BASE = "https://farmacias-madrid.onrender.com/api/productos"
DB = "productos.db"

def norm(s):
    return re.sub(r"\s+", " ", str(s or "").strip().lower())

def main():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    # Asegurar columna url_producto si no existe
    cols = [r[1] for r in cur.execute("PRAGMA table_info(productos)").fetchall()]
    if "url_producto" not in cols:
        cur.execute("ALTER TABLE productos ADD COLUMN url_producto TEXT DEFAULT ''")
        print("➕ columna url_producto agregada")

    # Descargar todos los productos de Render
    todos = []
    offset = 0
    limit = 1000
    while True:
        r = requests.get(BASE, params={"limit": limit, "offset": offset}, timeout=30)
        d = r.json()
        prods = d.get("productos", [])
        if not prods:
            break
        todos.extend(prods)
        total = d.get("total", 0)
        print(f"Descargados: {len(todos)} / {total}")
        if len(todos) >= total:
            break
        offset += limit
        time.sleep(0.3)

    print(f"✅ Total descargados de Render: {len(todos)}")

    insertados = 0
    actualizados = 0

    for p in todos:
        pid = p.get("id_producto")
        nombre_completo = str(p.get("nombre") or "").strip()
        if not nombre_completo:
            continue
        # Limpiar el nombre (quitar la repetición pegada del principio/presentación)
        nombre_limpio = nombre_completo.split(" - ")[0].strip()
        nombre_limpio = re.sub(r"\s*\([^)]*\)", "", nombre_limpio).strip() or nombre_limpio

        principio = str(p.get("principio_activo") or "").strip()
        presentacion = str(p.get("presentacion") or "").strip()
        precio = p.get("precio_venta_mxn") or 0
        imagen = str(p.get("imagen_principal") or "").strip()
        disponibilidad = str(p.get("disponibilidad") or "Disponible").strip()
        pais = str(p.get("pais_origen") or "México").strip()
        tiempo = str(p.get("tiempo_entrega") or "1 día").strip()

        # Clasificar como Especialidades (ya que vienen de Santa Rita / oncología / alta especialidad)
        categoria = "Especialidades"

        # Buscar si ya existe por id_producto o por nombre normalizado
        row = None
        if pid:
            row = cur.execute("SELECT id_producto FROM productos WHERE id_producto=?", (pid,)).fetchone()
        if not row:
            row = cur.execute("SELECT id_producto FROM productos WHERE LOWER(nombre)=?", (norm(nombre_limpio),)).fetchone()

        if row:
            cur.execute("""
                UPDATE productos SET
                    precio_venta_mxn=CASE WHEN ?>0 THEN ? ELSE precio_venta_mxn END,
                    imagen_principal=CASE WHEN ?!='' THEN ? ELSE imagen_principal END,
                    principio_activo=CASE WHEN principio_activo IS NULL OR principio_activo='' THEN ? ELSE principio_activo END,
                    presentacion=CASE WHEN presentacion IS NULL OR presentacion='' THEN ? ELSE presentacion END,
                    categoria=?
                WHERE id_producto=?
            """, (
                precio, precio,
                imagen, imagen,
                principio, presentacion,
                categoria, row[0]
            ))
            actualizados += 1
        else:
            cur.execute("""
                INSERT INTO productos (
                    nombre, principio_activo, presentacion, categoria,
                    precio_venta_mxn, imagen_principal, disponibilidad,
                    tiempo_entrega, pais_origen, requiere_receta, codigo_barras
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?)
            """, (
                nombre_limpio, principio, presentacion, categoria,
                precio, imagen, disponibilidad,
                tiempo, pais, 1, ""
            ))
            insertados += 1

    conn.commit()
    conn.close()
    print(f"\n🎯 RESULTADO:")
    print(f"  - Insertados nuevos (Especialidades): {insertados}")
    print(f"  - Actualizados: {actualizados}")

if __name__ == "__main__":
    main()
