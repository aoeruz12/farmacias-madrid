import sqlite3, re

MAPA = {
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

conn = sqlite3.connect("productos.db")
cur = conn.cursor()
rows = cur.execute("SELECT id_producto, principio_activo FROM productos WHERE principio_activo IS NOT NULL AND principio_activo!=''").fetchall()
cambiados = 0
for pid, pa in rows:
    pa_norm = norm(pa)
    if pa_norm in MAPA:
        cur.execute("UPDATE productos SET principio_activo=? WHERE id_producto=?", (MAPA[pa_norm], pid))
        cambiados += 1
conn.commit()
print(f"✅ principios normalizados: {cambiados}")
conn.close()
