import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Bills of materials from the inside: a CycloneDX 1.7 document with an ML-BOM and VEX, the SPDX 3 element graph, the
# 2026 minimum elements, and where SBOMs are required (ch17), or an AI bill of materials for a Bedrock application (bk).

LABELS = {
    "ch17_bom_inside": {
        "title": "Inside a bill of materials: CycloneDX with an ML-BOM and VEX, SPDX 3, and the 2026 minimum elements",
        "d_mode": "rules",
    },
    "bk_bom_inside": {
        "title": "An AI bill of materials for a Bedrock application: CycloneDX, SPDX 3, and the 2026 minimum elements",
        "d_mode": "aws",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 800, L["title"],
            "Four panels. Top left, the parts of a CycloneDX 1.7 document. Top right, the SPDX 3 graph of elements "
            "and relationships. Bottom left, the 17 data fields of the 2026 SBOM minimum elements and the gaps in the "
            "demo document. Bottom right, where SBOMs are required, or what an AI bill of materials for a Bedrock "
            "application lists.")
    # ---------- A: CycloneDX ----------
    p.rect(18, 52, 572, 360, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "CycloneDX 1.7 (ECMA-424, 2nd edition)", 15, INK, "bold", anchor="start")
    p.box(40, 96, 528, 40, "metadata: author, timestamp, tool, lifecycle phase build", step=1, kind="note",
          size=12.5, style="bold")
    p.box(40, 146, 156, 64, "library\njinja2 3.1.4\npkg:pypi/jinja2", step=2, kind="process", size=12,
          style="title")
    p.box(208, 146, 176, 64, "machine-learning-model\nmodelCard: task,\ndatasets, metrics", step=2, kind="process",
          size=12, style="title")
    p.box(408, 146, 160, 64, "data\ntype dataset\nhash, classification", step=2, kind="process", size=12,
          style="title")
    p.arrow([(384, 178), (408, 178)], None, INK, step=2, width=1.5)
    p.box(40, 222, 528, 36, "dependencies: app dependsOn jinja2, requests, model", step=2, kind="plain", size=12.5,
          style="bold")
    p.box(40, 270, 528, 48, "vulnerabilities (VEX): CVE-2024-56326 in jinja2\nnot_affected, code_not_reachable",
          step=3, kind="ok", size=12.5, style="title")
    p.text(40, 350, "The demo document validates against the CycloneDX 1.7 JSON", 12.5, INK, anchor="start", step=3)
    p.text(40, 368, "schema; the type ml-model instead of machine-learning-model fails.", 12.5, INK, anchor="start",
           step=3)
    p.badge(1, 560, 80, step=1, color=BLUE)
    p.badge(2, 26, 140, step=2, color=BLUE)
    p.badge(3, 26, 266, step=3, color=GREEN)

    # ---------- B: SPDX 3 ----------
    p.rect(608, 52, 554, 360, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "SPDX 3.0.1: elements joined by relationships", 15, INK, "bold", anchor="start")
    p.box(630, 100, 200, 40, "software_Package app", step=4, kind="process", size=12.5, style="bold")
    p.box(942, 100, 200, 40, "software_Package jinja2", step=4, kind="process", size=12.5, style="bold")
    p.arrow([(832, 120), (938, 120)], "dependsOn", BLUE, step=4, label_dy=-8)
    p.box(630, 196, 200, 40, "ai_AIPackage model", step=4, kind="process", size=12.5, style="bold")
    p.box(942, 196, 200, 40, "dataset_DatasetPackage", step=4, kind="process", size=12.5, style="bold")
    p.arrow([(832, 216), (938, 216)], "trainedOn", BLUE, step=4, label_dy=-8)
    p.box(786, 282, 200, 36, "license expression", step=4, kind="note", size=12.5, style="bold")
    p.arrow([(730, 238), (730, 300), (782, 300)], None, MUTED, step=4)
    p.arrow([(1042, 238), (1042, 300), (990, 300)], None, MUTED, step=4)
    p.text(886, 270, "hasDeclaredLicense (required)", 12, MUTED, step=4)
    p.text(630, 348, "JSON-LD with the SPDX 3.0.1 context; spdxId and type", 12.5, INK, anchor="start", step=4)
    p.text(630, 366, "alias @id and @type. SPDX 3.1 is a release candidate.", 12.5, INK, anchor="start", step=4)
    p.badge(4, 1132, 80, step=4, color=BLUE)

    # ---------- C: minimum elements ----------
    p.rect(18, 428, 572, 354, "#ffffff", INK, 2, rx=12)
    p.text(36, 456, "2026 SBOM minimum elements: 17 data fields", 15, INK, "bold", anchor="start")
    left = [("Author", 1), ("Author Signature", 0), ("Format Name, Version", 1), ("Generation Context", 1),
            ("Timestamp", 1), ("Tool Name, Version", 1), ("SBOM Version", 1)]
    right = [("Dependency Relationship", 1), ("Name, Version", 1), ("Producer", 2), ("Identifiers", 2),
             ("License", 2), ("Hash Algorithm, Value", 2)]
    for col, rows, x in ((0, left, 44), (1, right, 312)):
        p.text(x, 484, "SBOM metadata" if col == 0 else "Component data", 12.5, MUTED, "bold", anchor="start",
               step=5)
        for j, (t, ok) in enumerate(rows):
            y = 498 + j * 32
            kind = {1: "ok", 0: "danger", 2: "note"}[ok]
            p.box(x, y, 250, 26, t, step=5, kind=kind, size=12, style="bold")
    p.text(44, 744, "Red: missing everywhere. Yellow: missing for some components,", 12.5, INK, anchor="start",
           step=5)
    p.text(44, 762, "which the guidance says to mark as unknown, not leave out.", 12.5, INK, anchor="start", step=5)
    p.badge(5, 560, 456, step=5, color=ORANGE)

    # ---------- D ----------
    p.rect(608, 428, 554, 354, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "rules":
        p.text(626, 456, "Where SBOMs are required, December 2026", 15, INK, "bold", anchor="start")
        tl = [("Jul 2021", "NTIA minimum elements"), ("Jan 2026", "OMB M-26-05: SBOM by contract, on request"),
              ("Jul 2026", "2026 minimum elements: CISA, NSA, FBI, 15 partners"),
              ("Dec 2027", "EU CRA: SBOM of at least top-level dependencies")]
        p.poly([(660, 488), (660, 704)], "none", INK, 2.5, step=6)
        for j, (d, t) in enumerate(tl):
            y = 494 + j * 66
            col = RED if j == 3 else BLUE
            p.circle(660, y, 7, col, col, 2, step=6)
            p.text(678, y + 5, d, 12.5, col, "bold", anchor="start", step=6)
            p.text(760, y + 5, t, 12.5, INK, anchor="start", step=6)
        p.text(630, 744, "The 2021 executive order never required an SBOM for every", 12.5, MUTED, anchor="start",
               step=6)
        p.text(630, 762, "federal purchase; agencies decide case by case.", 12.5, MUTED, anchor="start", step=6)
        p.badge(6, 1132, 456, step=6, color=RED)
    else:
        p.text(626, 456, "What the AIBOM of a Bedrock application lists", 15, INK, "bold", anchor="start")
        rows = [("cloud", "Model: GetFoundationModel gives provider, model ID,", "and lifecycle status, ACTIVE or LEGACY"),
                ("database", "Knowledge base data: S3 source and a hash", "manifest of the files it syncs"),
                ("shield", "Guardrail and prompt versions the app pins,", "recorded as configuration"),
                ("gear", "Lambda libraries: Amazon Inspector exports", "CycloneDX 1.4 or SPDX 2.3")]
        for j, (ic, a, b) in enumerate(rows):
            y = 498 + j * 66
            p.icon(ic, 652, y + 10, 38, None, None, step=6)
            p.text(684, y + 4, a, 12.5, INK, anchor="start", step=6)
            p.text(684, y + 22, b, 12.5, INK, anchor="start", step=6)
        p.text(630, 762, "A LEGACY status in the AIBOM is a dated migration task.", 12.5, RED, "bold", anchor="start",
               step=6)
        p.badge(6, 1132, 456, step=6, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")
