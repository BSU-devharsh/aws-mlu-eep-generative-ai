#!/usr/bin/env python3
"""Export the book's multiple-choice questions as plain text, ready for a quiz or certification app.

Usage, from the repository root:
    python3 tools/export_mcqs.py            write tools/mcq/bedrock-mcqs.json and tools/mcq/bedrock-mcqs.csv
    python3 tools/export_mcqs.py --check    check the pages and that both files are up to date; write nothing

The pages stay the single source of the questions. tools/mcq/map.csv gives each one a stable id, an exam subdomain
(ISC2 AI Security numbering), a fit, and the id of the same question in the practice app, if there is one:
    exam        vendor-neutral and within the exam's topics
    aws         needs knowledge of AWS or another vendor's product
    background  machine learning or programming detail beyond the exam
A new question gets a new line at the end of map.csv with the next free id. Ids are never reused.

The JSON file holds two lists. "questions" has every question with named fields. "app_rows" has the exam-fit questions
that went into the practice app on December 25, 2026, in vendor-neutral wording (tools/mcq/neutral.csv) and in the app's row format:
[id, subdomain, stem, options, answer index from 0, explanation, source, set, scenario, course id, full test number].
"""
import csv, io, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK, OUT = ROOT / "book", ROOT / "tools" / "mcq"
LEAD = "Try this question before you open the answer."
QUESTION = re.compile(r"((?:^- \*\*[A-E]\.\*\* [^\n]*\n(?:  [^\n]*\n)*){3,5})\s*```\{admonition\} Answer\n(?::[^\n]*\n)*\n?"
                      r"((?:(?!^```)[^\n]*\n)*)^```", re.M)
OPTION = re.compile(r"^- \*\*([A-E])\.\*\* (.*(?:\n  .*)*)", re.M)
HEADING = re.compile(r"^#{2,5} (?:Check your understanding: )?(.+)$", re.M)
# Italics that are emphasis, titles, or whole options. Every other italic phrase is a word or a sentence that the
# question quotes, so plain text needs quotation marks around it.
PLAIN = {"country", "US", "condition", "system", "action", "training", "transforms", "Bartz", "Attention Is All You Need",
         "Large Language Models are Zero-Shot Reasoners"}
SYMBOLS = {r"\times": "\u00d7", r"\theta": "\u03b8", r"\cos": "cos ", r"\log": "log", r"\max": "max", r"\sqrt": "\u221a", "^2": "\u00b2", "{,}": ","}
PAGE_WORDS = re.compile(r"\b(in the snippet|the snippet|this (chapter|section|page|book)|the course's|(section|figure|table) (above|below))\b", re.I)
LETTER = re.compile(r"\b[Oo]ptions? [A-E]\b|\([A-E](?:(?:, | and | or )[A-E])*\)")


def formula(m):
    t = m[1]
    for a, b in SYMBOLS.items():
        t = t.replace(a, b)
    t = re.sub(r"\\text\{([^}]*)\}", r"\1", t)
    t = re.sub(r"_\{([^}]*)\}", lambda k: k[1] if len(k[1]) < 3 else "_" + k[1], t)
    t = re.sub(r"\b([A-Z])_(\d)", r"\1\2", t)
    return t.replace("{", "(").replace("}", ")").replace("  ", " ") if "{" in t and "_" not in t else t.replace("{", "").replace("}", "")


# The exam names no vendor, so app_rows use neutral wording: the exact pairs in neutral.csv first, then these rules.
NEUTRAL = [(r"\b([Aa]) Bedrock (image model|agent|assistant|application)", lambda m: m[1] + ("n " if m[2] == "image model" else "n AI ") + m[2]),
           (r"\b([Aa]) Bedrock (knowledge base|fine-tuning job)", r"\1 \2"), (r"\b([Aa]) Bedrock model", r"\1 language model"),
           (r"\b([Aa]) Bedrock (\w)", r"\1n AI \2"), (r"\bBedrock knowledge base", "knowledge base"),
           (r"\bBedrock (agent|assistant|application|review|chat|claims|support)", r"AI \1"),
           (r"\b(RSA|ECC_NIST)_(\w?\d+)", r"\1-\2"), (r"\bML_(KEM|DSA)_(\d+)", r"ML-\1-\2")]
VENDOR = re.compile(r"\b(AWS|Amazon|Bedrock|Lambda|S3|KMS|CloudTrail|IAM|EC2|GuardDuty|Inspector|SageMaker|Nova|AgentCore|Guardrails|"
                    r"CloudWatch|WAF|Cognito|Strands|EKS|ApplyGuardrail|Copilot|Converse|Macie|Nitro|Custom Model Import)\b")


def neutral(t, pairs, used):
    for a, b in pairs:
        if a in t:
            used.add(a)
            t = t.replace(a, b)
    for a, b in NEUTRAL:
        t = re.sub(a, b, t)
    return t


def plain(t):
    """Markdown and MyST to plain text."""
    t = re.sub(r"\s+", " ", t).strip()
    code = []
    t = re.sub(r"`([^`]+)`(?!\{)", lambda m: code.append(m[1]) or f"\x00{len(code) - 1}\x00", re.sub(r"\{(?:cite|ref|doc)\}`([^`<]*?)\s*(?:<[^`]*>)?`", r"\1", t))
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"(?<!\\)\$([^$]+)(?<!\\)\$", formula, t).replace("\\$", "$").replace("\\)", ")")
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)
    whole = re.fullmatch(r"\*([^*]+)\*", t)
    t = whole[1] if whole else re.sub(r"(?<![*\w])\*([^*]+)\*(?![*\w])", lambda m: m[1] if m[1] in PLAIN else f'"{m[1]}"', t)
    return re.sub(r"\x00(\d+)\x00", lambda m: code[int(m[1])], t)


def questions():
    for f in sorted(BOOK.glob("**/*.md")):
        if "_build" in f.parts:
            continue
        s = f.read_text()
        for m in QUESTION.finditer(s):
            h = [x for x in HEADING.finditer(s, 0, m.start())][-1]
            opts = {o[1]: plain(o[2]) for o in OPTION.finditer(m[1])}
            key = re.match(r"\s*\*\*([A-E])\.\*\*\s*", m[2])
            yield dict(page=str(f.relative_to(BOOK)), heading=h[1], stem=plain(s[h.end():m.start()].replace(LEAD, "", 1)), options=list(opts.values()),
                       answer=list(opts).index(key[1]) if key else None, explanation=plain(m[2][key.end():]) if key else "")


def main():
    check, bad = "--check" in sys.argv, []
    rows = {(r["page"], r["heading"]): r for r in csv.DictReader(open(OUT / "map.csv"))}
    ids = [r["id"] for r in rows.values()]
    if len(ids) != len(set(ids)):
        bad.append("map.csv uses an id twice")
    out, seen, longest = [], {}, 0
    for q in questions():
        r = rows.pop((q["page"], q["heading"]), None)
        name = f"{q['page']}: {q['heading']}"
        if not r:
            bad.append(f"{name}: not in map.csv")
            continue
        if len(q["options"]) != 4 or len(set(q["options"])) != 4 or q["answer"] is None:
            bad.append(f"{name}: needs four different options and an answer")
            continue
        n = [len(o) for o in q["options"]]
        longest += n[q["answer"]] > max(x for i, x in enumerate(n) if i != q["answer"])
        text = " ".join([q["stem"], q["explanation"], *q["options"]])
        for what, hit in (("refers to an option by its letter", LETTER.search(q["explanation"])), ("leans on the page", PAGE_WORDS.search(text)),
                          ("still has markup", re.search(r"\*\*|`|\{\w+\}|\\\w|\]\(", text))):
            if hit and not (what == "still has markup" and hit[0].startswith("{")):
                bad.append(f"{name}: {what} ({hit[0]})")
        if q["stem"] in seen:
            bad.append(f"{name}: same stem as {seen[q['stem']]}")
        seen[q["stem"]] = name
        out.append(dict(id=r["id"], subdomain=r["subdomain"], fit=r["fit"], same_as_app=r["same_as_app"], **q))
    bad += [f"{p}: {h}: in map.csv but not in the book" for p, h in rows]
    out.sort(key=lambda q: q["id"])
    pairs, used = [tuple(r.split("\t")) for r in (OUT / "neutral.csv").read_text().splitlines()[1:] if r], set()
    app = []
    for q in out:
        if q["fit"] != "exam" or q["same_as_app"]:
            continue
        n = lambda t: neutral(t, pairs, used)
        row = [q["id"], q["subdomain"], n(q["stem"]), [n(o) for o in q["options"]], q["answer"], n(q["explanation"]), 4, "Bedrock book", "", "", 0]
        hit = VENDOR.search(" ".join([row[2], row[5], *row[3]]))
        if hit:
            bad.append(f"{q['id']}: names a vendor's product in the app wording ({hit[0]})")
        app.append(row)
    bad += [f"neutral.csv: not found in any exam question: {a}" for a, _ in pairs if a not in used]
    line = lambda x: json.dumps(x, ensure_ascii=False)
    js = '{"questions": [\n' + ",\n".join(map(line, out)) + '\n],\n"app_rows": [\n' + ",\n".join(map(line, app)) + "\n]}\n"
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow("id subdomain fit same_as_app page heading stem option_a option_b option_c option_d answer explanation".split())
    for q in out:
        w.writerow([q["id"], q["subdomain"], q["fit"], q["same_as_app"], q["page"], q["heading"], q["stem"], *q["options"], "ABCD"[q["answer"]], q["explanation"]])
    for f, t in ((OUT / "bedrock-mcqs.json", js), (OUT / "bedrock-mcqs.csv", buf.getvalue())):
        if not check:
            f.write_text(t)
        elif not f.exists() or f.read_text() != t:
            bad.append(f"{f.name} is out of date: run python3 tools/export_mcqs.py")
    if longest > 0.35 * len(out):
        bad.append(f"the right answer is the longest option in {longest} of {len(out)} questions, so length gives it away")
    print(f"{len(out)} questions, {len(app)} rows for the app, right answer longest in {longest}, problems {len(bad)}")
    print("\n".join("  " + b for b in bad))
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
