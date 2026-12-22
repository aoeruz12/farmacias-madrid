import sqlite3, time, re, sys, random
import requests
from bs4 import BeautifulSoup

DB = "productos.db"
UA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36"
HEADERS = {"User-Agent": UA, "Accept-Language": "es-MX,es;q=0.9"}

def normalizar(txt):
    return re.sub(r"\s+", " ", (txt or "").strip().lower())

def buscar_en_plm(nombre, presentacion=""):
    q = f"{nombre} {presentacion}".strip()
    url = "https://www.plm.org.mx/buscar"
    try:
        r = requests.get(url, params={"q": q}, headers=HEADERS, timeout=20)
        if r.status_code != 200:
            print(f"  ⚠️ HTTP {r.status_code}")
            return []
        soup = BeautifulSoup(r.text, "html.parser")
        resultados = []
        for card in soup.select("a[href*='/medicamento/']")[:10]:
            href = card.get("href")
            texto = normalizar(card.get_text(" ", strip=True))
            resultados.append({"nombre": texto, "url": href})
        return resultados
    except Exception as e:
        print(f"  ⚠️ error buscando {q}: {e}")
        return []

def extraer_codigo_de_ficha(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=20)
        if r.status_code != 200:
            return None
        soup = BeautifulSoup(r.text, "html.parser")
        for el in soup.find_all(string=re.compile(r"c[oó]digo\s*de\s*barras", re.I)):
            m = re.search(r"\b(\d{8,14})\b", el)
            if m:
                return m.group(1)
        m = re.search(r"\b(750\d{10})\b", r.text)
        return m.group(1) if m else None
    except Exception as e:
        print(f"  ⚠️ error ficha {url}: {e}")
        return None

def main(limite=50):
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    rows = cur.execute("""
        SELECT id_producto, nombre, presentacion
        FROM productos
        WHERE codigo_barras IS NULL OR codigo_barras=''
        ORDER BY id_producto
        LIMIT ?
    """, (limite,)).fetchall()
    print(f"🔎 {len(rows)} productos sin código (límite {limite})")

    actualizados = 0
    for i, row in enumerate(rows, 1):
        nombre = row["nombre"]
        pres = row["presentacion"] or ""
        print(f"[{i}/{len(rows)}] {nombre} {pres}")
        resultados = buscar_en_plm(nombre, pres)
        if not resultados:
            print("  ❌ sin resultados")
            time.sleep(random.uniform(1.5, 3.0))
            continue
        ficha = resultados[0]["url"]
        codigo = extraer_codigo_de_ficha(ficha)
        if codigo:
            cur.execute("UPDATE productos SET codigo_barras=? WHERE id_producto=?", (codigo, row["id_producto"]))
            conn.commit()
            actualizados += 1
            print(f"  ✅ {codigo}")
        else:
            print("  ⚠️ sin código en ficha")
        time.sleep(random.uniform(1.5, 3.0))

    conn.close()
    print(f"🎯 Actualizados: {actualizados}")

if __name__ == "__main__":
    limite = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    main(limite)
