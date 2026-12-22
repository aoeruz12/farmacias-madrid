import sqlite3, openpyxl, re, pyxlsb, time
from itertools import islice
from pathlib import Path

DB = "productos.db"
XLSX_3FOTOS = "catalogo_3fotos.xlsx"
XLSB_CONTIGO = "acta_zip/contigo.xlsx"
IMG_LOCAL_DIR = Path("imagenes_medicamentos")

def norm(s):
    return re.sub(r"\s+", " ", str(s or "").strip().lower())

def buscar_img_local(nombre):
    if not IMG_LOCAL_DIR.exists():
        return ""
    base = re.sub(r"[^a-zA-Z0-9]+", "_", norm(nombre))[:40]
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        for p in IMG_LOCAL_DIR.rglob(f"*{base[:15]}*{ext}"):
            return str(p)
    return ""

def main():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    # Asegurar columnas extra si faltan
    cols = [r[1] for r in cur.execute("PRAGMA table_info(productos)").fetchall()]
    extras = [
        ("stock", "INTEGER DEFAULT 0"),
        ("precio_costo", "REAL DEFAULT 0"),
        ("precio_oferta", "REAL DEFAULT 0"),
        ("laboratorio", "TEXT DEFAULT ''"),
        ("imagen_2", "TEXT DEFAULT ''"),
        ("imagen_3", "TEXT DEFAULT ''"),
        ("url_producto", "TEXT DEFAULT ''"),
    ]
    for col, tipo in extras:
        if col not in cols:
            cur.execute(f"ALTER TABLE productos ADD COLUMN {col} {tipo}")
            print(f"➕ {col} agregada")

    # 1) Cargar catalogo_3fotos.xlsx
    print("\n📥 Cargando catálogo 3 fotos...")
    wb = openpyxl.load_workbook(XLSX_3FOTOS, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    rows = list(ws.iter_rows(values_only=True))
    header = [str(h or "").strip() for h in rows[0]]
    idx = {h: i for i, h in enumerate(header)}
    print(f"  Filas: {len(rows)-1}, Columnas: {header}")

    act_fotos = 0
    ins_fotos = 0
    for r in rows[1:]:
        if not any(r):
            continue
        nombre = str(r[idx.get("nombre", 1)] or "").strip()
        if not nombre:
            continue
        pid = r[idx.get("id_producto", 0)]
        img1 = str(r[idx.get("imagen_principal", 7)] or "").strip()
        img2 = str(r[idx.get("imagen_2", 17)] or "").strip() if "imagen_2" in idx else ""
        img3 = str(r[idx.get("imagen_3", 18)] or "").strip() if "imagen_3" in idx else ""
        precio = r[idx.get("precio_venta_mxn", 5)] or 0
        principio = str(r[idx.get("principio_activo", 2)] or "").strip()
        presentacion = str(r[idx.get("presentacion", 4)] or "").strip()
        categoria = str(r[idx.get("categoria", 3)] or "Especialidades").strip()

        row_db = None
        if pid:
            row_db = cur.execute("SELECT id_producto FROM productos WHERE id_producto=?", (pid,)).fetchone()
        if not row_db:
            row_db = cur.execute("SELECT id_producto FROM productos WHERE LOWER(nombre)=?", (norm(nombre),)).fetchone()

        if row_db:
            cur.execute("""
                UPDATE productos SET
                    precio_venta_mxn=CASE WHEN ?>0 THEN ? ELSE precio_venta_mxn END,
                    imagen_principal=CASE WHEN ?!='' THEN ? ELSE imagen_principal END,
                    imagen_2=CASE WHEN ?!='' THEN ? ELSE imagen_2 END,
                    imagen_3=CASE WHEN ?!='' THEN ? ELSE imagen_3 END,
                    principio_activo=CASE WHEN ?!='' THEN ? ELSE principio_activo END,
                    presentacion=CASE WHEN ?!='' THEN ? ELSE presentacion END,
                    categoria=CASE WHEN ?!='' THEN ? ELSE categoria END
                WHERE id_producto=?
            """, (
                precio, precio,
                img1, img1,
                img2, img2,
                img3, img3,
                principio, principio,
                presentacion, presentacion,
                categoria, categoria,
                row_db[0]
            ))
            act_fotos += 1
        else:
            cur.execute("""
                INSERT INTO productos (nombre, principio_activo, presentacion, categoria, precio_venta_mxn,
                    imagen_principal, imagen_2, imagen_3, disponibilidad, requiere_receta)
                VALUES (?,?,?,?,?,?,?,?,?,?)
            """, (nombre, principio, presentacion, categoria, precio, img1, img2, img3, "Disponible", 1))
            ins_fotos += 1

        if act_fotos % 500 == 0:
            conn.commit()
            print(f"  ... {act_fotos} actualizados (3 fotos)")

    conn.commit()
    print(f"✅ Catálogo 3 fotos: {act_fotos} actualizados, {ins_fotos} insertados")

    # 2) Cargar contigo.xlsx (85k)
    print("\n📥 Cargando contigo.xlsx (códigos reales)...")
    with pyxlsb.open_workbook(XLSB_CONTIGO) as wb2:
        with wb2.get_sheet(1) as sheet:
            contigo_act = 0
            contigo_ins = 0
            for i, row in enumerate(sheet.rows()):
                if i == 0:
                    continue
                vals = [c.v for c in row]
                if not any(vals):
                    continue
                codigo = str(vals[0] or "").strip()
                nombre = str(vals[1] or "").strip()
                categoria = str(vals[2] or "Medicamentos").strip()
                lab = str(vals[3] or "").strip()
                stock = vals[4] or 0
                precio_costo = vals[5] or 0
                precio_venta = vals[6] or 0
                precio_oferta = vals[7] or 0
                if not nombre:
                    continue

                # Buscar por código si es EAN
                row_db = None
                if re.fullmatch(r"\d{8,14}", codigo):
                    row_db = cur.execute("SELECT id_producto FROM productos WHERE codigo_barras=?", (codigo,)).fetchone()
                if not row_db:
                    row_db = cur.execute("SELECT id_producto FROM productos WHERE LOWER(nombre) LIKE ?", (norm(nombre)[:30] + "%",)).fetchone()

                if row_db:
                    cur.execute("""
                        UPDATE productos SET
                            codigo_barras=CASE WHEN ?!='' AND (codigo_barras IS NULL OR codigo_barras='') THEN ? ELSE codigo_barras END,
                            precio_venta_mxn=CASE WHEN ?>0 THEN ? ELSE precio_venta_mxn END,
                            laboratorio=CASE WHEN ?!='' THEN ? ELSE laboratorio END,
                            stock=?, precio_costo=?, precio_oferta=?
                        WHERE id_producto=?
                    """, (
                        codigo, codigo,
                        precio_venta, precio_venta,
                        lab, lab,
                        stock, precio_costo, precio_oferta,
                        row_db[0]
                    ))
                    contigo_act += 1
                else:
                    # insertar nuevo
                    cur.execute("""
                        INSERT INTO productos (nombre, categoria, laboratorio, stock,
                            precio_venta_mxn, precio_costo, precio_oferta, disponibilidad,
                            requiere_receta, codigo_barras)
                        VALUES (?,?,?,?,?,?,?,?,?,?)
                    """, (nombre, categoria, lab, stock, precio_venta, precio_costo, precio_oferta,
                          "Disponible", 1, codigo if re.fullmatch(r"\d{8,14}", codigo) else ""))
                    contigo_ins += 1

                if contigo_act % 2000 == 0:
                    conn.commit()
                    print(f"  ... {contigo_act} actualizados / {contigo_ins} insertados")

    conn.commit()
    print(f"✅ Contigo: {contigo_act} actualizados, {contigo_ins} insertados")

    # 3) Asegurar 3 imágenes en TODOS
    print("\n🖼️  Asegurando 3 imágenes por producto...")
    sin_img = 0
    cur.execute("SELECT id_producto, nombre, imagen_principal, imagen_2, imagen_3 FROM productos")
    todos = cur.fetchall()
    for r in todos:
        img1 = r["imagen_principal"] or ""
        if not img1:
            img1 = buscar_img_local(r["nombre"]) or "static/img/logos/logo-login.png"
            sin_img += 1
        img2 = r["imagen_2"] or img1
        img3 = r["imagen_3"] or img1
        if img1 != r["imagen_principal"] or img2 != r["imagen_2"] or img3 != r["imagen_3"]:
            cur.execute("UPDATE productos SET imagen_principal=?, imagen_2=?, imagen_3=? WHERE id_producto=?",
                        (img1, img2, img3, r["id_producto"]))
    conn.commit()
    conn.close()
    print(f"✅ 3 fotos aseguradas. Productos sin imagen local/URL: {sin_img}")

if __name__ == "__main__":
    main()
