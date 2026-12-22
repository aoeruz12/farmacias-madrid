import os, re, sqlite3, subprocess, shutil, time
from pathlib import Path

DB = "productos.db"
IMG_DEST = Path("static/img/productos")
IMG_DEST.mkdir(parents=True, exist_ok=True)
TESSDATA = os.path.expanduser("~/farmacias-madrid/tessdata")

# Carpetas donde buscar fotos de medicamentos
CARPETAS = [
    "/sdcard/Pictures/WhatsApp",
    "/sdcard/jarabes sin caja",
    "/sdcard/ofertas cremas",
    "/sdcard/DCIM",
]

def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())

def limpiar_nombre(lineas):
    """Toma las primeras líneas legibles del OCR y saca un nombre de medicamento."""
    texto = " ".join(lineas)
    texto = re.sub(r"[|_\[\]{}<>^~`]+", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    if len(texto) < 3:
        return None, "", ""
    
    # Buscar dosis/presentación (ej. 50 mg, 0.86 mg/5 mL, 100 mg)
    m_dosis = re.search(r"(\d+(?:\.\d+)?\s*(?:mg|mcg|g|ml|mL|UI|U)\b(?:\s*/\s*\d+(?:\.\d+)?\s*(?:mg|mcg|g|ml|mL|UI|U))?)", texto, re.I)
    presentacion = m_dosis.group(1) if m_dosis else ""
    
    # Tomar las primeras 4-6 palabras como nombre comercial
    palabras = re.findall(r"[A-Za-zÁÉÍÓÚáéíóúÑñ0-9\-]+", texto)
    if not palabras:
        return None, "", ""
    
    nombre = " ".join(palabras[:5]).strip()
    if len(nombre) < 3:
        return None, "", ""
    return nombre, presentacion, texto[:200]

def buscar_similar(cur, nombre):
    n = norm(nombre)
    if not n:
        return None
    # Buscar por coincidencia exacta o parcial
    row = cur.execute("SELECT id_producto FROM productos WHERE LOWER(nombre) LIKE ? LIMIT 1", (f"%{n[:15]}%",)).fetchone()
    return row[0] if row else None

def insertar_producto(cur, nombre, presentacion, ruta_img, codigo_barras):
    # Guardar imagen local con nombre seguro
    ext = Path(ruta_img).suffix.lower() or ".jpg"
    safe = re.sub(r"[^a-zA-Z0-9]+", "_", nombre.lower())[:50]
    destino = IMG_DEST / f"{safe}{ext}"
    if not destino.exists():
        try:
            shutil.copy2(ruta_img, destino)
        except Exception as e:
            print(f"  ⚠️ no se pudo copiar imagen: {e}")
    
    img_rel = str(destino.relative_to(Path(".")))
    
    cur.execute("""
        INSERT INTO productos (nombre, principio_activo, presentacion, precio_venta_mxn,
                               requiere_receta, imagen_principal, disponibilidad, codigo_barras)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        nombre,
        "",
        presentacion,
        0,          # precio pendiente de asignar
        1,
        img_rel,
        "Disponible",
        codigo_barras or ""
    ))
    return cur.lastrowid

def procesar_imagen(ruta_img):
    # 1) Intentar código de barras
    codigo = ""
    try:
        out = subprocess.check_output(["zbarimg", "-q", "--raw", ruta_img], stderr=subprocess.DEVNULL, timeout=15).decode("utf-8", "ignore").strip()
        if out:
            codigo = out.splitlines()[0].strip()
    except Exception:
        pass
    
    # 2) OCR con español
    env = os.environ.copy()
    env["TESSDATA_PREFIX"] = TESSDATA
    try:
        txt = subprocess.check_output(
            ["tesseract", ruta_img, "stdout", "-l", "spa", "--psm", "6"],
            stderr=subprocess.DEVNULL, env=env, timeout=30
        ).decode("utf-8", "ignore")
    except Exception:
        return None, "", "", ""
    
    lineas = [l.strip() for l in txt.splitlines() if len(l.strip()) >= 3]
    if not lineas:
        return None, "", "", ""
    
    nombre, presentacion, resumen = limpiar_nombre(lineas)
    return nombre, presentacion, codigo, resumen

def main():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    total_procesadas = 0
    nuevos = 0

    for carpeta in CARPETAS:
        if not os.path.isdir(carpeta):
            print(f"⚠️ carpeta no existe: {carpeta}")
            continue
        print(f"\n📂 Procesando: {carpeta}")
        imagenes = []
        for ext in ("*.jpg", "*.jpeg", "*.JPG", "*.JPEG", "*.png"):
            imagenes.extend(Path(carpeta).rglob(ext))
        print(f"  Encontradas: {len(imagenes)}")
        
        for i, img in enumerate(imagenes, 1):
            if i % 25 == 0:
                conn.commit()
                print(f"  progreso: {i}/{len(imagenes)} (nuevos: {nuevos})")
            
            nombre, presentacion, codigo, resumen = procesar_imagen(str(img))
            total_procesadas += 1
            if not nombre:
                continue
            
            # Verificar si ya existe
            if buscar_similar(cur, nombre):
                continue
            
            # Insertar nuevo
            try:
                pid = insertar_producto(cur, nombre, presentacion, str(img), codigo)
                nuevos += 1
                print(f"  ➕ Nuevo #{pid}: {nombre} {presentacion}")
            except Exception as e:
                print(f"  ⚠️ error insertando: {e}")
            
            time.sleep(0.05)
    
    conn.commit()
    conn.close()
    print(f"\n✅ Terminado. Procesadas: {total_procesadas}, Nuevos insertados: {nuevos}")

if __name__ == "__main__":
    main()
