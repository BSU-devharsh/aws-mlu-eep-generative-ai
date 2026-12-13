import os
"""Tag, encrypt, archive, or delete: what each does to exposure, how long deleted data lingers in other copies, and
where a lawful order can compel decryption. One figure for each book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch18_minimize_options": "Tag, encrypt, archive, or delete: what each does to exposure, and what still remains",
    "bk_minimize_options": "Tag, encrypt, archive, or delete the data around a Bedrock application",
}
CARDS = [
    (1, MUTED, "document", "Tag", ["Labels the record with its owner,", "purpose, and delete-by date"],
     ["exists: yes, every copy", "readable: unchanged"], "Makes the other three enforceable"),
    (2, BLUE, "lock", "Encrypt", ["Keys decide who can read;", "destroying the key is a", "crypto-shred of every copy under it"],
     ["exists: yes", "readable: by key holders"], "Stops thieves, not the key holder"),
    (3, ORANGE, "rack", "Archive", ["Moves the record to restricted", "cold storage with fewer readers"],
     ["exists: yes, still personal data", "readable: by the archive role"], "Still in scope for requests and holds"),
    (4, GREEN, "trash", "Delete", ["Removes the record from live", "systems; other copies age out", "on their own schedules"],
     ["exists: in backups, logs, vendors", "readable: until each ages out"], "The only one that removes data"),
]
DESC = ("Six numbered parts. Four cards: Step 1, tagging labels a record with its owner, purpose, and delete-by date; "
        "every copy still exists and readability is unchanged, but it makes the other actions enforceable. Step 2, "
        "encryption lets keys decide who can read, and destroying the key crypto-shreds every copy under it; it stops "
        "thieves, not the key holder. Step 3, archiving moves the record to restricted cold storage with fewer readers; "
        "it is still personal data and still in scope for requests and legal holds. Step 4, deletion removes the "
        "record from live systems, while other copies age out on their own schedules; it is the only action that "
        "removes data. Step 5, a timeline after deletion on day 0: live copies are gone that day, a vendor copy "
        "lasts to day 30, backups to day 35 and kept beyond use meanwhile, and logs to day 90, so exposure falls in "
        "steps rather than to zero at once. Step 6, compelled decryption depends on where you are: ")
DESC_T = ("in the United Kingdom a RIPA section 49 notice can require a key or plaintext, and refusing is an offence "
          "under section 53 with up to two years, or five in national security or child indecency cases; in the "
          "United States, state supreme courts split, New Jersey compelling passcodes in State v. Andrews in 2020 and "
          "Indiana refusing in Seo v. State in 2020, and the Supreme Court declined review in 2021.")


def draw(name):
    p = Fig(1180, 700, LABELS[name], DESC + DESC_T)
    w, gap, y = 274, 16, 52
    for k, (st, c, ic, title, does, state, note) in enumerate(CARDS):
        x = 18 + k * (w + gap)
        p.rect(x, y, w, 250, "#ffffff", c, 2.2, rx=12, step=st)
        p.rect(x, y, w, 8, c, c, 1, rx=4, step=st)
        p.icon(ic, x + 32, y + 42, 38, step=st)
        p.text(x + 60, y + 48, title, 16, c, "bold", anchor="start", step=st)
        p.badge(st, x + w - 22, y + 26, step=st, color=c)
        yy = y + 88
        for t in does:
            p.text(x + 14, yy, t, 13.5, INK, anchor="start", step=st)
            yy += 20
        yy = y + 166
        for t in state:
            lab, val = t.split(": ", 1)
            p.text(x + 14, yy, lab, 13, c, "bold", anchor="start", step=st)
            p.text(x + 84, yy, val, 13, INK, anchor="start", step=st)
            yy += 20
        p.text(x + 14, y + 232, note, 13, c, "bold", anchor="start", step=st)
    # step 5: timeline after deletion
    y5 = 326
    p.rect(18, y5, 640, 356, "#fbfbfd", GREEN, 2, rx=12, step=5)
    p.text(38, y5 + 32, "After deletion: exposure falls in steps", 16, GREEN, "bold", anchor="start", step=5)
    p.badge(5, 632, y5 + 26, step=5, color=GREEN)
    x0, x1 = 170, 620
    X = lambda d: x0 + (x1 - x0) * d / 100
    lanes = [("live database", 0), ("vector index", 0), ("vendor copy", 30), ("nightly backup", 35), ("app log", 90)]
    for i, (lab, end) in enumerate(lanes):
        yy = y5 + 78 + i * 44
        p.text(38, yy + 5, lab, 13.5, INK, anchor="start", step=5)
        p.rect(x0, yy - 1, x1 - x0, 2, "#c9d0d8", "#c9d0d8", 0.5, rx=0, step=5)
        if end > 0:
            p.rect(X(0), yy - 9, X(end) - X(0), 18, "#f4c7a0" if lab != "nightly backup" else "#d9e6f5",
                   ORANGE if lab != "nightly backup" else BLUE, 1.2, rx=4, step=5)
            w = text_width(f"day {end}", 12.5)
            p.rect(X(end) + 2, yy - 10, w + 8, 20, "#fbfbfd", "#fbfbfd", 0.5, rx=0, step=5)
            p.text(X(end) + 6, yy + 5, f"day {end}", 12.5, MUTED, anchor="start", step=5)
        else:
            w = text_width("gone on day 0", 12.5, True)
            p.rect(X(0), yy - 10, w + 14, 20, "#fbfbfd", "#fbfbfd", 0.5, rx=0, step=5)
            p.text(X(0) + 6, yy + 5, "gone on day 0", 12.5, GREEN, "bold", anchor="start", step=5)
    p.text(38, y5 + 318, "Backups stay beyond use until overwritten (ICO);", 13.5, INK, anchor="start", step=5)
    p.text(38, y5 + 338, "ask vendors to delete, and log each copy's end date", 13.5, INK, anchor="start", step=5)
    # step 6: compelled decryption
    x6 = 676
    p.rect(x6, y5, 486, 356, "#fbfbfd", BLUE, 2, rx=12, step=6)
    p.text(x6 + 20, y5 + 32, "Compelled decryption depends on where you are", 15.5, BLUE, "bold", anchor="start", step=6)
    p.badge(6, x6 + 460, y5 + 26, step=6)
    rows = [("United Kingdom", ["RIPA s.49 notice can demand a key", "or the plaintext; refusing is an",
                                "offence (s.53): up to 2 years, or 5", "for national security or child indecency"]),
            ("United States", ["state courts split: New Jersey", "compelled passcodes (Andrews, 2020),",
                               "Indiana refused (Seo, 2020); the", "Supreme Court declined review (2021)"])]
    yy = y5 + 70
    for lab, lines in rows:
        p.text(x6 + 20, yy, lab, 14, INK, "bold", anchor="start", step=6)
        yy += 22
        for t in lines:
            p.text(x6 + 20, yy, t, 13.5, INK, anchor="start", step=6)
            yy += 20
        yy += 12
    p.text(x6 + 20, y5 + 326, "Encryption keeps data from thieves, not from", 13.5, RED, "bold", anchor="start", step=6)
    p.text(x6 + 20, y5 + 346, "an order to whoever holds the key", 13.5, RED, "bold", anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")
