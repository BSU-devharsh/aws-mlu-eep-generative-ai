"""Figures for the primer chapter on model types and choosing a tool. Each writes an SVG and a PNG to out/."""
import os, random
from fig import Fig, INK, MUTED, BLUE, RED, GREEN, ORANGE, PURPLE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out") + os.sep
os.makedirs(OUT, exist_ok=True)


def output_to_model():
    p = Fig(1180, 650, "Match the output you want to the model type",
            "Six rows, each from an output to the model type that makes it. Step 1, text or code comes from an autoregressive "
            "language model. Step 2, an answer with current sources comes from a language model plus retrieval. Step 3, an image "
            "comes from diffusion, flow matching, or a multimodal model that generates images itself. Step 4, video comes from a "
            "diffusion transformer over space and time. Step 5, speech or music comes from speech and audio generators. Step 6, a "
            "transcript of speech comes from a speech recognition model.")
    p.text(170, 74, "What you want out", 16, INK, "bold")
    p.text(590, 74, "Model type that makes it", 16, INK, "bold")
    p.text(990, 74, "What it cannot do for you", 16, INK, "bold")
    rows = [("code", "Text or code", "Autoregressive language model", "predicts one token after another", "know today's news by itself", BLUE),
            ("search", "An answer with sources", "Language model + retrieval (RAG)", "searches first, then writes", "promise that every citation fits", BLUE),
            ("picture", "An image", "Diffusion, flow matching, or multimodal", "turns noise or tokens into pixels", "settle who owns the rights", ORANGE),
            ("videocall", "A video", "Diffusion transformer", "denoises patches of space and time", "make long scenes in one pass", ORANGE),
            ("headset", "Speech or music", "Speech and audio generators", "write sound as tokens or from noise", "replace consent to use a voice", PURPLE),
            ("document", "Text from speech", "Speech recognition model", "listens, then writes the words", "guarantee that every word was said", GREEN)]
    y, h = 92, 78
    for i, (ic, out, typ, how, limit, col) in enumerate(rows):
        s = i + 1; cy = y + h / 2
        p.rect(20, y, 1140, h, "#ffffff", "#d5dbe3", 1.4, rx=10, step=s)
        if ic == "picture": p.raw(_picture(58, cy - 24, 48, 0), step=s)
        else: p.icon(ic, 82, cy, 48, None, None, step=s)
        p.text(118, cy + 5, out, 15, INK, "bold", anchor="start", step=s)
        p.arrow([(322, cy), (396, cy)], None, col, step=s)
        p.rect(402, y + 10, 376, h - 20, "#f7f9fc", col, 2, rx=8, step=s)
        p.text(590, cy - 4, typ, 15, col, "bold", step=s)
        p.text(590, cy + 16, how, 13, MUTED, step=s)
        p.text(810, cy + 5, limit, 14, INK, anchor="start", step=s)
        p.badge(s, 38, y + 16, step=s, color=col, pin=True)
        y += h + 12
    p.save(OUT + "bk_output_to_model")


def _picture(x, y, s, noise, seed=7):
    """An original little landscape under a share of random gray noise, as inline SVG."""
    r = random.Random(seed); n = 14; c = s / n
    g = [f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="4" fill="#cfe8fb"/>',
         f'<circle cx="{x + s*0.72:.1f}" cy="{y + s*0.28:.1f}" r="{s*0.12:.1f}" fill="#f6b93b"/>',
         f'<path d="M{x} {y+s*0.78:.1f} L{x+s*0.34:.1f} {y+s*0.4:.1f} L{x+s*0.58:.1f} {y+s*0.7:.1f} L{x+s*0.76:.1f} {y+s*0.52:.1f} L{x+s} {y+s*0.8:.1f} L{x+s} {y+s} L{x} {y+s} Z" fill="#4f9d69"/>']
    if noise > 0:
        for i in range(n):
            for j in range(n):
                v = r.randrange(40, 230)
                g.append(f'<rect x="{x+i*c:.1f}" y="{y+j*c:.1f}" width="{c+0.3:.1f}" height="{c+0.3:.1f}" fill="rgb({v},{v},{v})" opacity="{noise}"/>')
    g.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="4" fill="none" stroke="#52606d" stroke-width="1.5"/>')
    return "".join(g)


def three_ways():
    p = Fig(1180, 680, "Three ways to generate: token by token, many small steps, or a straight path",
            "Three lanes. In the first lane an autoregressive model reads the prompt, predicts one token, appends it, and "
            "repeats. In the second lane a diffusion model starts from random noise and removes a little of it in each of many "
            "steps until a picture is left. In the third lane a flow matching model learns a nearly straight path from noise to "
            "the picture, so the steps can be larger and fewer.")
    # lane 1
    p.zone(20, 52, 1140, 184, "Autoregressive: one token at a time", BLUE, "#eef4fc")
    cy = 148
    p.icon("document", 84, cy - 6, 52, "Prompt", None, step=1, label_size=14); p.badge(1, 40, 94, step=1, pin=True)
    p.arrow([(118, cy), (196, cy)], None, BLUE, step=2)
    p.icon("robot", 236, cy - 6, 56, "Model", None, step=2, label_size=14); p.badge(2, 200, 94, step=2, pin=True)
    p.arrow([(272, cy), (350, cy)], None, BLUE, step=2)
    for k, words in enumerate([["The"], ["The", "sun"], ["The", "sun", "rises"]]):
        x = 358 + k * 262
        for j, w in enumerate(words):
            new = j == len(words) - 1
            p.rect(x + j * 60, cy - 18, 56, 36, "#cfe0f6" if new else "#ffffff", BLUE, 2 if new else 1.4, rx=6, step=2 if k == 0 else 3)
            p.text(x + j * 60 + 28, cy + 5, w, 14, INK, "bold" if new else "normal", step=2 if k == 0 else 3)
        if k:
            p.arrow([(358 + (k-1) * 262 + 60 * k + 4, cy), (x - 8, cy)], None, BLUE, step=3)
    p.badge(3, 598, 114, step=3, pin=True)
    p.text(758, 208, "each new token is added to the input, and the model runs again", 14, MUTED, step=3)
    # lane 2
    p.zone(20, 256, 1140, 190, "Diffusion: many small denoising steps", ORANGE, "#fff6ea")
    y = 298; s = 96; xs = [60, 262, 464, 666, 868, 1040]
    for k, (x, nz) in enumerate(zip(xs, [1, 0.86, 0.68, 0.46, 0.24, 0])):
        st = 4 if k == 0 else 5
        p.raw(_picture(x, y, s, nz, 7 + k), step=st)
        if k: p.arrow([(xs[k-1] + s + 6, y + s/2), (x - 6, y + s/2)], None, ORANGE, step=st)
    p.badge(4, 42, 300, step=4, color=ORANGE, pin=True); p.badge(5, 209, 324, step=5, color=ORANGE, pin=True)
    p.text(108, 416, "random noise", 14, MUTED, step=4)
    p.text(614, 416, "each step removes a little noise, guided by your prompt; tens of steps are common", 14, MUTED, step=5)
    # lane 3
    p.zone(20, 466, 1140, 190, "Flow matching: a nearly straight path, so steps can be larger", GREEN, "#eef7ee")
    y = 508; xs = [60, 552, 1040]
    for k, (x, nz) in enumerate(zip(xs, [1, 0.5, 0])):
        st = 6 if k == 0 else 7
        p.raw(_picture(x, y, s, nz, 21 + k), step=st)
        if k: p.arrow([(xs[k-1] + s + 6, y + s/2), (x - 6, y + s/2)], None, GREEN, step=st, width=3)
    p.badge(6, 42, 510, step=6, color=GREEN, pin=True); p.badge(7, 354, 530, step=7, color=GREEN, pin=True)
    p.text(108, 626, "random noise", 14, MUTED, step=6)
    p.text(600, 626, "the model learns the direction to the picture; distilled versions need about four steps", 14, MUTED, step=7)
    p.save(OUT + "bk_three_ways_generate")


def pick_a_tool():
    p = Fig(1180, 330, "Six questions that pick a tool",
            "Six cards in a row. Step 1, name the output, which sets the model type. Step 2, ask whether the answer must be "
            "current, which calls for search or retrieval. Step 3, check where the data may go, which sets the plan or the "
            "hosting. Step 4, read the license and the rights to the output. Step 5, test two tools on your own task. Step 6, "
            "record the version and the date so you know when to check again.")
    cards = [("document", "Output", "text, image, video,\nsound, or a transcript?", BLUE), ("clock", "Freshness", "must it be current\nor cite sources?", BLUE),
             ("lock", "Data", "where may the\ndata go?", RED), ("certificate", "Rights", "license, indemnity,\nand consent?", RED),
             ("checklist", "Test two", "same task, same\nchecks, two tools", GREEN), ("logbook", "Record", "model version\nand date", GREEN)]
    w, gap, x0, y0 = 172, 21, 20, 112
    for i, (ic, t, sub, col) in enumerate(cards):
        x = x0 + i * (w + gap)
        p.card(x, y0, w, 176, ic, t, sub, col, step=i + 1, icon_size=60, title_size=17)
        p.badge(i + 1, x + 10, y0 + 10, step=i + 1, color=col)
        if i: p.arrow([(x - gap, y0 + 88), (x, y0 + 88)], None, INK, step=i + 1, width=1.8)
    for a, b, label, col in [(0, 1, "Pick the model type", BLUE), (2, 3, "Rule tools out", RED), (4, 5, "Decide with evidence", GREEN)]:
        xa = x0 + a * (w + gap); xb = x0 + b * (w + gap) + w
        p.raw(f'<path d="M{xa+4} 100 L{xa+4} 92 L{xb-4} 92 L{xb-4} 100" fill="none" stroke="{col}" stroke-width="2"/>', step=a + 1)
        p.text((xa + xb) / 2, 82, label, 15, col, "bold", step=a + 1)
    p.save(OUT + "bk_pick_a_tool")


if __name__ == "__main__":
    output_to_model(); three_ways(); pick_a_tool()
