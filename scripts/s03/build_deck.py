"""Session 3 deck: Data acquisition, APIs, JSON and web scraping. Long version on the ACS-UPM template."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tpl
from tpl import *
from tpl import _round, _fill, _noline, _line, _run, session_strip, timeline
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

MID = "CFD8DC"
BASE = os.path.dirname(HERE)
tpl.FOOTER_CENTRE = "Module 2. S03: Data acquisition"

d = Deck()
ACC = [PURPLE, TEAL_D]
acc = lambda i: ACC[i % 2]


def sub(s, text):
    txt(s, text, 0.41, 1.02, 12.2, 0.30, HNL, 14.5, GREY_TXT)


def arrow(s, x, y, w=0.14, h=0.22, color=MID):
    ar = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(h))
    _fill(ar, color); _noline(ar)


def cite(s, text, y=6.82):
    txt(s, text, 0.41, y, 12.5, 0.22, HNL, 9.5, GREY_TXT, italic=True)


# ===================================================================== 1
d.cover("Session 3", "Data acquisition:", "APIs, JSON and web scraping",
        "Module 2. Data Fusion, Preparation and Visualization applied to Civil Engineering",
        "ACS-UPM Diploma on Engineering, Data Science and AI",
        "Antía Fernández", "2026", "Notebook: bit.ly/acs-mod2-s3")
d.notes(d.prs.slides[-1],
        "Spare AEMET keys ready for whoever did not receive one. Everyone opens Lab 3.1 and runs the "
        "setup cells now. State the aim in one sentence: by the end of the session every student will "
        "have built a dataset by script, with its raw copy, its schema and its provenance note.")

# ===================================================================== 2
s = d.slide("Structure of the course")
session_strip(s, 20, highlight={1, 2, 3, 19, 20}, y=1.30, h=0.34)
timeline(s, [
    {"tag": "Data basics", "kicker": "Session 1", "title": "Landscape of\ndata formats",
     "date": "Sept 18, 2026", "meta": "2 h", "body": "Data models, structures and file formats: CSV, JSON, Parquet, GeoJSON, shapefiles."},
    {"kicker": "Session 2", "title": "Unstructured civil\nengineering data",
     "date": "Sept 25, 2026", "meta": "2 h", "body": "Extraction from documents, web pages and imagery: PDF reports, HTML tables, satellite images."},
    {"kicker": "Session 3", "title": "Data acquisition:\nAPIs and web scraping",
     "date": "Oct 2, 2026", "meta": "2 h", "body": "Acquisition through REST APIs and web extraction, and the rules that govern it."},
    {"tag": "Data visualization", "kicker": "Session 19", "title": "Visualization\ndesign principles",
     "date": "Dec 4, 2026", "meta": "2 h", "body": "Principles of visual encoding, chart selection and the reporting of uncertainty."},
    {"kicker": "Session 20", "title": "Interactive\nvisualizations",
     "date": "Dec 11, 2026", "meta": "2 h", "body": "Interactive visualisation with Plotly: exploration, filtering and publication."},
], marker=2, x0=0.53, pitch=2.55, colw=2.25)
d.notes(s, "Thirty seconds. Third and last session of the data-basics block; the next time we meet is "
           "December, for visualization. Sessions 4 to 18 are taught by colleagues.")

# ===================================================================== 3
s = d.slide("Three questions from last Friday")
sub(s, "Retrieval practice on session 2, followed by the point most frequently raised in the exit tickets")
qs = [("Which programmatic test distinguishes a scanned PDF from one with a text layer?", "pdffonts lists no font; extract_text() is empty"),
      ("Which three attributes of the source are recorded in the first line of the verification log?", "document, page, edition or date"),
      ("The reservoir surface was estimated at 307.1 ha by two routes. Which were they, and why was their agreement significant?", "web bulletin and satellite image: independent sources in agreement")]
for i, (q, a) in enumerate(qs):
    y = 1.55 + i * 1.32
    card(s, 0.41, y, 12.5, 1.15, LILAC if i % 2 == 0 else GREY1, alpha=40 if i % 2 == 0 else 100)
    badge(s, i + 1, 0.72, y + 0.35, acc(i))
    rich(s, [q], 1.42, y + 0.18, 7.4, 0.85, size=14, anchor=MSO_ANCHOR.MIDDLE)
    card(s, 9.10, y + 0.24, 3.55, 0.68, WHITE, alpha=100)
    txt(s, a, 9.25, y + 0.24, 3.3, 0.68, MONO, 9.5, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
banner(s, "The principle underlying this session:", "a dataset that cannot be reacquired supports a result that cannot be verified.",
       x=0.41, y=5.60, w=12.5, h=0.52, fill=NAVY2, size=13)
txt(s, "The answers in the right-hand column are revealed after discussion.", 0.41, 6.30, 12.0, 0.28, HNL, 11.5, GREY_TXT, italic=True)
d.notes(s, "Retrieval practice. Ask, wait, accept the first reasonable answer, then reveal. The banner is "
           "the bridge: on Friday we kept the raw PDF and wrote a log; today the raw copy and the note "
           "are steps of a pipeline that runs by itself.")

# ===================================================================== 4
s = d.slide("Learning objectives")
sub(s, "By the end of the session, students should be able to:")
obj = [("Diagnose", "and repair a malformed JSON document from the parser's messages, distinguishing validity from correctness."),
       ("Transform", "a nested API response into a tabular structure with json_normalize, preserving its provenance attributes."),
       ("Construct", "a request to an unfamiliar API from its documentation, with credentials held outside the source code."),
       ("Implement", "the complete acquisition pipeline: raw copy, schema validation, typed table, Parquet export and provenance record."),
       ("Manage", "the characteristic behaviour of production endpoints: string-encoded values, pagination and rate limiting."),
       ("Extract", "data from a web page that offers no API, having first established the conditions governing its reuse.")]
for i, (v, r) in enumerate(obj):
    y = 1.55 + i * 0.86
    card(s, 0.41, y, 12.5, 0.76, LILAC if i < 4 else GREY1, alpha=40 if i < 4 else 100)
    badge(s, f"{i + 1:02d}", 0.70, y + 0.16, acc(0) if i < 4 else acc(1))
    txt(s, v, 1.36, y + 0.20, 1.35, 0.36, HN, 15, NAVY, bold=True)
    rich(s, [r], 2.80, y + 0.22, 9.8, 0.45, size=13.5)
txt(s, "Objectives 1 and 2 are assessed in Lab 3.1; 3 to 5 in Lab 3.2; 6 in Lab 3.3.", 0.41, 6.80, 11, 0.26, HNL, 10, GREY_TXT, italic=True)
d.notes(s, "Six observable verbs, one per lab exercise family. The fourth is the one to underline: the "
           "chain, not the call, is what the session teaches.")

# ===================================================================== 5
s = d.slide("Session roadmap")
sub(s, "Each expository block precedes the laboratory that practises it. 109 minutes including the break; 11 in reserve")
rows = [("0", "Opening: retrieval questions, aim, acquisition routes and the pipeline", "7", False),
        ("1", "JSON: syntax, from hierarchical to tabular form, schema validation", "7", False),
        ("LAB", "Lab 3.1: repair, normalisation and schema validation", "15", True),
        ("2", "APIs: REST and HTTP, status codes, pagination, authentication, AEMET", "14", False),
        ("LAB", "Lab 3.2: one year of Retiro observations through the complete pipeline", "24", True),
        ("", "Checkpoint and break", "6", False),
        ("3", "Web scraping: order of preference, legal framework, document structure", "10", False),
        ("LAB", "Lab 3.3: Spanish dams from a web page, with an evidential record", "18", True),
        ("4", "Close: synthesis, deliverable and exit ticket", "8", False)]
for i, (n, t, mins, hot) in enumerate(rows):
    y = 1.50 + i * 0.585
    card(s, 0.41, y, 12.5, 0.52, LILAC if hot else GREY1, alpha=40 if hot else 100)
    if n == "LAB":
        pill(s, "LAB", 0.62, y + 0.10, w=0.72, color=PURPLE, size=9)
    elif n:
        badge(s, n, 0.68, y + 0.06, acc(i), d=0.40)
    txt(s, t, 1.55, y + 0.10, 8.6, 0.34, HN if n else HNL, 13, NAVY, bold=bool(n))
    txt(s, mins + " min", 10.30, y + 0.12, 1.1, 0.30, HN, 12.5, NAVY, align=PP_ALIGN.RIGHT)
    pill(s, "laptops" if hot else "notebook", 11.55, y + 0.11, w=1.10, color=PURPLE if hot else "9AA3B2", size=9)
txt(s, "Fifty-seven minutes of practice. Each live request is paired with a cached response, so that the laboratories do not depend on network availability.",
    0.41, 6.82, 12.5, 0.28, HNL, 11, GREY_TXT, italic=True)
d.notes(s, "The reserve is taken from Lab 3.1 if needed, never from Lab 3.2 or 3.3. If the room is far "
           "ahead of time, the scavenger hunt in the appendix closes the session.")

# ===================================================================== 6
s = d.section("BLOCK 0", "A verifiable dataset",
              "Acquired programmatically, retained in raw form and validated against a schema,\nwith its origin and date documented. Each laboratory produces one such dataset.")
d.notes(s, "The aim. Say it and move on: every lab ends with the same four things on disk.")

# ===================================================================== 7
s = d.slide("Four routes to data acquisition")
sub(s, "Every data project begins by selecting a route, each with characteristic costs. Two are addressed in this session")
ways = [("Manual download", "from a portal, by hand", "Inexpensive once, but not exactly reproducible: the filters and version applied are rarely recorded.", "Session 1: reading", "9AA3B2", False),
        ("Database query", "SQL, within an organisation", "Reproducible and typed; requires access rights and depends on a schema designed by others.", "Outside this module", "9AA3B2", False),
        ("API request", "a service designed for programs", "Reproducible and documented, but rate-limited; responses are hierarchical and require normalisation.", "Blocks 1 and 2", PURPLE, True),
        ("Web scraping", "a page designed for readers", "Any visible content can be extracted, but the method is fragile and subject to non-technical constraints.", "Block 3", TEAL_D, True)]
for i, (t, sub_, body, when, col, hot) in enumerate(ways):
    x = 0.41 + i * 3.16
    card(s, x, 1.50, 3.00, 4.35, LILAC if hot else GREY1, alpha=40 if hot else 100)
    badge(s, i + 1, x + 0.25, 1.70, col)
    txt(s, t, x + 0.85, 1.72, 2.1, 0.60, HN, 14.5, NAVY, bold=True, spacing=1.05)
    txt(s, sub_, x + 0.25, 2.40, 2.55, 0.30, HNL, 11, GREY_TXT, italic=True)
    rich(s, [body], x + 0.25, 2.80, 2.55, 1.75, size=11.5)
    pill(s, when, x + 0.25, 5.30, w=2.50, color=col, size=9)
banner(s, "Order of preference:", "an official API, then a bulk download, and web scraping only as a last resort.",
       x=0.41, y=6.10, w=12.5, h=0.52, fill=NAVY2, size=13.5)
cite(s, "Framework adapted from Kolter and Virtue, CMU 15-388 Practical Data Science, lecture on data collection.")
d.notes(s, "The map of the session, like the four routes of Friday. Ways 3 and 4 are today's. Ask which "
           "one the format card of session 1 used: almost everyone downloaded by hand, which is why the "
           "deliverable at the end asks them to re-acquire the same dataset by script.")

# ===================================================================== 8
s = d.slide("The acquisition pipeline")
sub(s, "Six stages executed by a script. Each laboratory concludes with the same four artefacts")
steps = [("Request", "constructed from the documentation", TEAL_D),
         ("Raw copy", "the response as received, time-stamped", PURPLE),
         ("Normalise", "hierarchy to rows, provenance retained", TEAL_D),
         ("Validate", "conformance to a declared schema", PURPLE),
         ("Type", "explicit types; export to Parquet", TEAL_D),
         ("Document", "origin, date, licence and caveats", PURPLE)]
for i, (t, b, col) in enumerate(steps):
    x = 0.41 + i * 2.10
    card(s, x, 1.55, 1.95, 2.35, LILAC if col == PURPLE else GREY1, alpha=40 if col == PURPLE else 100)
    badge(s, i + 1, x + 0.72, 1.75, col, d=0.50)
    txt(s, t, x + 0.15, 2.40, 1.65, 0.36, HN, 15, NAVY, bold=True, align=PP_ALIGN.CENTER)
    rich(s, [b], x + 0.15, 2.85, 1.65, 1.0, size=10.5, align=PP_ALIGN.CENTER, color=GREY_TXT)
    if i < 5:
        arrow(s, x + 1.97, 2.55, w=0.11, h=0.20)
card(s, 0.41, 4.15, 6.10, 1.85, NAVY, alpha=100)
txt(s, "Artefacts produced by each laboratory", 0.70, 4.28, 5.6, 0.30, HN, 13.5, TEAL, bold=True)
txt(s, "raw/  the unmodified response, time-stamped\ntable.parquet  typed, with provenance columns\nschema.json  the structure a record must satisfy\nprovenance.json  the provenance record",
    0.70, 4.62, 5.6, 1.35, MONO, 10.5, "E8EDF2", spacing=1.25)
card(s, 6.83, 4.15, 6.09, 1.85, LILAC)
txt(s, "Why the raw copy precedes all processing", 7.12, 4.28, 5.6, 0.30, HN, 13.5, PURPLE, bold=True)
rich(s, ["Services modify their responses, revoke credentials or cease operation. A time-stamped raw copy is the only evidence of the source from which a table was derived. In session 2 this role was played by the PDF; here it is a file written before any transformation."],
     7.12, 4.62, 5.6, 1.35, size=11.5)
banner(s, "The pipeline organises the session:", "blocks 1 to 3 vary the source, while the six stages remain constant.",
       x=0.41, y=6.20, w=12.5, h=0.50, fill=NAVY2, size=13.5)
d.notes(s, "The spine. Every lab follows these six steps in this order, and the checks in the notebooks "
           "test each step. Point at step 2: it is the one everyone skips because nothing visible depends "
           "on it, until a year later.")

# ===================================================================== 9
s = d.section("BLOCK 1", "JSON, the interchange format",
              "All the services considered respond in JSON. Its syntax is small and strict; the principal\ndifficulty lies in transforming a hierarchy into a table without loss of information.",
              ["object", "array", "null", "json_normalize", "schema"])
d.notes(s, "Seven minutes, five slides. The block follows the UPM course material by D. Garijo and P. "
           "Calleja; credit them if the slides circulate.")

# ===================================================================== 10
s = d.slide("The JSON data model")
sub(s, "A text-based format for structured data. A document is an object or an array, within which values may nest")
code(s, """{
  "id": "PT-2024-117",
  "name": "Pasarela peatonal PK 23+400",
  "spans_m": [28.5, 31.0, 28.5],
  "inspection": { "last": "2026-03-12",
                  "rating": "B" },
  "operational": true,
  "owner": null
}""", 0.41, 1.50, 5.60, 3.40, 12)
rules = [("Objects contain key and value pairs", "Keys are strings in double quotation marks; member order carries no meaning."),
         ("Six value types", "string, number, boolean, null, object and array. There is no date type, no NaN and no comment syntax."),
         ("Strict separators", "A missing or trailing comma renders the entire document invalid."),
         ("Hierarchical, not tabular", "Objects and arrays may nest to any depth; tabular analysis requires normalisation.")]
for i, (t, b) in enumerate(rules):
    y = 1.50 + i * 0.90
    card(s, 6.35, y, 6.57, 0.80, LILAC if i == 3 else GREY1, alpha=40 if i == 3 else 100)
    badge(s, i + 1, 6.58, y + 0.18, acc(i))
    txt(s, t, 7.20, y + 0.08, 5.6, 0.30, HN, 13, NAVY, bold=True)
    rich(s, [b], 7.20, y + 0.40, 5.6, 0.38, size=11)
banner(s, "Correspondence with Python:", "object to dict, array to list, null to None, true and false to True and False, number to int or float.",
       x=0.41, y=5.30, w=12.5, h=0.50, fill=NAVY2, size=12.5)
txt(s, "Dates are conventionally encoded as ISO 8601 strings (2026-03-12). Values written with a decimal comma are strings rather than numbers, which is how AEMET transmits them.",
    0.41, 6.00, 12.5, 0.45, HNL, 11.5, GREY_TXT, italic=True)
cite(s, "IETF RFC 8259, The JavaScript Object Notation (JSON) Data Interchange Format.")
d.notes(s, "One slide replaces the four of the previous version. The four rules are what a validator "
           "checks; the banner is the mapping the json library applies. The italic line prepares Lab 3.2.")

# ===================================================================== 11
s = d.slide("Validity and correctness")
sub(s, "Two documents from a sensor gateway, to be read as a parser reads them: quotation marks, commas and brackets")
code(s, """{
  "id": "sensor-P2",
  "status": operational,
  "readings": [
    {"t": 34.1, "unit": "degC"}
    {"t": 35.0, "unit": "degC"}
  ]
}""", 0.41, 1.50, 6.05, 2.70, 11.5)
code(s, """{
  "id": "sensor-E1",
  "location": {
    "lat": "40.4168",
    "lon": "-3.7038"
  },
  "readings": [],
}""", 6.83, 1.50, 6.09, 2.70, 11.5)
txt(s, "Neither document is valid JSON. Why?", 0.41, 4.35, 6.05, 0.32, HN, 14, NAVY, bold=True)
rich(s, ["The first contains two syntax errors and the second one; the parser reports the position of each."], 0.41, 4.70, 6.05, 0.6, size=12)
txt(s, "A further defect is not syntactic", 6.83, 4.35, 6.09, 0.32, HN, 14, PURPLE, bold=True)
rich(s, ["Once the comma is removed the second document parses, yet it would still compromise an analysis. Which value, and why?"], 6.83, 4.70, 6.09, 0.6, size=12)
banner(s, "A valid document satisfies the parser; a correct one satisfies the analysis.", "JSON Schema addresses the gap.",
       x=0.41, y=5.60, w=12.5, h=0.52, fill=NAVY2, size=13)
d.notes(s, "Two minutes, in pairs, no laptops. Example 1: an unquoted value and a missing comma between "
           "the array objects. Example 2: a trailing comma. The non-syntax problem: lat and lon are "
           "strings; the document is valid and any map or sum breaks later. Do not reveal the schema "
           "yet; it is two slides ahead.")

# ===================================================================== 12
s = d.slide("Python objects and JSON documents")
sub(s, "Four functions of the standard library, and two behaviours that commonly lead to error")
fns = [("json.load(f)", "deserialises a file"), ("json.loads(s)", "deserialises a string"),
       ("json.dump(obj, f)", "serialises to a file; indent for readability, sort_keys for stable comparison"),
       ("json.dumps(obj)", "serialises to a string for logging, transmission or storage")]
for i, (f, b) in enumerate(fns):
    y = 1.50 + i * 0.62
    card(s, 0.41, y, 6.05, 0.54, GREY1, alpha=100)
    txt(s, f, 0.62, y, 2.3, 0.54, MONO, 11, PURPLE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, b, 3.00, y, 3.4, 0.54, HNL, 10.5, NAVY, anchor=MSO_ANCHOR.MIDDLE)
banner(s, "load deserialises, dump serialises;", "s denotes a string.",
       x=0.41, y=4.10, w=6.05, h=0.46, fill=NAVY2, size=12)
card(s, 6.83, 1.50, 6.09, 1.50, LILAC)
txt(s, "NaN is not valid JSON", 7.10, 1.62, 5.6, 0.30, HN, 13.5, PURPLE, bold=True)
code(s, 'json.dumps({"v": float("nan")})   # {"v": NaN}\n# accepted by Python, rejected by conforming parsers\n# missing values are transmitted as null', 7.10, 1.96, 5.55, 0.92, 9.5)
card(s, 6.83, 3.15, 6.09, 1.50, GREY1, alpha=100)
txt(s, "Two accessors, two failure modes", 7.10, 3.27, 5.6, 0.30, HN, 13.5, TEAL_D, bold=True)
code(s, 'doc["inspection"]["rating"]   # KeyError: fails at once\ndoc.get("owner")              # None: fails later, or never\n# prefer the explicit failure unless absence is expected', 7.10, 3.61, 5.55, 0.92, 9.5)
card(s, 0.41, 4.80, 12.5, 1.20, GREY1, alpha=100)
txt(s, "Recommended practice", 0.70, 4.92, 4, 0.30, HN, 13, NAVY, bold=True)
rich(s, ["Parse, then verify the structure, and only then analyse. A None originating from an absent key is indistinguishable from one originating from an explicit null, and the analysis cannot separate the two cases."],
     0.70, 5.24, 11.9, 0.72, size=12)
d.notes(s, "The two right-hand cards are exercise 2 of Lab 3.1. The habit at the bottom is the sentence to "
           "repeat: parse, check, analyse.")

# ===================================================================== 13
s = d.slide("From hierarchy to table: json_normalize")
sub(s, "record_path designates the array that becomes rows; meta, the fields propagated to every row")
code(s, """{
  "datetime": "2026-10-02T13:05:41",
  "data": [
    {"id": 1, "name": "001 - Estación 1",
     "dock": {"total": 24, "bikes": 9}},
    {"id": 2, "name": "002 - Estación 2",
     "dock": {"total": 18, "bikes": 3}},
    ...
  ]
}""", 0.41, 1.50, 5.30, 3.20, 10.5)
arrow(s, 5.85, 2.90, w=0.30, h=0.40, color=PURPLE)
code(s, """pd.json_normalize(
    feed,
    record_path="data",      # rows
    meta=["datetime"],       # provenance
)""", 6.35, 1.50, 6.57, 1.35, 10.5)
table(s, [["id", "name", "dock.total", "dock.bikes", "datetime"],
          ["1", "001 - Estación 1", "24", "9", "2026-10-02T13:05:41"],
          ["2", "002 - Estación 2", "18", "3", "2026-10-02T13:05:41"],
          ["17", "017 - Estación 17", "NaN", "NaN", "2026-10-02T13:05:41"]],
      6.35, 3.05, 6.57, [0.55, 1.95, 1.05, 1.05, 1.97], rowh=0.40, size=9.5, mono_cols=(0, 1, 2, 3, 4), mono_size=9)
pts = [("Dotted column names", "Nested objects become dock.total and dock.bikes; nested arrays may be expanded to one row per element."),
       ("meta preserves provenance", "The snapshot time resides at the root; without meta it is discarded and the counts lose their temporal reference."),
       ("Silent omission", "Station 17 lacks its dock object: two NaN values result, without warning, and any mean is computed over 39 stations.")]
for i, (t, b) in enumerate(pts):
    x = 0.41 + i * 4.22
    card(s, x, 4.95, 4.05, 1.20, LILAC if i == 2 else GREY1, alpha=40 if i == 2 else 100)
    txt(s, t, x + 0.22, 5.04, 3.65, 0.30, HN, 12, PURPLE if i == 2 else NAVY, bold=True)
    rich(s, [b], x + 0.22, 5.35, 3.65, 0.80, size=10.5)
banner(s, "json_normalize behaves as specified:", "the absence of an object is not, for the function, an error condition.",
       x=0.41, y=6.32, w=12.5, h=0.48, fill=NAVY2, size=12.5)
d.notes(s, "The operation students will use a hundred times and the previous version did not teach. "
           "Exercises 3 and 4 of Lab 3.1. The third card sets up the schema: the silent NaN is not a "
           "bug of pandas, it is the absence of a contract.")

# ===================================================================== 14
s = d.slide("JSON Schema as a contract")
sub(s, "A valid document may omit a field or contain a wrongly typed value; a schema declares the required structure")
code(s, """station_schema = {
  "type": "object",
  "required": ["id", "name", "dock"],
  "properties": {
    "id":   {"type": "integer"},
    "name": {"type": "string"},
    "dock": {
      "type": "object",
      "required": ["total_bases", "dock_bikes", "free_bases"],
      "properties": {
        "dock_bikes": {"type": "integer", "minimum": 0}
      }
    }
  }
}
validate(instance=station, schema=station_schema)""", 0.41, 1.50, 6.60, 4.10, 10)
pts = [("Early detection", "Missing fields and incorrect types are rejected before entering the table, with a message identifying them."),
       ("Protection of the pipeline", "Should a service alter its responses, validation fails explicitly rather than the analysis failing silently."),
       ("Proportionate requirements", "A missing measurement may be legitimate: the AEMET schema of Lab 3.2 requires the date and the station, not the temperature.")]
for i, (t, b) in enumerate(pts):
    y = 1.50 + i * 1.38
    card(s, 7.30, y, 5.62, 1.25, LILAC if i == 0 else GREY1, alpha=40 if i == 0 else 100)
    badge(s, i + 1, 7.52, y + 0.40, acc(i))
    txt(s, t, 8.12, y + 0.12, 4.65, 0.30, HN, 13, NAVY, bold=True)
    rich(s, [b], 8.12, y + 0.45, 4.65, 0.78, size=11)
banner(s, "Station 17, silently omitted on the previous slide, is explicitly rejected by this schema.", "It is written in exercise 5.",
       x=0.41, y=5.85, w=12.5, h=0.50, fill=NAVY2, size=12.5)
cite(s, "JSON Schema, draft 2020-12; the jsonschema package implements it in Python.")
d.notes(s, "The pay-off of the block. Left, the schema exactly as written in the solution; right, what it "
           "buys. The third card matters: a schema that requires everything rejects legitimate gaps and "
           "gets switched off within a week.")

# ===================================================================== 15
s = d.section("LAB 3.1", "JSON in practice", "Fifteen minutes, in pairs. Five exercises and one extension.")
lab1 = [("Repair", "three errors, one at a time"), ("Python and JSON", "NaN and the two accessors"),
        ("Bridges", "normalising an Overpass response"), ("Stations", "record_path and meta: provenance per row"),
        ("Schema", "rejecting station 17")]
for i, (t, b) in enumerate(lab1):
    x = 0.90 + (i % 3) * 4.15
    y = 4.85 + (i // 3) * 1.0
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(0.37), Inches(0.37))
    _fill(sh, TEAL if i < 3 else "9B7BFF"); _noline(sh)
    txt(s, str(i + 1), x, y, 0.37, 0.37, HN, 11, NAVY if i < 3 else WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, t, x + 0.50, y - 0.02, 3.4, 0.30, HN, 13, WHITE, bold=True)
    txt(s, b, x + 0.50, y + 0.28, 3.5, 0.45, HNL, 10, "9AA3B2")
txt(s, "Completion criterion: every check passes and exactly one station is rejected. Extension: JSON Lines.",
    0.90, 6.85, 11.8, 0.30, HNL, 10.5, "8E96AB", italic=True)
d.notes(s, "Predict before exercise 4: forty stations, how many bike counts? Circulate during exercise 5; "
           "the common error is requiring the counts at the top level instead of inside dock.")

# ===================================================================== 16
s = d.section("BLOCK 2", "Application programming interfaces",
              "Whereas a web page presents information to a reader, an API serves it in a form\nthat another program can consume. The service studied is AEMET OpenData.",
              ["REST", "HTTP", "status codes", "pagination", "api_key"])
d.notes(s, "Fourteen minutes, nine slides. The first three are concepts; from the status codes on, every "
           "slide is something Lab 3.2 does.")

# ===================================================================== 17
s = d.slide("What an API is")
sub(s, "An application programming interface is the means by which two pieces of software communicate")
rich(s, ["It is designed for programs rather than people. The datos.madrid.es portal offers a person access to municipal data; its API offers a program access to the same data, without a browser or manual interaction."],
     0.41, 1.50, 12.5, 0.85, size=14)
pts = [("It provides a service", "One system exposes data or operations, which other systems consume without human mediation."),
       ("It hides its implementation", "The provider may reorganise databases and servers freely, provided the published interface remains unchanged."),
       ("It constitutes a contract", "The published interface, comprising resources, parameters and response structures, is what the documentation describes and client code may rely upon.")]
for i, (t, b) in enumerate(pts):
    x = 0.41 + i * 4.22
    card(s, x, 2.55, 4.05, 2.35, LILAC if i == 2 else GREY1, alpha=40 if i == 2 else 100)
    badge(s, i + 1, x + 0.25, 2.75, acc(i))
    txt(s, t, x + 0.85, 2.78, 3.1, 0.40, HN, 14.5, NAVY, bold=True)
    rich(s, [b], x + 0.25, 3.35, 3.55, 1.45, size=12)
banner(s, "A contract binds both parties:", "the provider commits to a structure; the client, to observing its terms.",
       x=0.41, y=5.15, w=12.5, h=0.52, fill=NAVY2, size=13)
d.notes(s, "Kept from the previous version. The word to underline is contract: it explains why "
           "documentation comes first, why a schema is worth writing, and why a 429 is answered with patience.")

# ===================================================================== 18
s = d.slide("REST and HTTP in one slide")
sub(s, "REST is the architectural style adopted by most data APIs; HTTP is the protocol over which it operates")
card(s, 0.41, 1.50, 2.90, 2.10, LILAC)
txt(s, "CLIENT", 0.62, 1.62, 2.5, 0.30, HN, 12, PURPLE, bold=True)
rich(s, ["a script using the requests library"], 0.62, 1.95, 2.5, 0.9, size=11.5)
card(s, 9.62, 1.50, 3.30, 2.10, GREY1, alpha=100)
txt(s, "SERVER", 9.85, 1.62, 2.9, 0.30, HN, 12, TEAL_D, bold=True)
rich(s, ["the service and its data"], 9.85, 1.95, 2.9, 0.9, size=11.5)
arrow(s, 3.50, 1.80, w=5.95, h=0.30, color=PURPLE)
txt(s, "request: method, resource path, headers, parameters", 3.70, 1.78, 5.6, 0.34, HN, 11, WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
ar = s.shapes.add_shape(MSO_SHAPE.LEFT_ARROW, Inches(3.50), Inches(2.85), Inches(5.95), Inches(0.30)); _fill(ar, TEAL_D); _noline(ar)
txt(s, "response: status code, headers, a JSON representation", 3.90, 2.83, 5.4, 0.34, HN, 11, WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
rows = [["Method", "Semantics", "In data acquisition"],
        ["GET", "retrieve a representation of the resource", "the predominant operation"],
        ["POST", "submit data to create or to query", "Overpass receives its query by POST"],
        ["PUT, PATCH", "replace or modify a resource", "infrequent for a data consumer"],
        ["DELETE", "remove a resource", "not applicable with a read-only key"]]
table(s, rows, 0.41, 3.90, 6.60, [1.5, 2.9, 2.2], rowh=0.42, size=11, mono_cols=(0,), mono_size=10, bold_col=0)
rest = [("Resource", "each entity is identified by a URL: a station, a day, a dataset"),
        ("Representation", "what is transferred is a representation, usually JSON"),
        ("Statelessness", "each request carries all necessary information; the server retains no session state")]
for i, (t, b) in enumerate(rest):
    y = 3.90 + i * 0.72
    card(s, 7.30, y, 5.62, 0.62, GREY1 if i < 2 else LILAC, alpha=100 if i < 2 else 40)
    txt(s, t, 7.52, y + 0.06, 1.7, 0.28, HN, 12, NAVY, bold=True)
    rich(s, [b], 9.25, y + 0.07, 3.6, 0.5, size=10.5)
banner(s, "Statelessness explains why credentials accompany every request,", "and why paginated responses indicate the next page.",
       x=0.41, y=6.20, w=12.5, h=0.50, fill=NAVY2, size=12.5)
d.notes(s, "This slide replaces the empty verbs slide and the REST slide of the previous version. The "
           "banner links statelessness to two things students will meet in the lab: the key on every "
           "call, and the next link.")

# ===================================================================== 19
s = d.slide("The structure of a URL")
sub(s, "Each component is specified by the documentation and should be understood before any code is written")
code(s, "https://opendata.aemet.es/opendata/api/valores/climatologicos/diarios/datos/fechaini/2025-01-01T00:00:00UTC/fechafin/2025-12-31T23:59:59UTC/estacion/3195",
     0.41, 1.50, 12.5, 0.95, 10)
parts = [("https://", "scheme", "the protocol; HTTPS is mandatory when credentials are transmitted"),
         ("opendata.aemet.es", "host", "the server that receives the request"),
         ("/opendata/api/valores/climatologicos/diarios/datos", "path", "the resource: which data, and in which form"),
         ("/fechaini/.../fechafin/.../estacion/3195", "path parameters", "values embedded in the path itself, as in AEMET"),
         ("?api_key=... or a header", "query parameters and headers", "filters, formats and credentials, placed as the documentation specifies")]
for i, (piece, name, b) in enumerate(parts):
    y = 2.65 + i * 0.68
    card(s, 0.41, y, 12.5, 0.60, LILAC if i in (2, 3) else GREY1, alpha=40 if i in (2, 3) else 100)
    txt(s, piece, 0.62, y, 4.6, 0.60, MONO, 9.5, PURPLE if i in (2, 3) else NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, name, 5.35, y, 2.4, 0.60, HN, 12, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, b, 7.85, y, 4.9, 0.60, HNL, 11, NAVY, anchor=MSO_ANCHOR.MIDDLE)
banner(s, "Exercise 1 of Lab 3.2 constructs and verifies this URL from the documentation", "before any request is issued.",
       x=0.41, y=6.15, w=12.5, h=0.50, fill=NAVY2, size=12.5)
d.notes(s, "Kept from the previous version, with the real AEMET resource. The last row is the one that "
           "changes between services: AEMET wants the key in a header named api_key; others take it as a "
           "query parameter.")

# ===================================================================== 20
s = d.slide("Status codes and client behaviour")
sub(s, "The status code is the first element of a response to inspect; each warrants a specific response, and few justify a retry")
codes = [("200", "success: the body contains the resource", "parse, then validate", TEAL_D),
         ("401, 403", "authentication absent or refused", "verify the credentials; do not retry", "9AA3B2"),
         ("404", "resource not found", "an erroneous or outdated path; consult the documentation", "9AA3B2"),
         ("429", "rate limit exceeded", "wait and retry with increasing delay; honour Retry-After", PURPLE),
         ("500, 503", "server-side error", "retry later, subject to a maximum number of attempts", "9AA3B2")]
for i, (c, m, do, col) in enumerate(codes):
    y = 1.50 + i * 0.72
    card(s, 0.41, y, 7.30, 0.64, LILAC if c == "429" else GREY1, alpha=40 if c == "429" else 100)
    pill(s, c, 0.62, y + 0.15, w=1.05, color=col, size=10.5, h=0.34)
    txt(s, m, 1.85, y + 0.06, 2.6, 0.55, HN, 11.5, NAVY, bold=True, anchor=MSO_ANCHOR.MIDDLE, spacing=1.05)
    txt(s, do, 4.55, y + 0.06, 3.05, 0.55, HNL, 10.5, NAVY, anchor=MSO_ANCHOR.MIDDLE, spacing=1.05)
code(s, """def get_with_backoff(url, max_tries=5, base=1.0):
    for attempt in range(max_tries):
        r = requests.get(url, headers=H, timeout=15)
        if r.status_code == 200:
            return r.json()
        if r.status_code == 429:
            wait = float(r.headers.get("Retry-After",
                         base * 2 ** attempt))
            time.sleep(wait)
            continue
        r.raise_for_status()
    raise RuntimeError("gave up")""", 7.95, 1.50, 4.97, 3.60, 9.5)
banner(s, "Exponential backoff:", "delays of 1, 2, 4 and 8 seconds. Persistent retries after a 429 may result in the client being blocked.",
       x=0.41, y=5.30, w=12.5, h=0.52, fill=NAVY2, size=12.5)
txt(s, "A timeout should always be specified: without one a request may wait indefinitely, and a stalled notebook is indistinguishable from one that is working.",
    0.41, 6.00, 12.5, 0.45, HNL, 11.5, GREY_TXT, italic=True)
cite(s, "IETF RFC 9110, HTTP Semantics, section 15 (status codes) and 10.2.3 (Retry-After).")
d.notes(s, "The previous version listed the codes and put 429 in the exit ticket without teaching the "
           "reaction. The code on the right is what exercise 8 of Lab 3.2 asks for, against a simulated "
           "service that answers 429 twice.")

# ===================================================================== 21
s = d.slide("Pagination")
sub(s, "Most portals return paged results; stopping after the first page yields a well-formed but incomplete dataset")
code(s, """{
  "page": 1, "page_size": 25, "total": 63,
  "next": "https://datos.madrid.es/.../aforos.json?page=2",
  "@graph": [ {...}, {...}, ... 25 items ]
}""", 0.41, 1.50, 6.05, 1.60, 10)
code(s, """items, url = [], first_url
while url:
    page = get(url)
    items.extend(page["@graph"])
    url = page.get("next")      # None on the last page""", 0.41, 3.30, 6.05, 1.55, 10)
pts = [("Three pagination schemes", "a next link to be followed, page numbers incremented until exhaustion, or a cursor returned with each request; the documentation specifies which."),
       ("Two silent errors", "terminating after the first page, and retrieving a page twice when a cursor is reused; unique identifiers are counted on completion."),
       ("Courtesy between requests", "a brief pause between pages, and termination when next is null rather than at an assumed end.")]
for i, (t, b) in enumerate(pts):
    y = 1.50 + i * 1.18
    card(s, 6.83, y, 6.09, 1.06, LILAC if i == 1 else GREY1, alpha=40 if i == 1 else 100)
    badge(s, i + 1, 7.06, y + 0.30, acc(i))
    txt(s, t, 7.68, y + 0.08, 5.1, 0.30, HN, 13, NAVY, bold=True)
    rich(s, [b], 7.68, y + 0.40, 5.1, 0.65, size=10.5)
banner(s, "In session 2, one page of the annex yielded 42 apparently complete rows;", "here, one page yields 25: the same failure in another source.",
       x=0.41, y=5.15, w=12.5, h=0.56, fill=NAVY2, size=12)
d.notes(s, "New slide; the previous version had no pagination at all, and it is the first thing that "
           "goes wrong with any real portal. Exercise 7 of Lab 3.2 follows three cached pages to the end. "
           "The banner makes the link with the split table of session 2 explicit.")

# ===================================================================== 22
s = d.slide("Reading the documentation")
sub(s, "The documentation constitutes the contract; the request is defined from it before any code is written")
steps = [("Identify the resource", "Locate the endpoint that serves the required data at the required granularity, which is not necessarily the first listed."),
         ("Examine the parameters", "Required and optional parameters, their format (for example 2025-01-01T00:00:00UTC) and the placement of credentials."),
         ("Examine the response", "Its format, fields and status codes, and any documented peculiarity, such as the two-step response of AEMET."),
         ("Construct and test", "Issue a single request, compare the result with the documentation, and only then iterate.")]
for i, (t, b) in enumerate(steps):
    x = 0.41 + i * 3.16
    card(s, x, 1.50, 3.00, 3.20, LILAC if i == 2 else GREY1, alpha=40 if i == 2 else 100)
    badge(s, i + 1, x + 0.25, 1.70, acc(i))
    txt(s, t, x + 0.85, 1.72, 2.1, 0.60, HN, 14, NAVY, bold=True, spacing=1.05)
    rich(s, [b], x + 0.25, 2.45, 2.55, 2.1, size=11.5)
    if i < 3:
        arrow(s, x + 3.02, 3.0, w=0.11, h=0.20)
banner(s, "Required reading before the laboratory:", "the AEMET OpenData reference for daily climatologies and its legal notice on reuse.",
       x=0.41, y=5.00, w=12.5, h=0.52, fill=NAVY2, size=12.5)
txt(s, "Reading documentation is an assessed competence: exercise 1 of Lab 3.2 cannot be completed without it, and the cached responses provide no assistance there.",
    0.41, 5.70, 12.5, 0.45, HNL, 11.5, GREY_TXT, italic=True)
d.notes(s, "Kept from the previous version. Insist on the italic line: the cache saves the lab if the "
           "network fails, but it does not save a student who has not read the documentation.")

# ===================================================================== 23
s = d.slide("API keys and credential management")
sub(s, "A key identifies the client, meters its requests and may be revoked; it is to be treated as a password")
code(s, """# aemet_key.txt is listed in .gitignore
KEY = os.environ.get("AEMET_KEY") \\
      or open("aemet_key.txt").read().strip()
headers = {"api_key": KEY}""", 0.41, 1.50, 6.05, 1.60, 11)
rules = [("Excluded from source code", "Neither in scripts, notebooks nor shared files: notebooks circulate, and a key is equivalent to a password."),
         ("Excluded from repositories", "A published key is compromised and must be revoked; public repositories are scanned automatically for exposed credentials."),
         ("Held externally", "In an environment variable or a local file excluded by .gitignore, as the solutions folder is."),
         ("Placed as documented", "Header, query parameter or authentication field, according to the service; incorrect placement produces a 401.")]
for i, (t, b) in enumerate(rules):
    y = 1.50 + i * 1.02
    card(s, 6.83, y, 6.09, 0.92, LILAC if i == 1 else GREY1, alpha=40 if i == 1 else 100)
    badge(s, i + 1, 7.06, y + 0.23, acc(i))
    txt(s, t, 7.68, y + 0.08, 5.1, 0.30, HN, 13, NAVY, bold=True)
    rich(s, [b], 7.68, y + 0.40, 5.1, 0.50, size=10.5)
card(s, 0.41, 3.30, 6.05, 2.30, NAVY, alpha=100)
txt(s, "In the absence of a key", 0.70, 3.42, 5.6, 0.30, HN, 13, TEAL, bold=True)
rich(s, ["Lab 3.2 operates on the cached responses and reports this explicitly. The pipeline is unchanged; only its first stage is replayed. Spare keys are available for students whose confirmation has not arrived."],
     0.70, 3.76, 5.6, 1.7, size=11.5, color="CFD8DC")
banner(s, "Other mechanisms:", "expiring tokens and OAuth delegation are governed by the same principle. See appendix A.3.",
       x=0.41, y=5.85, w=12.5, h=0.50, fill=NAVY2, size=12.5)
d.notes(s, "The gitignore mention is the same mechanism that keeps the solutions out of the public "
           "repository; students have seen it. The dark card is the contingency plan for missing keys.")

# ===================================================================== 24
s = d.slide("AEMET answers in two steps")
sub(s, "A documented behaviour: the first response is an envelope whose datos field contains a second URL")
code(s, """# step 1: the envelope
GET /api/valores/climatologicos/diarios/datos/.../estacion/3195
{
  "descripcion": "exito",
  "estado": 200,
  "datos": "https://opendata.aemet.es/opendata/sh/5f0c2b7a",
  "metadatos": "https://opendata.aemet.es/opendata/sh/b3aa0f3a"
}""", 0.41, 1.50, 6.05, 2.35, 10)
code(s, """# step 2: the data, from the datos URL
GET https://opendata.aemet.es/opendata/sh/5f0c2b7a
[
  {"fecha": "2025-01-01", "indicativo": "3195",
   "nombre": "MADRID, RETIRO", "tmed": "2,8",
   "prec": "0,0", "tmin": "-2,0", "tmax": "7,6", ...},
  ... 365 records
]""", 0.41, 4.00, 6.05, 2.20, 10)
pts = [("It is documented", "Anticipating it from the documentation, rather than discovering it empirically, is the competence the exercise develops."),
       ("Both responses are retained", "The envelope and the data are stored as raw copies, since the datos URL expires and the envelope is its only record."),
       ("The metadata describe every field", "Units, codes and the meaning of Ip in prec: a data dictionary supplied by the provider itself.")]
for i, (t, b) in enumerate(pts):
    y = 1.50 + i * 1.28
    card(s, 6.83, y, 6.09, 1.16, LILAC if i == 0 else GREY1, alpha=40 if i == 0 else 100)
    badge(s, i + 1, 7.06, y + 0.35, acc(i))
    txt(s, t, 7.68, y + 0.10, 5.1, 0.30, HN, 13, NAVY, bold=True)
    rich(s, [b], 7.68, y + 0.42, 5.1, 0.72, size=11)
banner(s, "Exercises 2 and 3 of Lab 3.2.", "Prior reading of the documentation reduces them to a few minutes.",
       x=6.83, y=5.40, w=6.09, h=0.50, fill=NAVY2, size=12)
d.notes(s, "Kept from the previous version, now with the real shape of both responses. The third card "
           "is new and worth thirty seconds: the metadata URL is the provider's own data dictionary.")

# ===================================================================== 25
s = d.slide("String-encoded numerical values")
sub(s, "JSON carries no domain types; type conversion is a pipeline stage and a common source of undetected error")
code(s, '''{"fecha": "2025-02-19", "tmed": "9,4",  "prec": "25,1", "tmin": "5,1"}
{"fecha": "2025-02-20", "tmed": "10,2", "prec": "Ip",   "tmin": "6,0"}
{"fecha": "2025-02-07", "indicativo": "3195", "prec": "0,0"}      # no tmed at all''', 0.41, 1.50, 12.5, 1.30, 10.5)
traps = [("Decimal comma", "\"9,4\" is a string: to_numeric returns NaN unless the comma is first replaced by a point, as in session 1."),
         ("Named sentinel values", "\"Ip\" denotes an inappreciable amount, below 0.1 mm: neither a number nor a missing value. A flag column preserves it."),
         ("Absent keys", "Three days lack the tmed key. The schema admits them because the key is optional, and the gap remains a documented gap.")]
for i, (t, b) in enumerate(traps):
    x = 0.41 + i * 4.22
    card(s, x, 3.00, 4.05, 2.10, LILAC if i == 1 else GREY1, alpha=40 if i == 1 else 100)
    badge(s, i + 1, x + 0.25, 3.18, acc(i))
    txt(s, t, x + 0.85, 3.22, 3.0, 0.32, HN, 14, NAVY, bold=True)
    rich(s, [b], x + 0.25, 3.72, 3.55, 1.35, size=11.5)
code(s, '''daily["prec_trace"] = daily["prec"].eq("Ip")
daily["prec"] = pd.to_numeric(daily["prec"].replace("Ip", "0,0").str.replace(",", "."), errors="coerce")''',
     0.41, 5.30, 12.5, 0.75, 10)
banner(s, "Exercise 5 of Lab 3.2.", "Retiro, 2025: 529.6 mm; daily maximum 25.1 mm on 19 February; three days without temperature, retained as NaN.",
       x=0.41, y=6.25, w=12.5, h=0.50, fill=NAVY2, size=12)
d.notes(s, "New slide. The values are those of the cached response, so the numbers on the projector "
           "match the ones on the laptops. The flag column is the professional habit: a trace of rain "
           "converted to 0.0 without a flag is information destroyed.")

# ===================================================================== 26
s = d.section("LAB 3.2", "One year of Retiro observations", "Twenty-four minutes, in pairs. Eight exercises and one extension.")
lab2 = [("Request", "constructed from the documentation"), ("Step 1", "the envelope: the datos URL"),
        ("Step 2", "data and time-stamped raw copy"), ("Validate", "schema conformance"),
        ("Type", "commas, Ip, absent keys"), ("Parquet and record", "the provenance record"),
        ("Pagination", "follow next until null"), ("Backoff", "correct handling of a 429")]
for i, (t, b) in enumerate(lab2):
    x = 0.90 + (i % 4) * 3.10
    y = 4.85 + (i // 4) * 1.0
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(0.37), Inches(0.37))
    _fill(sh, TEAL if i < 6 else "9B7BFF"); _noline(sh)
    txt(s, str(i + 1), x, y, 0.37, 0.37, HN, 11, NAVY if i < 6 else WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, t, x + 0.50, y - 0.02, 2.55, 0.30, HN, 13, WHITE, bold=True)
    txt(s, b, x + 0.50, y + 0.28, 2.55, 0.45, HNL, 9.5, "9AA3B2")
txt(s, "Prediction before exercise 4: will the schema reject the three days without temperature? Completion criterion: the four artefacts on disk. Extension: a live Overpass query, one per student.",
    0.90, 6.75, 11.8, 0.45, HNL, 10.5, "8E96AB", italic=True)
d.notes(s, "Live mode for those with a key; cached mode for the rest, and the notebook says which. "
           "Circulate at exercise 1 (the URL is built, not copied) and exercise 5 (Ip). Exercise 8 is "
           "against a simulated service, so it works for everyone.")

# ===================================================================== 27
s = d.slide("Checkpoint before the break")
sub(s, "To be answered in the last cell of Lab 3.2")
cps = ["A pagination loop terminates after the first page and returns 25 well-formed records. Which two checks would have revealed the omission?",
       "A notebook containing an AEMET key is committed to a public repository. State, in order, the three corrective actions required.",
       "The typed series totals 529.6 mm, with trace precipitation flagged. How would the total change were Ip treated as missing rather than zero, and which treatment is more defensible?"]
for i, q in enumerate(cps):
    y = 1.55 + i * 1.50
    card(s, 0.41, y, 12.5, 1.32, LILAC if i % 2 == 0 else GREY1, alpha=40 if i % 2 == 0 else 100)
    badge(s, i + 1, 0.75, y + 0.44, acc(i))
    rich(s, [q], 1.45, y + 0.22, 11.0, 0.95, size=13.5, anchor=MSO_ANCHOR.MIDDLE)
banner(s, "Five-minute break.", "Lab 3.3 requires only the setup cell.",
       x=3.40, y=6.20, w=6.55, h=0.48, fill=NAVY2, size=12.5)
d.notes(s, "Expected: (1) compare the count with the total field, and check that next is null when the "
           "loop ends. (2) Revoke the key at AEMET, remove it from the history, request a new one; a commit "
           "that deletes the line does not unpublish it. (3) The same total, because Ip contributes below "
           "0.1 mm; the defensible choice is zero with the flag kept, and the flag is the point.")

# ===================================================================== 28
s = d.section("BLOCK 3", "Web scraping",
              "Any content visible on a page can in principle be extracted by a program.\nWhether it may lawfully be extracted is established before the first request.",
              ["robots.txt", "read_html", "BeautifulSoup", "evidence"])
d.notes(s, "Ten minutes, five slides. Rules first, technique second: the order of the slides is deliberate.")

# ===================================================================== 29
s = d.slide("The order of preference")
sub(s, "Web scraping is a last resort; three questions are answered, in order, before any selector is written")
qs = [("Is an API available?", "Portals that display a table frequently also serve it; the developer section or the network panel of the browser reveals it.", "use the API"),
      ("Is a bulk download offered?", "A CSV file, an archive or a catalogue entry: a single scripted download is more robust than many page requests.", "scripted download"),
      ("Is there an HTML table?", "Where the page contains a table element, read_html extracts it directly, as with the bulletin of session 2.", "read_html"),
      ("Only then: scraping", "Data outside tables, distributed across pages or revealed by interaction; any change to the page breaks the code.", "BeautifulSoup")]
for i, (q, b, verdict) in enumerate(qs):
    y = 1.50 + i * 1.12
    card(s, 0.41, y, 12.5, 1.00, LILAC if i == 3 else GREY1, alpha=40 if i == 3 else 100)
    badge(s, i + 1, 0.70, y + 0.28, PURPLE if i == 3 else TEAL_D)
    txt(s, q, 1.36, y + 0.10, 3.0, 0.34, HN, 14, NAVY, bold=True)
    rich(s, [b], 4.45, y + 0.10, 5.6, 0.85, size=11)
    pill(s, verdict, 10.30, y + 0.32, w=2.42, color=PURPLE if i == 3 else "9AA3B2", size=8.5)
banner(s, "A scraped page is the only route on which the provider has made no commitment;", "the rest of the block follows from this.",
       x=0.41, y=6.10, w=12.5, h=0.52, fill=NAVY2, size=12.5)
d.notes(s, "The four questions are the map of the session again, seen from the scraper's side. The "
           "banner is the concept of the block: no contract, hence rules on our side and evidence kept.")

# ===================================================================== 30
s = d.slide("The legal and ethical framework")
sub(s, "Web scraping is governed by constraints that are not technical, and these are verified before the first request")
rules = [("robots.txt", "Sites declare at their root which paths automated clients may access; urllib.robotparser interprets it, and a Disallow is observed.", "RFC 9309"),
         ("Terms of use", "A site may prohibit extraction irrespective of technical feasibility. Spanish public-sector information falls under Ley 37/2007 and each portal's licence, generally permissive and always explicit.", "Ley 37/2007"),
         ("Personal data", "Names, addresses, registration plates and images of persons require a lawful basis, irrespective of how they were obtained.", "GDPR"),
         ("Responsible access", "The client identifies itself in the User-Agent header, pauses between requests, observes Crawl-delay and ceases on a 429 or 403.", "rate-limited")]
for i, (t, b, tag) in enumerate(rules):
    x = 0.41 + (i % 2) * 6.42
    y = 1.50 + (i // 2) * 2.20
    card(s, x, y, 6.08, 2.00, LILAC if i == 2 else GREY1, alpha=40 if i == 2 else 100)
    badge(s, i + 1, x + 0.25, y + 0.22, acc(i))
    txt(s, t, x + 0.85, y + 0.24, 3.6, 0.36, HN, 15, NAVY, bold=True)
    pill(s, tag, x + 4.30, y + 0.28, w=1.55, color="9AA3B2", size=8.5)
    rich(s, [b], x + 0.25, y + 0.80, 5.55, 1.15, size=11.5)
banner(s, "Publication does not imply a right of reuse:", "the applicable licence is read before the data are used.",
       x=0.41, y=6.05, w=12.5, h=0.52, fill=NAVY2, size=12.5)
cite(s, "IETF RFC 9309, Robots Exclusion Protocol. Ley 37/2007 sobre reutilización de la información del sector público. Regulation (EU) 2016/679.")
d.notes(s, "Kept from the previous version and expanded. Exercise 1 of Lab 3.3 parses a robots.txt "
           "before anything is fetched. The third card is the one to say slowly: personal data are out "
           "regardless of how easy they are to reach.")

# ===================================================================== 31
s = d.slide("HTML structure and CSS selectors")
sub(s, "Where no table element exists, BeautifulSoup selects elements by tag, class, identifier and position")
code(s, """<div id="resumen" class="infobox">
  <p class="dato">
    <span class="etiqueta">Presas inventariadas</span>
    <span class="valor">1.226</span>
  </p>
  ...
</div>
<ul class="lista-comunidades">
  <li><a href="/wiki/Presas_de_Madrid">Comunidad de Madrid</a>
      <span class="conteo">(31)</span></li>
</ul>""", 0.41, 1.50, 6.05, 3.30, 9.5)
code(s, """soup = BeautifulSoup(html, "lxml")
for p in soup.select("div#resumen p.dato"):
    label = p.select_one("span.etiqueta").get_text(strip=True)
    value = p.select_one("span.valor").get_text(strip=True)

for li in soup.select("ul.lista-comunidades li"):
    a = li.select_one("a")
    name, href = a.get_text(strip=True), a["href"]""", 6.83, 1.50, 6.09, 2.35, 9.5)
rows = [["Selector", "Matches"],
        ["table", "every table element"], ["div#resumen", "the div whose id is resumen"],
        ["p.dato", "paragraphs with class dato"], ["div#resumen p.dato", "such paragraphs within that div"],
        ["li > a", "links that are direct children of a list item"], ["a[href]", "links bearing an href attribute"]]
table(s, rows, 6.83, 4.00, 6.09, [2.3, 3.79], rowh=0.30, size=9.5, mono_cols=(0,), mono_size=9, bold_col=0)
card(s, 0.41, 4.95, 6.05, 1.10, LILAC)
txt(s, "Identifying a selector", 0.66, 5.05, 5.6, 0.30, HN, 13, PURPLE, bold=True)
rich(s, ["The element inspector of the browser reveals the path of tags, identifiers and classes above a value. Identifiers and classes are preferable to positions, which change with any redesign."],
     0.66, 5.36, 5.6, 0.70, size=11)
banner(s, "Hyperlinks are data:", "they allow a scraper to traverse from an index page to each detail page. Exercise 5 retains them.",
       x=0.41, y=6.25, w=12.5, h=0.50, fill=NAVY2, size=12.5)
cite(s, "The HTML shown is taken from the saved page of Lab 3.3. Richardson, Beautiful Soup documentation.")
d.notes(s, "The technique slide. Left, the HTML the students will parse; right, the exact code of "
           "exercises 4 and 5, and the selector table. Thirty seconds on the lilac card: the browser's "
           "inspector is where selectors come from.")

# ===================================================================== 32
s = d.slide("Three types of web page")
sub(s, "The rendered page and the HTML returned to a request are not necessarily the same document")
kinds = [("Static tabular content", "The data reside in a table element; read_html returns them as a DataFrame in a single call.", "requests + read_html", TEAL_D),
         ("Static non-tabular content", "Lists, summary boxes and hyperlinks, present in the HTML but not in tabular form; selectors are required.", "requests + BeautifulSoup", PURPLE),
         ("Dynamically rendered content", "The HTML contains an empty container and a script; the table is built in the browser after loading and is invisible to a request.", "embedded JSON or a headless browser", "9AA3B2")]
for i, (t, b, tool, col) in enumerate(kinds):
    x = 0.41 + i * 4.22
    card(s, x, 1.50, 4.05, 3.40, LILAC if i == 1 else GREY1, alpha=40 if i == 1 else 100)
    badge(s, i + 1, x + 0.25, 1.70, col)
    txt(s, t, x + 0.85, 1.72, 3.1, 0.60, HN, 14.5, NAVY, bold=True, spacing=1.05)
    rich(s, [b], x + 0.25, 2.45, 3.55, 1.60, size=11.5)
    pill(s, tool, x + 0.25, 4.35, w=3.55, color=col, size=9)
code(s, '''<div id="app"></div>
<script>window.__DATA__ = {"dams": [{"name": "Presa de la Hoz", "capacity_hm3": 96.4}]};</script>
# the third type as received by a request: the data are frequently embedded as JSON in the script''',
     0.41, 5.10, 12.5, 0.95, 9.5)
banner(s, "Diagnostic:", "consult the page source rather than the inspector; content absent from the source is invisible to a request.",
       x=0.41, y=6.25, w=12.5, h=0.50, fill=NAVY2, size=12.5)
d.notes(s, "New slide; the previous version mentioned JavaScript pages in one line. Driving a browser "
           "with Playwright is a different course; extension A of Lab 3.3 takes the JSON out of the script, "
           "which solves a surprising share of real cases.")

# ===================================================================== 33
s = d.slide("Preserving the evidential record")
sub(s, "A scraped value is verifiable only through its source page, retained with its retrieval time and hash")
code(s, """r = requests.get(url, headers={"User-Agent": UA}, timeout=15)
r.raise_for_status()
html = r.text
raw = RAW / f"presas_{now:%Y%m%dT%H%M%SZ}.html"
raw.write_text(html, encoding="utf-8")
evidence = {"url": url,
            "fetched_at": now.isoformat(),
            "sha256": hashlib.sha256(html.encode()).hexdigest(),
            "raw_copy": raw.name}""", 0.41, 1.50, 6.60, 3.05, 10)
pts = [("The raw HTML", "the page as received, prior to parsing; should the site change, the analysis remains reproducible from the copy."),
       ("The retrieval time", "a page is a snapshot whose content varies over time, as with the feed timestamp of Lab 3.1."),
       ("The hash", "a SHA-256 digest of the bytes, attesting that the table derives from precisely that page and revealing any later change."),
       ("Attached to every row", "URL, time and hash become columns of the table, so that the evidence accompanies the data.")]
for i, (t, b) in enumerate(pts):
    y = 1.50 + i * 0.92
    card(s, 7.30, y, 5.62, 0.82, LILAC if i == 3 else GREY1, alpha=40 if i == 3 else 100)
    badge(s, i + 1, 7.52, y + 0.18, acc(i))
    txt(s, t, 8.12, y + 0.08, 4.65, 0.28, HN, 12.5, NAVY, bold=True)
    rich(s, [b], 8.12, y + 0.38, 4.65, 0.45, size=10)
banner(s, "The same pipeline applies:", "in web scraping the raw copy is the HTML document, and the provenance record includes its hash.",
       x=0.41, y=5.30, w=12.5, h=0.52, fill=NAVY2, size=12.5)
txt(s, "Exercise 6 of Lab 3.3 connects the three sessions: the scraped capacity of Presa de la Hoz coincides with the 96.4 hm3 reported in the bulletin of session 2.",
    0.41, 6.00, 12.5, 0.45, HNL, 11.5, GREY_TXT, italic=True)
d.notes(s, "New slide. The point is that scraping has the same six steps as an API; only the raw copy "
           "changes shape. The italic line is the sentence to end the block on.")

# ===================================================================== 34
s = d.section("LAB 3.3", "Spanish dams from a web page", "Eighteen minutes, in pairs. Six exercises and one extension.")
lab3 = [("Framework", "interpret robots.txt"), ("Responsible retrieval", "User-Agent, timeout, raw copy, hash"),
        ("The table", "read_html, footnotes, types"), ("Non-tabular content", "the summary box, by selector"),
        ("Lists and links", "regions, counts, hrefs"), ("Cross-validation", "Presa de la Hoz against session 2")]
for i, (t, b) in enumerate(lab3):
    x = 0.90 + (i % 3) * 4.15
    y = 4.85 + (i // 3) * 1.0
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(0.37), Inches(0.37))
    _fill(sh, TEAL if i < 3 else "9B7BFF"); _noline(sh)
    txt(s, str(i + 1), x, y, 0.37, 0.37, HN, 11, NAVY if i < 3 else WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, t, x + 0.50, y - 0.02, 3.4, 0.30, HN, 13, WHITE, bold=True)
    txt(s, b, x + 0.50, y + 0.28, 3.5, 0.45, HNL, 10, "9AA3B2")
txt(s, "The live page is requested first, once per pair; the saved copy is used otherwise. Completion criterion: the table carries URL, time and hash. Extension: dynamically rendered content.",
    0.90, 6.75, 11.8, 0.45, HNL, 10.5, "8E96AB", italic=True)
d.notes(s, "Circulate at exercise 4: the common error is selecting span.valor across the whole page "
           "instead of inside each p.dato. Exercise 6 is the emotional close of three sessions; ask "
           "someone to say the number aloud.")

# ===================================================================== 35
s = d.slide("The four routes revisited")
sub(s, "Two routes were practised in this session, each supported by the same six-stage pipeline")
rows = [["Route", "Reproducibility", "Typing", "Fragility", "Governing framework", "Practised in"],
        ["Manual download", "limited", "no", "portal reorganisation", "the licence", "session 1"],
        ["Database query", "high", "yes", "low", "access rights", "outside this module"],
        ["API request", "high, by script", "no: strings", "credentials, limits, pages", "the documented contract", "Lab 3.2"],
        ["Web scraping", "with the raw copy", "no: text", "any redesign", "robots.txt, terms, GDPR", "Lab 3.3"]]
fills = lambda i, j: (LILAC if i in (2, 3) else (GREY1 if i % 2 else WHITE))
table(s, rows, 0.41, 1.50, 12.5, [2.2, 2.2, 1.5, 2.3, 2.5, 1.8], rowh=0.66, size=11.5, bold_col=0, row_fills=fills, hot_col=5)
banner(s, "No route delivers typed data, and every route is governed by a framework external to the code.", "Both observations hold regardless of the source.",
       x=0.41, y=5.20, w=12.5, h=0.56, fill=NAVY2, size=12.5)
d.notes(s, "Same table as slide 7, closed. Two columns to point at: nothing arrives typed, and every "
           "route is governed by something that is not code.")

# ===================================================================== 36
s = d.slide("Synthesis")
sub(s, "Six statements to retain")
syn = ["A dataset that cannot be reacquired supports a result that cannot be verified; acquisition is scripted and the raw copy retained.",
       "JSON is hierarchical; json_normalize transforms it into rows, and meta preserves provenance on each of them.",
       "Validity does not imply correctness; schema validation converts a silent omission into an explicit rejection.",
       "The documentation constitutes the contract: requests derive from it, credentials remain outside the code, and rate limits are respected.",
       "Responses carry no domain types: decimal commas, named sentinels and absent keys make type conversion an explicit stage.",
       "Web scraping is a last resort, governed by non-technical constraints and made verifiable by the evidence retained with the data."]
for i, t in enumerate(syn):
    x = 0.41 + (i % 2) * 6.42
    y = 1.55 + (i // 2) * 1.62
    card(s, x, y, 6.08, 1.45, LILAC if i % 2 == 0 else GREY1, alpha=40 if i % 2 == 0 else 100)
    badge(s, i + 1, x + 0.28, y + 0.30, acc(i))
    txt(s, t, x + 0.92, y + 0.22, 5.0, 1.1, HN, 12.5, NAVY, bold=True, spacing=1.10)
d.notes(s, "Read slowly. If one has to be chosen, the first: it is the principle of the block and of the deliverable.")

# ===================================================================== 37
s = d.slide("Deliverable: due Friday 9 October")
sub(s, "The format card of session 1, extended with the programmatic acquisition of its dataset, as a single submission")
card(s, 0.41, 1.50, 7.75, 4.60, LILAC)
txt(s, "The submitted notebook shall", 0.72, 1.70, 5.0, 0.36, HN, 17, NAVY, bold=True)
items = ["acquire the dataset programmatically, through an API request or a scripted download;",
         "retain the raw response unmodified, with a date stamp;",
         "validate it against a JSON Schema, or justify why a schema is not applicable;",
         "produce a tidy, typed table exported to Parquet;",
         "include the provenance record: content, source, date, licence and principal caveat;",
         "and include the format card: model, structure, granularity, scope, temporality, units or reference system."]
for i, t in enumerate(items):
    y = 2.25 + i * 0.60
    dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.78), Inches(y + 0.09), Inches(0.16), Inches(0.16))
    _fill(dot, acc(i)); _noline(dot)
    txt(s, t, 1.15, y, 6.8, 0.55, HNL, 12.5, NAVY, spacing=1.05)
card(s, 8.52, 1.50, 4.40, 2.20, NAVY, alpha=100)
txt(s, "Selection of the dataset", 8.85, 1.72, 3.8, 0.38, HN, 18, WHITE, bold=True)
txt(s, "The dataset selected may form the basis of the capstone project and should be chosen with that continuity in mind. Assessed as pass or revise.",
    8.85, 2.22, 3.8, 1.35, HNL, 12.5, "CFD8DC", spacing=1.12)
card(s, 8.52, 3.95, 4.40, 2.15, GREY1, alpha=100)
txt(s, "Continuity with session 4", 8.85, 4.18, 3.8, 0.36, HN, 16, TEAL_D, bold=True)
txt(s, "Session 4 opens the data-quality block, applying descriptive statistics and a quality report to the dataset of each student.",
    8.85, 4.62, 3.8, 1.4, HNL, 12.5, NAVY, spacing=1.12)
d.notes(s, "The previous version asked for a mini-deliverable on the same day the format card was due, "
           "with almost the same content. Merged: one document, one date. Suggestions of open datasets are "
           "on Moodle.")

# ===================================================================== 38
s = d.section("THREE MINUTES BEFORE LEAVING", "Exit ticket", "Anonymous. Three short answers, read before next week.")
for i, q in enumerate(["One thing you learned today.",
                       "One thing that is still unclear.",
                       "A request returns status 429. What does it signify, and how should the client respond?"]):
    y = 4.75 + i * 0.75
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.90), Inches(y), Inches(0.36), Inches(0.36))
    _fill(sh, TEAL if i < 2 else "9B7BFF"); _noline(sh)
    txt(s, str(i + 1), 0.90, y, 0.36, 0.36, HN, 11, NAVY if i < 2 else WHITE, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, q, 1.50, y + 0.01, 10.8, 0.40, HN if i == 2 else HNL, 13.5, WHITE, bold=(i == 2), spacing=1.05)
d.notes(s, "Question 3 has a right answer: too many requests; wait, retry with a growing delay, honour "
           "Retry-After, give up after a limit. Pass the answers to 1 and 2 to the colleague teaching session 4.")

# ===================================================================== 39
s = d.slide("References")
sub(s, "The first three are the recommended readings")
refs = [("Kolter and Virtue, CMU 15-388", "Practical Data Science, lecture on data collection and scraping. datasciencecourse.org", True),
        ("Mitchell (2024)", "Web Scraping with Python, 3rd edition. O'Reilly", True),
        ("AEMET OpenData", "API reference and legal notice. opendata.aemet.es", True),
        ("IETF RFC 8259", "The JavaScript Object Notation (JSON) Data Interchange Format", False),
        ("IETF RFC 9110", "HTTP Semantics: methods, status codes, Retry-After", False),
        ("IETF RFC 9309", "Robots Exclusion Protocol", False),
        ("JSON Schema 2020-12", "json-schema.org; the jsonschema package for Python", False),
        ("Dogucu and Çetinkaya-Rundel (2021)", "Web scraping in the statistics and data science curriculum. Journal of Statistics and Data Science Education, 29(1)", False),
        ("Garijo and Calleja, UPM", "Course material on JSON and open data, on which the JSON block is based", False)]
for i, (a, b, rec) in enumerate(refs):
    y = 1.50 + i * 0.58
    if rec:
        bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.41), Inches(y), Inches(0.08), Inches(0.46))
        _fill(bar, PURPLE); _noline(bar)
    txt(s, a, 0.70, y + 0.03, 3.9, 0.34, HN, 12, NAVY if rec else GREY_TXT, bold=True)
    rich(s, [b], 4.75, y + 0.03, 8.15, 0.50, size=11.5, color=NAVY if rec else GREY_TXT)
d.notes(s, "The CMU lecture is the one whose framing opened the session.")

# ===================================================================== APPENDIX
s = d.section("APPENDIX", "Reference material", "Not projected; included in the handout and available as reserve material.")

s = d.slide("A.1. Consolidation exercise")
sub(s, "An optional closing activity for teams of four, applying the complete acquisition cycle")
hunt = [("Bridges within the bounding box", "Overpass; 47 in the cached response"),
        ("Wettest day of 2025 at Retiro", "AEMET; 19 February, 25.1 mm"),
        ("Stations with occupancy below 10 %", "the station feed; ratio of dock_bikes to total_bases"),
        ("Records in the paginated endpoint", "63, over three pages"),
        ("Dams in Madrid in the scraped table", "3"),
        ("Presas inventariadas, from the summary box", "1.226")]
for i, (q, a) in enumerate(hunt):
    x = 0.41 + (i % 2) * 6.42
    y = 1.50 + (i // 2) * 1.35
    card(s, x, y, 6.08, 1.20, LILAC if i % 2 == 0 else GREY1, alpha=40 if i % 2 == 0 else 100)
    badge(s, i + 1, x + 0.28, y + 0.36, acc(i))
    txt(s, q, x + 0.92, y + 0.18, 5.0, 0.36, HN, 13.5, NAVY, bold=True)
    txt(s, a, x + 0.92, y + 0.62, 5.0, 0.45, HNL, 11.5, GREY_TXT)
banner(s, "The first verified answer to each question scores one point;", "verification requires the source and the check applied to be stated.",
       x=0.41, y=5.70, w=12.5, h=0.52, fill=NAVY2, size=12.5)

s = d.slide("A.2. Structural variants of JSON")
sub(s, "Beyond the single document, feeds, exports and logs adopt other structures")
shapes = [("A single document", "A single object or array per file, read in full by json.load; suitable up to a few hundred megabytes.", "json.load"),
          ("JSON Lines", "One object per line (.jsonl, .ndjson), permitting streaming, appending and chunked reading; common in bulk exports and logs.", "pd.read_json(lines=True)"),
          ("Envelope and payload", "A descriptive envelope with the data nested within it or referenced by URL, as in the two-step response of AEMET.", "doc[\"data\"] or a second call"),
          ("GeoJSON", "A standardised JSON structure for geometries, expressing the object model of session 1 (RFC 7946).", "geopandas.read_file")]
for i, (t, b, tool) in enumerate(shapes):
    x = 0.41 + (i % 2) * 6.42
    y = 1.50 + (i // 2) * 2.20
    card(s, x, y, 6.08, 2.00, LILAC if i == 1 else GREY1, alpha=40 if i == 1 else 100)
    badge(s, i + 1, x + 0.28, y + 0.24, acc(i))
    txt(s, t, x + 0.92, y + 0.26, 4.9, 0.36, HN, 14.5, NAVY, bold=True)
    rich(s, [b], x + 0.28, y + 0.80, 5.55, 0.85, size=11.5)
    txt(s, tool, x + 0.28, y + 1.62, 5.5, 0.28, MONO, 9.5, PURPLE)

s = d.slide("A.3. Authentication mechanisms")
sub(s, "Three mechanisms in common use, subject to one principle: credentials remain outside the source code")
auth = [("API key", "A static string identifying the client, transmitted in a header or query parameter, rate-limited and revocable.", "AEMET, most open-data portals"),
        ("Bearer token", "A credential of limited validity, obtained by authentication and sent as Authorization: Bearer; renewed on expiry.", "enterprise APIs"),
        ("OAuth 2.0", "A delegation protocol by which a user grants an application scoped access to an account without disclosing a password.", "delegated access")]
for i, (t, b, ex) in enumerate(auth):
    x = 0.41 + i * 4.22
    card(s, x, 1.50, 4.05, 3.40, LILAC if i == 0 else GREY1, alpha=40 if i == 0 else 100)
    badge(s, i + 1, x + 0.25, 1.70, acc(i))
    txt(s, t, x + 0.85, 1.72, 3.0, 0.40, HN, 15, NAVY, bold=True)
    rich(s, [b], x + 0.25, 2.30, 3.55, 1.7, size=11.5)
    pill(s, ex, x + 0.25, 4.40, w=3.55, color="9AA3B2", size=9)
banner(s, "In open-data acquisition the API key predominates;", "the other mechanisms arise when the data belong to a user or an organisation.",
       x=0.41, y=5.15, w=12.5, h=0.52, fill=NAVY2, size=12.5)

s = d.slide("A.4. Reference summary")
sub(s, "The principal calls of the session, ordered by pipeline stage")
rows = [["Step", "Code", "Notes"],
        ["Request", 'requests.get(url, headers=H, params=P, timeout=15)', "timeout required; raise_for_status() thereafter"],
        ["Raw copy", 'Path(f"raw/{name}_{stamp}.json").write_text(r.text)', "prior to any parsing"],
        ["Parse", "r.json()  or  json.loads(text)", "verify the Content-Type header first"],
        ["Flatten", 'pd.json_normalize(doc, record_path="data", meta=["datetime"])', "dotted columns; meta for provenance"],
        ["Validate", "Draft202012Validator(schema).iter_errors(record)", "collect all errors, not only the first"],
        ["Type", 'pd.to_numeric(col.str.replace(",", "."), errors="coerce")', "count the resulting NaN values"],
        ["Pagination", "while url: page = get(url); url = page.get(\"next\")", "count unique identifiers on completion"],
        ["Backoff", "time.sleep(float(r.headers.get(\"Retry-After\", 2 ** attempt)))", "on 429, with a maximum number of attempts"],
        ["Robots", "RobotFileParser().can_fetch(UA, path)", "before the first request"],
        ["Selection", 'soup.select("div#id p.cls"), .select_one(), .get_text(strip=True)', "identifiers and classes rather than positions"],
        ["Evidence", "hashlib.sha256(html.encode()).hexdigest()", "stored as columns with url and fetched_at"]]
table(s, rows, 0.41, 1.50, 12.5, [1.5, 6.6, 4.4], rowh=0.42, size=10, mono_cols=(1,), mono_size=9, bold_col=0)

s = d.slide("A.5. The legal framework")
sub(s, "The instruments governing each route, and where they may be consulted")
rows = [["Instrument", "What it says", "Applies to"],
        ["Ley 37/2007 and RD 1495/2011", "Public-sector information is reusable by default, under each portal's licence and conditions", "Spanish public data: AEMET, datos.madrid.es, IGN"],
        ["Directive (EU) 2019/1024", "Open data and reuse of public-sector information; high-value datasets", "the European framework behind the Spanish law"],
        ["Regulation (EU) 2016/679, GDPR", "Personal data need a lawful basis regardless of how they were obtained", "any page or feed with names, plates, faces"],
        ["Terms of use and licences", "A private site may forbid extraction; a licence may require attribution or forbid commercial reuse", "every site; every dataset"],
        ["robots.txt, RFC 9309", "Paths accessible to automated clients; advisory in nature, but to be observed", "every site with one"],
        ["Copernicus and OSM licences", "Open with attribution (Copernicus); ODbL, share-alike (OpenStreetMap)", "the imagery of session 2; the Overpass response"]]
table(s, rows, 0.41, 1.50, 12.5, [3.1, 5.4, 4.0], rowh=0.62, size=10.5, bold_col=0)
banner(s, "This summary does not constitute legal advice;", "the applicable text is to be located, read and cited in the provenance record.",
       x=0.41, y=6.00, w=12.5, h=0.50, fill=NAVY2, size=12.5)

d.save(os.path.join(BASE, "Session3_Data_acquisition.pptx"))
print("slides:", len(d.prs.slides))
