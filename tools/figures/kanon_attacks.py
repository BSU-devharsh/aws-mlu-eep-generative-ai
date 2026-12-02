import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# k-anonymity and its attacks: homogeneity, background knowledge, similarity, and composition; what l-diversity and
# t-closeness measure; and what none of them stops (ch17) or what to check before a table reaches Bedrock (bk).

LABELS = {
    "ch17_kanon_attacks": {
        "title": "A 3-anonymous release and four attacks: what k, l-diversity, and t-closeness stop, and what they miss",
        "d_mode": "limits",
    },
    "bk_kanon_attacks": {
        "title": "Before a table reaches Bedrock: k-anonymity, four attacks, l-diversity, and t-closeness",
        "d_mode": "bedrock",
    },
}
ROWS = [("130** 20-29", "3", "1", "0.67", "diabetes, diabetes, diabetes", True),
        ("130** 30-39", "3", "2", "0.67", "flu, flu, asthma", False),
        ("148** 40-49", "3", "3", "0.75", "gastric ulcer, gastritis, stomach cancer", False),
        ("148** 50-59", "3", "3", "0.25", "heart disease, flu, diabetes", False)]


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, a hospital release generalized to a 3-digit ZIP prefix and an age decade, with four "
            "groups of three, scored by k, l, and t. Top right, four attacks that still learn a diagnosis. Bottom "
            "left, what k-anonymity, l-diversity, and t-closeness each measure. Bottom right, what none of them stops, "
            "or what to check before a table reaches Bedrock.")
    # ---------- A: the release ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "The release: ZIP to 3 digits, age to decade", 15, INK, "bold", anchor="start")
    for x, h in ((40, "group"), (158, "k"), (190, "l"), (222, "t"), (262, "diagnoses")):
        p.text(x, 116, h, 12.5, MUTED, "bold", anchor="start", step=1)
    for j, (g, k, l, t, dx, bad) in enumerate(ROWS):
        y = 132 + j * 44
        p.rect(30, y, 548, 34, "#fdecea" if bad else "#ffffff", RED if bad else "#c3cad3", 1.2, rx=6, step=1)
        for x, v in ((40, g), (158, k), (190, l), (222, t), (262, dx)):
            p.text(x, y + 22, v, 12.5, INK, "bold" if x == 40 else "normal", anchor="start", step=1)
    p.text(40, 334, "Every group hides a person among 3 records, so k = 3.", 12.5, INK, anchor="start", step=1)
    p.text(40, 352, "k counts records; it says nothing about what they share.", 12.5, INK, anchor="start", step=1)
    p.text(40, 384, "l: distinct diagnoses in the group. t: distance between the", 12.5, MUTED, anchor="start", step=1)
    p.text(40, 402, "group's disease categories and the whole table's.", 12.5, MUTED, anchor="start", step=1)
    p.badge(1, 562, 80, step=1, color=BLUE)

    # ---------- B: attacks ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "Four attacks by someone with a voter list", 15, INK, "bold", anchor="start")
    rows = [("eye", "Homogeneity: Bob, 27, ZIP 13068, falls in the first", "group; all three say diabetes: P(diabetes) = 1.00"),
            ("search", "Background knowledge: Carl's group gives P(flu) = 0.67;", "he never had asthma, so P(flu) = 1.00"),
            ("warning", "Similarity: Dana's group lists three different", "diagnoses, all of the stomach: P(stomach) = 1.00"),
            ("database", "Composition: Erin is 3-diverse in hospital A and in", "hospital B, but only heart disease is in both")]
    for j, (ic, a, b) in enumerate(rows):
        y = 112 + j * 74
        p.icon(ic, 660, y + 12, 36, None, None, step=2 + j)
        p.text(692, y + 6, a, 12.5, INK, anchor="start", step=2 + j)
        p.text(692, y + 24, b, 12.5, INK, anchor="start", step=2 + j)
        p.badge(2 + j, 628, y + 12, step=2 + j, color=RED)

    # ---------- C: what each measure stops ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "What each measure checks", 15, INK, "bold", anchor="start")
    p.box(40, 500, 528, 58, "k-anonymity: every group has at least k records\nstops a unique record, not an inference",
          step=6, kind="process", size=12.5)
    p.box(40, 572, 528, 58, "l-diversity: at least l distinct values, or entropy at least log l\nstops homogeneity; "
          "background knowledge still removes values", step=6, kind="process", size=12.5)
    p.box(40, 644, 528, 58, "t-closeness: each group within t of the whole table\nstops skew and similarity; "
          "detail falls as t falls", step=6, kind="process", size=12.5)
    p.text(40, 740, "Removing age entirely lowers t to 0.33 and raises k to 6,", 12.5, INK, anchor="start", step=6)
    p.text(40, 758, "and the release can no longer answer any question about age.", 12.5, INK, anchor="start", step=6)
    p.badge(6, 562, 476, step=6, color=BLUE)

    # ---------- D ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "limits":
        p.text(626, 476, "What none of them stops", 15, INK, "bold", anchor="start")
        rows = [("group", "Releases compose: two tables that are each safe", "can be intersected, as Erin's case shows"),
                ("idcard", "Background knowledge cannot be listed in advance,", "so no syntactic rule bounds what it removes"),
                ("shield", "Differential privacy bounds what any one record", "changes, whatever the attacker already knows"),
                ("checklist", "EDPB Guidelines 02/2026 test for no record isolation,", "no linkage, and no inference")]
        foot = "A table can be k-anonymous and still not anonymous."
    else:
        p.text(626, 476, "Before a table reaches Bedrock", 15, INK, "bold", anchor="start")
        rows = [("checklist", "Score k, l, and t on every table before it goes to S3", "for a knowledge base, a tuning job, or an eval set"),
                ("robot", "A model's world knowledge is background knowledge:", "never ask it to guess who a record belongs to"),
                ("database", "Every upload composes with the ones before it,", "so check a new release against the old ones"),
                ("shield", "For counts and trends, release aggregates with", "differential privacy instead of rows")]
        foot = "Guardrails redact names; they do not make a table anonymous."
    for j, (ic, a, b) in enumerate(rows):
        y = 500 + j * 66
        p.icon(ic, 660, y + 10, 36, None, None, step=7)
        p.text(692, y + 4, a, 12.5, INK, anchor="start", step=7)
        p.text(692, y + 22, b, 12.5, INK, anchor="start", step=7)
    p.text(630, 790, foot, 12.5, GREEN, "bold", anchor="start", step=7)
    p.badge(7, 1132, 476, step=7, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")
