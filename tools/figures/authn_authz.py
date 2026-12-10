import os
"""Authentication and authorization as two separate questions: the four combinations, the status code each one
gets, and anonymous or guest access. One drawing, two label sets: ch01 and the Bedrock book (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch01_authn_authz": {
        "title": "Authentication and authorization are two questions: four combinations and the answer each one gets",
        "col0": "Not authenticated", "col1": "Authenticated",
        "row0": "Authorized", "row1": "Not authorized",
        "c11": ("200 OK", "ana, signed in, writes /payroll", "Both checks pass.", GREEN),
        "c01": ("200 OK, anonymous", "anyone reads /handbook", "A policy allows everyone, so no login is needed.", ORANGE),
        "c10": ("403 Forbidden, or 404", "bob, signed in, reads /payroll", "A valid login with no rights here; 404 hides the file.", RED),
        "c00": ("401 Unauthorized", "no token, or a forged one", "Must carry a WWW-Authenticate challenge.", RED),
        "foot": ["An anonymous grant is an authorization decision: give everyone only what you would publish. A one-time",
                 "code proves a login and authorizes nothing. AWS SigV4 answers an unknown key with 403, not 401."],
    },
    "bk_authn_authz": {
        "title": "Authentication and authorization around Bedrock: four combinations, and guest access in a Cognito identity pool",
        "col0": "Not authenticated", "col1": "Authenticated",
        "row0": "Authorized", "row1": "Not authorized",
        "c11": ("200 OK", "signed-in user, role allows InvokeModel", "Cognito authenticates; IAM authorizes.", GREEN),
        "c01": ("Guest credentials", "anyone with the identity pool ID", "The guest role is open to the whole internet.", ORANGE),
        "c10": ("403 AccessDeniedException", "signed in, role lacks the model", "Authenticated, then refused by IAM.", RED),
        "c00": ("403 InvalidClientTokenId", "an access key that does not exist", "AWS answers bad credentials with 403, not 401.", RED),
        "foot": ["Enhanced flow: guest sessions are capped by AmazonCognitoUnAuthedIdentitiesSessionPolicy, which lists no",
                 "Bedrock actions. Basic flow: the cap applies only if your app adds it. Best: leave guest access off."],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 600, L["title"],
            "A two-by-two grid. Columns are not authenticated and authenticated; rows are authorized and not "
            "authorized. Each cell names the response and an example, and a footer adds a caution.")
    gx, gy, cw, ch = 210, 110, 470, 176
    p.text(gx + cw / 2, 96, L["col0"], 15, INK, "bold")
    p.text(gx + cw + 10 + cw / 2, 96, L["col1"], 15, INK, "bold")
    p.text(gx - 16, gy + ch / 2 + 5, L["row0"], 15, INK, "bold", anchor="end")
    p.text(gx - 16, gy + ch + 10 + ch / 2 + 5, L["row1"], 15, INK, "bold", anchor="end")
    cells = [("c11", 1, 0, 1), ("c01", 0, 0, 2), ("c10", 1, 1, 3), ("c00", 0, 1, 4)]
    for key, col, row, step in cells:
        head, ex, note, color = L[key]
        x, y = gx + col * (cw + 10), gy + row * (ch + 10)
        fill = {GREEN: "#eef7ef", ORANGE: "#fdf3e7", RED: "#fbeceb"}[color]
        p.rect(x, y, cw, ch, fill, color, 2, rx=12, step=step)
        p.text(x + 22, y + 40, head, 19, color, "bold", anchor="start", step=step)
        p.text(x + 22, y + 82, ex, 14, INK, anchor="start", step=step)
        p.text(x + 22, y + 118, note, 13, MUTED, anchor="start", step=step)
        p.badge(step, x + cw - 30, y + 32, step=step, color=color)
    for i, ln in enumerate(L["foot"]):
        p.text(60, 518 + i * 22, ln, 14, INK, anchor="start", step=5)
    p.badge(5, 32, 524, step=5, color=ORANGE)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")
