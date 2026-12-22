import sqlite3, requests, time, re, sys

DB = "productos.db"
API = "https://api.fda.gov/drug/ndc.json"
LIMIT = 1000

MAPA_PRINCIPIOS = {
    "paracetamol": "acetaminophen",
    "acetaminofen": "acetaminophen",
    "salbutamol": "albuterol",
    "ibuprofeno": "ibuprofen",
    "acido acetilsalicilico": "aspirin",
    "aspirina": "aspirin",
    "omeprazol": "omeprazole",
    "metformina": "metformin",
    "atorvastatina": "atorvastatin",
    "losartan": "losartan",
    "enalapril": "enalapril",
    "amlodipino": "amlodipine",
    "simvastatina": "simvastatin",
    "rosuvastatina": "rosuvastatin",
    "clopidogrel": "clopidogrel",
    "warfarina": "warfarin",
    "insulina": "insulin",
    "levotiroxina": "levothyroxine",
    "metoprolol": "metoprolol",
    "carvedilol": "carvedilol",
    "furosemida": "furosemide",
    "espironolactona": "spironolactone",
    "prednisona": "prednisone",
    "dexametasona": "dexamethasone",
    "hidrocortisona": "hydrocortisone",
    "amoxicilina": "amoxicillin",
    "azitromicina": "azithromycin",
    "claritromicina": "clarithromycin",
    "ciprofloxacino": "ciprofloxacin",
    "levofloxacino": "levofloxacin",
    "ceftriaxona": "ceftriaxone",
    "vancomicina": "vancomycin",
    "fluconazol": "fluconazole",
    "itraconazol": "itraconazole",
    "aciclovir": "acyclovir",
    "oseltamivir": "oseltamivir",
    "dipirona": "dipyrone",
    "metamizol": "metamizole",
    "tramadol": "tramadol",
    "morfina": "morphine",
    "fentanilo": "fentanyl",
    "ketorolaco": "ketorolac",
    "diclofenaco": "diclofenac",
    "naproxeno": "naproxen",
    "celecoxib": "celecoxib",
    "gabapentina": "gabapentin",
    "pregabalina": "pregabalin",
    "sertralina": "sertraline",
    "fluoxetina": "fluoxetine",
    "escitalopram": "escitalopram",
    "citalopram": "citalopram",
    "venlafaxina": "venlafaxine",
    "duloxetina": "duloxetine",
    "amitriptilina": "amitriptyline",
    "clonazepam": "clonazepam",
    "alprazolam": "alprazolam",
    "lorazepam": "lorazepam",
    "diazepam": "diazepam",
    "risperidona": "risperidone",
    "olanzapina": "olanzapine",
    "quetiapina": "quetiapine",
    "haloperidol": "haloperidol",
    "levodopa": "levodopa",
    "carbidopa": "carbidopa",
    "donepezilo": "donepezil",
    "memantina": "memantine",
}

def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())

def traducir_principio(pa):
    return MAPA_PRINCIPIOS.get(norm(pa), norm(pa))

def extraer_dosis(texto):
    m = re.search(r"(\d+(?:\.\d+)?)\s*(mg|mcg|g|ml|ui|iu)", texto or "", re.I)
    return m.group(0).lower().replace(" ", "") if m else ""

def descargar_por_fechas():
    """Descarga todo OpenFDA en lotes de 1 año (evita el límite de skip=26000)."""
    todos = []
    for anio in range(2010, 2027):
        fecha_ini = f"{anio}0101"
        fecha_fin = f"{anio}1231"
        q = f"marketing_start_date:[{fecha_ini} TO {fecha_fin}]"
        skip = 0
        while True:
            params = {"search": q, "limit": LIMIT, "skip": skip}
            try:
                r = requests.get(API, params=params, timeout=30)
                if r.status_code != 200:
                    print(f"  ⚠️ año {anio} skip={skip} HTTP {r.status_code}")
                    break
                d = r.json()
                res = d.get("results", [])
                if not res:
                    break
                todos.extend(res)
                print(f"  año {anio}: +{len(res)} (total {len(todos)})")
                skip += LIMIT
                time.sleep(0.3)
            except Exception as e:
                print(f"  ⚠️ año {anio} error: {e}")
                break
    return todos

def construir_indice(openfda):
    idx = {}
    for p in openfda:
        for a in (p.get("active_ingredients") or []):
            nombre = norm(a.get("name"))
            if nombre:
                idx.setdefault(nombre, []).append(p)
    return idx

def main():
    print("📥 Descargando OpenFDA por años...")
    openfda = descargar_por_fechas()
    print(f"✅ OpenFDA total: {len(openfda)}")

    idx = construir_indice(openfda)
    print(f"✅ Índice principios: {len(idx)}")

    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    rows = cur.execute("""
        SELECT id_producto, nombre, principio_activo
        FROM productos
        WHERE codigo_barras IS NULL OR codigo_barras=''
    """).fetchall()
    print(f"🔎 Sin código en DB: {len(rows)}")

    actualizados = 0
    ambiguos = 0
    for i, row in enumerate(rows, 1):
        nombre_db = norm(row["nombre"])
        principio_db = traducir_principio(row["principio_activo"])
        dosis_db = extraer_dosis(nombre_db)
        candidatos = idx.get(principio_db, [])
        if not candidatos:
            continue

        coinciden = []
        for c in candidatos:
            texto_c = norm(c.get("brand_name")) + " " + norm(c.get("generic_name"))
            dosis_c = extraer_dosis(texto_c)
            if dosis_db and dosis_c and dosis_db != dosis_c:
                continue
            coinciden.append(c)

        if len(coinciden) == 0:
            continue
        if len(coinciden) > 1:
            exactos = [c for c in coinciden if norm(c.get("brand_name")) in nombre_db or norm(c.get("generic_name")) in nombre_db]
            if len(exactos) == 1:
                coinciden = exactos
            else:
                ambiguos += 1
                continue

        mejor = coinciden[0]
        codigo = None
        packaging = mejor.get("packaging") or []
        if packaging:
            codigo = packaging[0].get("package_ndc")
        if not codigo:
            upc = (mejor.get("openfda") or {}).get("upc")
            if isinstance(upc, list) and upc:
                codigo = upc[0]
        if codigo:
            existe = cur.execute("SELECT id_producto FROM productos WHERE codigo_barras=? AND id_producto!=?", (codigo, row["id_producto"])).fetchone()
            if existe:
                ambiguos += 1
                continue
            cur.execute("UPDATE productos SET codigo_barras=? WHERE id_producto=?", (codigo, row["id_producto"]))
            actualizados += 1
            if actualizados % 25 == 0:
                conn.commit()
                print(f"  ... {actualizados} actualizados")
        if i % 500 == 0:
            print(f"  procesados {i}/{len(rows)}")

    conn.commit()
    conn.close()
    print(f"🎯 Actualizados: {actualizados}, ambiguos: {ambiguos}")

if __name__ == "__main__":
    main()
