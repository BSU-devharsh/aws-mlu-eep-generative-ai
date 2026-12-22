import os
"""STIX 2.1 and TAXII 2.1 from the inside: a bundle as a graph, the parts of an indicator, paging through a TAXII
collection, and TLP 2.0 with who shares through AIS (ch14), or extracting STIX from reports with Bedrock (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch14_stix_inside": {
        "title": "Inside STIX 2.1 and TAXII 2.1: a bundle as a graph, an indicator, paging, and TLP",
        "d_mode": "tlp",
    },
    "bk_stix_inside": {
        "title": "STIX 2.1 and TAXII 2.1 around Bedrock: a bundle, an indicator, paging, and checked extraction",
        "d_mode": "bedrock",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 820, L["title"],
            "Four panels. Top left, a STIX 2.1 bundle drawn as a graph of objects and relationships. Top right, the "
            "properties of an indicator and the deterministic identifier of an observable. Bottom left, a TAXII 2.1 "
            "client paging through a collection. Bottom right, the TLP 2.0 labels and who shares through AIS, or a "
            "checked pipeline that extracts STIX from threat reports with Amazon Bedrock.")
    # ---------- A: bundle as a graph ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "A STIX 2.1 bundle is a graph", 15, INK, "bold", anchor="start")
    p.box(40, 104, 160, 46, "indicator\nhash OR domain", step=1, kind="note", size=12.5, style="title")
    p.box(390, 104, 176, 46, "malware\nransomware family", step=1, kind="danger", size=12.5, style="title")
    p.arrow([(202, 127), (386, 127)], "indicates", BLUE, step=1, label_dy=-8)
    p.box(390, 210, 176, 46, "attack-pattern\nT1486", step=2, kind="process", size=12.5, style="title")
    p.arrow([(478, 152), (478, 206)], None, BLUE, step=2)
    p.text(488, 184, "uses", 12.5, BLUE, "bold", anchor="start", step=2)
    p.box(40, 210, 160, 46, "sighting\ncount 3", step=3, kind="ok", size=12.5, style="title")
    p.arrow([(120, 206), (120, 154)], None, GREEN, step=3)
    p.text(130, 184, "sighting_of_ref", 12.5, GREEN, "bold", anchor="start", step=3)
    p.box(40, 300, 160, 46, "file\nSHA-256 hash", step=4, kind="plain", size=12.5, style="title")
    p.box(214, 300, 160, 46, "domain-name\nupdate-check.example", step=4, kind="plain", size=12.5, style="title")
    p.box(390, 300, 176, 46, "identity\nCSIRT, the author", step=4, kind="plain", size=12.5, style="title")
    p.text(40, 380, "Every object carries created_by_ref to the identity and the", 12.5, INK, anchor="start", step=4)
    p.text(40, 398, "TLP:GREEN marking; observables name concrete values.", 12.5, INK, anchor="start", step=4)
    p.badge(1, 26, 104, step=1, color=BLUE)
    p.badge(2, 560, 184, step=2, color=BLUE)
    p.badge(3, 26, 206, step=3, color=GREEN)
    p.badge(4, 26, 296, step=4, color=BLUE)

    # ---------- B: indicator anatomy ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "What an indicator must carry", 15, INK, "bold", anchor="start")
    req = ["type, spec_version 2.1", "id: indicator--UUID", "created, modified (UTC)", "pattern, pattern_type stix",
           "valid_from"]
    for j, r in enumerate(req):
        p.box(630, 98 + j * 38, 250, 30, r, step=5, kind="ok", size=12.5, style="bold")
    p.text(900, 110, "Pattern language", 12.5, MUTED, "bold", anchor="start", step=5)
    p.text(900, 132, "[file:hashes.'SHA-256' = ...]", 12.5, INK, anchor="start", step=5)
    p.text(900, 152, "OR", 12.5, INK, anchor="start", step=5)
    p.text(900, 172, "[domain-name:value = ...]", 12.5, INK, anchor="start", step=5)
    p.text(900, 214, "Observable ids", 12.5, MUTED, "bold", anchor="start", step=5)
    p.text(900, 236, "UUIDv5 over the canonical", 12.5, INK, anchor="start", step=5)
    p.text(900, 254, "JSON of the contributing", 12.5, INK, anchor="start", step=5)
    p.text(900, 272, "properties, so every", 12.5, INK, anchor="start", step=5)
    p.text(900, 290, "producer gets the same id", 12.5, INK, anchor="start", step=5)
    p.text(630, 316, "The demo checks these rules and refs inside the bundle;", 12.5, INK, anchor="start", step=5)
    p.text(630, 334, "a copy missing valid_from, with a dangling target_ref, or", 12.5, INK, anchor="start", step=5)
    p.text(630, 352, "modified before created fails.", 12.5, INK, anchor="start", step=5)
    p.badge(5, 1132, 80, step=5, color=BLUE)

    # ---------- C: TAXII paging ----------
    p.rect(18, 448, 572, 354, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "TAXII 2.1: pull a collection page by page", 15, INK, "bold", anchor="start")
    p.icon("laptop", 82, 548, 56, "Client", None, step=6)
    p.icon("server", 528, 548, 56, "TAXII server", None, step=6)
    p.arrow([(118, 512), (444, 512)], "GET objects, Accept taxii+json 2.1", BLUE, step=6, label_dy=-8)
    p.arrow([(444, 552), (118, 552)], "4 objects, more true, Date-Added-Last", GREEN, step=6, dash=True, label_dy=-8)
    p.arrow([(118, 592), (444, 592)], "GET again with added_after", BLUE, step=7, label_dy=-8)
    p.arrow([(444, 632), (118, 632)], "last 2 objects, more false", GREEN, step=7, dash=True, label_dy=-8)
    p.box(40, 690, 528, 34, "Accept application/json: 406 Not Acceptable", step=7, kind="danger", size=12.5,
          style="bold")
    p.text(40, 752, "Discovery at /taxii2/ lists API roots; each root holds", 12.5, INK, anchor="start", step=7)
    p.text(40, 770, "collections that a client may read, write, or both.", 12.5, INK, anchor="start", step=7)
    p.badge(6, 40, 512, step=6, color=BLUE, pin=True)
    p.badge(7, 40, 592, step=7, color=BLUE, pin=True)

    # ---------- D ----------
    p.rect(608, 448, 554, 354, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "tlp":
        p.text(626, 476, "TLP 2.0 labels and who may receive the data", 15, INK, "bold", anchor="start")
        tlp = [("TLP:RED", "the individual recipients only", "danger"), ("TLP:AMBER+STRICT", "the recipient organization only",
               "note"), ("TLP:AMBER", "the organization and its clients", "note"),
               ("TLP:GREEN", "the wider community", "ok"), ("TLP:CLEAR", "anyone", "plain")]
        for j, (a, b, k) in enumerate(tlp):
            y = 496 + j * 42
            p.box(630, y, 190, 32, a, step=8, kind=k, size=12.5, style="bold")
            p.text(836, y + 21, b, 12.5, INK, anchor="start", step=8)
        p.text(630, 732, "STIX 2.1 predefines the TLP 1.0 markings; TLP 2.0 labels", 12.5, INK, anchor="start", step=8)
        p.text(630, 750, "travel in an extension. CISA's AIS shares through STIX 2.1", 12.5, INK, anchor="start",
               step=8)
        p.text(630, 768, "and TAXII 2.1, under a law renewed in short extensions.", 12.5, INK, anchor="start", step=8)
        p.badge(8, 1132, 476, step=8, color=RED)
    else:
        p.text(626, 476, "Extracting STIX from reports with Bedrock", 15, INK, "bold", anchor="start")
        rows = [("document", "Report text is untrusted input; it may carry", "instructions meant for the model"),
                ("cloud", "Converse with a JSON schema returns candidate", "indicators in a fixed shape"),
                ("checklist", "Code keeps a value only if it appears in the", "report and parses as a hash or domain"),
                ("user", "An analyst approves; code adds ids, TLP, and", "created_by_ref, then publishes to TAXII")]
        for j, (ic, a, b) in enumerate(rows):
            y = 498 + j * 64
            p.icon(ic, 652, y + 10, 36, None, None, step=8)
            p.text(684, y + 4, a, 12.5, INK, anchor="start", step=8)
            p.text(684, y + 22, b, 12.5, INK, anchor="start", step=8)
        p.text(630, 770, "A schema fixes the shape, not the truth.", 12.5, RED, "bold", anchor="start", step=8)
        p.badge(8, 1132, 476, step=8, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")
