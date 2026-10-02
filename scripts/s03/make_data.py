"""
Generates the session 3 dataset: cached responses for every call the labs make, so that the
notebooks run offline and the raw-copy-first principle is built into the material.

Produces, in data/:
  overpass_bridges_madrid.json      Overpass API response: bridges (way, bridge=yes) in central Madrid
  bicimad_stations.json             station status feed, nested; one station lacks its "dock" block
  aemet_step1_response.json         AEMET OpenData first response: a small JSON with the "datos" URL
  aemet_retiro_2025_daily.json      AEMET second response: 365 daily records, numbers as strings
  aemet_daily_schema.json           JSON Schema for one AEMET daily record
  stations_page_1.json .. _3.json   a paginated endpoint: three pages with a "next" link
  presas_espana.html                saved copy of a wiki-style page: a table of Spanish dams
  robots_example.txt                a robots.txt with allow and disallow rules

Field names and response shapes follow the real services; the values are synthetic.

    python scripts/make_data.py --check
"""
import argparse
import json
import os
import random

import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
SEED = 20261002


def overpass(rng):
    """Bridges in a bounding box, as Overpass returns them: elements with type, id, tags, nodes."""
    n = 47
    elements = []
    names = ["Puente de Segovia", "Puente de Toledo", "Puente del Rey", "Puente de la Reina Victoria",
             "Puente de Praga", "Puente de los Franceses", "Pasarela de Arganzuela", "Puente de Andorra",
             "Puente Oblicuo", "Puente de San Isidro", "Puente Monumental de Arganzuela", "Puente Verde"]
    for i in range(n):
        tags = {"bridge": "yes", "highway": rng.choice(["primary", "secondary", "residential", "footway", "cycleway"])}
        if i < len(names):
            tags["name"] = names[i]
        if rng.random() < 0.55:
            tags["layer"] = "1"
        if rng.random() < 0.30:
            tags["maxspeed"] = str(rng.choice([30, 50, 70]))
        if rng.random() < 0.20:
            tags["bridge:structure"] = rng.choice(["beam", "arch", "suspension"])
        elements.append({
            "type": "way",
            "id": int(4_000_000 + rng.integers(0, 90_000_000)),
            "nodes": [int(rng.integers(1e8, 9e8)) for _ in range(int(rng.integers(3, 9)))],
            "tags": tags,
        })
    doc = {
        "version": 0.6,
        "generator": "Overpass API 0.7.62",
        "osm3s": {"timestamp_osm_base": "2026-09-28T09:04:12Z",
                  "copyright": "The data included in this document is from www.openstreetmap.org. "
                               "The data is made available under ODbL."},
        "elements": elements,
    }
    with open(os.path.join(DATA, "overpass_bridges_madrid.json"), "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    return len(elements), sum(1 for e in elements if "name" in e["tags"])


def bicimad(rng):
    """A station-status feed: nested objects and one station missing its dock block."""
    stations = []
    for i in range(1, 41):
        total = int(rng.choice([18, 21, 24, 27, 30]))
        bikes = int(rng.integers(0, total + 1))
        st = {
            "id": i,
            "name": f"{i:03d} - Estación {i}",
            "address": f"Calle {i} n.º {int(rng.integers(1, 120))}",
            "activate": 1,
            "no_available": 0,
            "geometry": {"type": "Point", "coordinates": [round(-3.70 + rng.normal(0, 0.03), 6),
                                                          round(40.42 + rng.normal(0, 0.02), 6)]},
            "dock": {"total_bases": total, "dock_bikes": bikes, "free_bases": total - bikes},
            "light": int(rng.choice([0, 1, 2])),
        }
        stations.append(st)
    del stations[16]["dock"]                       # the station that becomes a silent NaN
    stations[16]["no_available"] = 1
    doc = {"code": "00", "description": "Success",
           "datetime": "2026-10-02T13:05:41.120",
           "data": stations}
    with open(os.path.join(DATA, "bicimad_stations.json"), "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    return len(stations)


def aemet(rng):
    """AEMET OpenData daily climatology for Retiro (3195), 2025: the two-step response, numbers as strings."""
    step1 = {"descripcion": "exito", "estado": 200,
             "datos": "https://opendata.aemet.es/opendata/sh/5f0c2b7a",
             "metadatos": "https://opendata.aemet.es/opendata/sh/b3aa0f3a"}
    with open(os.path.join(DATA, "aemet_step1_response.json"), "w", encoding="utf-8") as f:
        json.dump(step1, f, ensure_ascii=False, indent=1)

    days = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    doy = np.arange(len(days))
    tmed = 14.5 + 9.5 * np.sin(2 * np.pi * (doy - 110) / 365) + rng.normal(0, 1.8, len(days))
    trange = 6 + 4 * np.sin(2 * np.pi * (doy - 110) / 365) ** 2
    wet = rng.random(len(days)) < (0.22 - 0.16 * np.sin(2 * np.pi * (doy - 110) / 365))
    prec = np.where(wet, rng.gamma(1.6, 4.0, len(days)), 0.0)
    prec[rng.random(len(days)) < 0.03] = 0.0

    def s(v, dec=1):
        return f"{v:.{dec}f}".replace(".", ",")

    records = []
    for i, d in enumerate(days):
        pres_min_v = 940 + rng.normal(0, 5)
        rec = {
            "fecha": d.strftime("%Y-%m-%d"),
            "indicativo": "3195",
            "nombre": "MADRID, RETIRO",
            "provincia": "MADRID",
            "altitud": "667",
            "tmed": s(tmed[i]),
            "prec": "Ip" if 0 < prec[i] < 0.1 else s(prec[i]),
            "tmin": s(tmed[i] - trange[i] / 2),
            "horatmin": f"{int(rng.integers(4, 8)):02d}:{int(rng.integers(0, 60)):02d}",
            "tmax": s(tmed[i] + trange[i] / 2),
            "horatmax": f"{int(rng.integers(13, 17)):02d}:{int(rng.integers(0, 60)):02d}",
            "dir": f"{int(rng.integers(1, 36)):02d}",
            "velmedia": s(max(0.3, rng.normal(2.2, 0.9))),
            "racha": s(max(3.0, rng.normal(8.5, 3.0))),
            "horaracha": f"{int(rng.integers(0, 24)):02d}:{int(rng.integers(0, 60)):02d}",
            "presMax": s(pres_min_v + abs(rng.normal(4, 1.5))),
            "horaPresMax": "10",
            "presMin": s(pres_min_v),
            "horaPresMin": "16",
        }
        records.append(rec)
    # three days with no measurement, as AEMET does: the key is simply absent
    for k in (37, 201, 302):
        for key in ("tmed", "tmin", "tmax", "horatmin", "horatmax"):
            records[k].pop(key, None)
    with open(os.path.join(DATA, "aemet_retiro_2025_daily.json"), "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=1)

    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "AEMET daily climatology record",
        "type": "object",
        "properties": {
            "fecha": {"type": "string", "pattern": "^\\d{4}-\\d{2}-\\d{2}$"},
            "indicativo": {"type": "string"},
            "nombre": {"type": "string"},
            "tmed": {"type": "string", "pattern": "^-?\\d+,\\d$"},
            "tmin": {"type": "string", "pattern": "^-?\\d+,\\d$"},
            "tmax": {"type": "string", "pattern": "^-?\\d+,\\d$"},
            "prec": {"type": "string", "pattern": "^(Ip|\\d+,\\d)$"},
        },
        "required": ["fecha", "indicativo", "nombre", "prec"],
    }
    with open(os.path.join(DATA, "aemet_daily_schema.json"), "w", encoding="utf-8") as f:
        json.dump(schema, f, ensure_ascii=False, indent=1)

    num = pd.DataFrame(records)
    p = num["prec"].replace("Ip", "0,0").str.replace(",", ".").astype(float)
    return len(records), round(float(p.sum()), 1), num.loc[p.idxmax(), "fecha"], round(float(p.max()), 1)


def paginated(rng):
    """A paginated endpoint, datos.madrid.es style: 3 pages, 25 items each except the last, next link."""
    items = [{"id": 1000 + i, "name": f"Aforo {1000 + i}", "district": rng.choice(["Centro", "Retiro", "Chamartín", "Arganzuela"]),
              "intensity": int(rng.integers(120, 2400))} for i in range(63)]
    base = "https://datos.madrid.es/egob/catalogo/aforos.json"
    pages = [items[0:25], items[25:50], items[50:63]]
    for n, page in enumerate(pages, 1):
        doc = {"@context": {"c": "http://www.w3.org/2004/02/skos/core#"},
               "page": n, "page_size": 25, "total": len(items),
               "next": f"{base}?page={n + 1}" if n < 3 else None,
               "@graph": page}
        with open(os.path.join(DATA, f"stations_page_{n}.json"), "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
    return len(items)


def web_page(rng):
    """A saved copy of a wiki-style page listing dams: a real table, plus data outside tables."""
    dams = [
        ("Presa de Alcántara", "Tajo", "Cáceres", 130, 3162, 1969), ("Presa de La Serena", "Zújar", "Badajoz", 91, 3219, 1990),
        ("Presa de Almendra", "Tormes", "Salamanca", 202, 2648, 1970), ("Presa de Buendía", "Guadiela", "Cuenca", 79, 1639, 1958),
        ("Presa de Mequinenza", "Ebro", "Zaragoza", 79, 1530, 1966), ("Presa de Cíjara", "Guadiana", "Badajoz", 80, 1505, 1956),
        ("Presa de Valdecañas", "Tajo", "Cáceres", 98, 1446, 1964), ("Presa de Entrepeñas", "Tajo", "Guadalajara", 84, 803, 1956),
        ("Presa de El Atazar", "Lozoya", "Madrid", 134, 425, 1972), ("Presa de Valmayor", "Aulencia", "Madrid", 60, 124, 1976),
        ("Presa de El Grado", "Cinca", "Huesca", 130, 399, 1969), ("Presa de Canelles", "Noguera Ribagorzana", "Lleida", 151, 679, 1960),
        ("Presa de Iznájar", "Genil", "Córdoba", 122, 981, 1969), ("Presa de la Hoz", "Guadarrama", "Madrid", 47, 96.4, 1994),
        ("Presa de Riaño", "Esla", "León", 101, 651, 1987), ("Presa de Ricobayo", "Esla", "Zamora", 99, 1145, 1935),
        ("Presa de Aldeadávila", "Duero", "Salamanca", 140, 115, 1962), ("Presa de Susqueda", "Ter", "Girona", 135, 233, 1968),
    ]
    rows = ""
    for i, (n, r, p, h, c, y) in enumerate(dams):
        cap = f"{c:,.1f}".replace(",", "@").replace(".", ",").replace("@", ".") if c < 1000 else f"{c:,.0f}".replace(",", ".")
        note = '<sup id="cite_ref-3"><a href="#cite_note-3">[3]</a></sup>' if i in (0, 13) else ""
        rows += (f'<tr><td><a href="/wiki/{n.replace(" ", "_")}" title="{n}">{n}</a>{note}</td>'
                 f'<td>{r}</td><td>{p}</td><td style="text-align:right">{h}</td>'
                 f'<td style="text-align:right">{cap}</td><td>{y}</td></tr>\n')
    html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<title>Anexo:Presas de España - Wikipedia (saved copy)</title></head>
<body>
<div id="content">
<h1 id="firstHeading">Anexo:Presas de España</h1>
<div class="infobox" id="resumen">
  <p class="dato"><span class="etiqueta">Presas inventariadas</span> <span class="valor">1.226</span></p>
  <p class="dato"><span class="etiqueta">Capacidad total</span> <span class="valor">56.000 hm³</span></p>
  <p class="dato"><span class="etiqueta">Última actualización</span> <span class="valor">12 de marzo de 2026</span></p>
</div>
<p>La siguiente tabla recoge las presas de mayor capacidad de España. Los datos de altura y capacidad
proceden del Inventario de Presas y Embalses del <a href="https://www.miteco.gob.es" class="external">MITECO</a>.</p>
<h2><span class="mw-headline" id="Presas_de_mayor_capacidad">Presas de mayor capacidad</span></h2>
<table class="wikitable sortable" id="tabla-presas">
<thead><tr><th>Presa</th><th>Río</th><th>Provincia</th><th>Altura (m)</th><th>Capacidad (hm³)</th><th>Año</th></tr></thead>
<tbody>
{rows}</tbody>
</table>
<h2><span class="mw-headline" id="Presas_por_comunidad">Presas por comunidad autónoma</span></h2>
<ul class="lista-comunidades">
  <li><a href="/wiki/Presas_de_Andalucia">Andalucía</a> <span class="conteo">(203)</span></li>
  <li><a href="/wiki/Presas_de_Castilla_y_Leon">Castilla y León</a> <span class="conteo">(160)</span></li>
  <li><a href="/wiki/Presas_de_Cataluna">Cataluña</a> <span class="conteo">(118)</span></li>
  <li><a href="/wiki/Presas_de_Extremadura">Extremadura</a> <span class="conteo">(101)</span></li>
  <li><a href="/wiki/Presas_de_Madrid">Comunidad de Madrid</a> <span class="conteo">(31)</span></li>
</ul>
<div class="references"><ol><li id="cite_note-3">Valor revisado en 2024 tras el recrecimiento.</li></ol></div>
<div id="footer">Contenido disponible bajo la licencia Creative Commons Atribución-CompartirIgual 4.0.</div>
</div>
</body></html>
"""
    with open(os.path.join(DATA, "presas_espana.html"), "w", encoding="utf-8") as f:
        f.write(html)
    robots = """# robots.txt (example, saved with the page)
User-agent: *
Allow: /wiki/
Disallow: /w/
Disallow: /api/
Disallow: /Special:
Crawl-delay: 1

User-agent: BadBot
Disallow: /
"""
    with open(os.path.join(DATA, "robots_example.txt"), "w", encoding="utf-8") as f:
        f.write(robots)
    return len(dams), sum(1 for d in dams if d[2] == "Madrid")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    os.makedirs(DATA, exist_ok=True)
    rng = np.random.default_rng(SEED)
    random.seed(SEED)
    n_br, n_named = overpass(rng)
    n_st = bicimad(rng)
    n_days, prec_total, wettest, wettest_mm = aemet(rng)
    n_items = paginated(rng)
    n_dams, n_madrid = web_page(rng)
    print("Data written to", DATA)
    if args.check:
        print("\n--- values for the asserts ---")
        print("overpass: bridges          =", n_br, "| with a name =", n_named)
        print("bicimad: stations          =", n_st, "| one without dock block (index 16, id 17)")
        print("aemet: daily records       =", n_days, "| annual precipitation =", prec_total, "mm")
        print("aemet: wettest day         =", wettest, "with", wettest_mm, "mm")
        print("paginated: items           =", n_items, "over 3 pages")
        print("web page: dams in table    =", n_dams, "| in Madrid =", n_madrid)


if __name__ == "__main__":
    main()
