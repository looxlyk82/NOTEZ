#!/usr/bin/env python3
"""Build the Grinchmas Craft Studio printable PDF pack."""
import html, re
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

INK    = HexColor("#26221a")
MUTED  = HexColor("#6f675a")
RED    = HexColor("#b3222a")
GREEN  = HexColor("#1c6b3d")
CREAM  = HexColor("#f7f2e6")
CARD   = HexColor("#fffdf6")
LINE   = HexColor("#d9d0bc")

PT, EN = "Times-Bold", "Times-Italic"
HR, HB = "Helvetica", "Helvetica-Bold"

CAT_NAMES = {
    "templates": "Cut & Sew — Templates",
    "tags": "Gift Tags & Labels",
    "coloring": "Coloring Pages & Line Art",
    "decals": "Nail Decals",
    "posters": "Posters & Infographics",
}
CAT_ORDER = ["templates", "tags", "coloring", "decals", "posters"]
CAT_SHORT = {"templates": "TEMPLATES", "tags": "GIFT TAGS", "coloring": "COLORING",
             "decals": "NAIL DECALS", "posters": "POSTERS"}

# ---------- optimize images (PNG -> JPEG, downscale) ----------
import os
from PIL import Image

CACHE = ".pdf-cache"
os.makedirs(CACHE, exist_ok=True)

def optimized(path):
    out = os.path.join(CACHE, path.replace("/", "__") + ".jpg")
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(path):
        im = Image.open(path).convert("RGB")
        if max(im.size) > 1700:
            s = 1700 / max(im.size)
            im = im.resize((round(im.size[0] * s), round(im.size[1] * s)), Image.LANCZOS)
        im.save(out, "JPEG", quality=86, optimize=True)
    return out

# ---------- parse app.data.js ----------
src_text = open("app.data.js", encoding="utf-8").read()
block = src_text.split("const ITEMS", 1)[1]
items = []
for m in re.finditer(
    r'dir:\s*"(uploads|generated)",\s*file:\s*"([^"]+)",\s*'
    r'title:\s*"([^"]+)",\s*cat:\s*"(\w+)",\s*origin:\s*"(\w+)"',
    block,
):
    d, f, t, c_, o = m.groups()
    items.append({"path": optimized(f"assets/{d}/{f}"), "title": html.unescape(t),
                  "cat": c_, "origin": o})
assert len(items) == 30, f"expected 30 items, got {len(items)}"
# Match the contents and gallery category order.
items.sort(key=lambda item: CAT_ORDER.index(item["cat"]))

W, H = A4
M = 40

def fit_box(img_path, x, y, w, h):
    img = ImageReader(img_path)
    iw, ih = img.getSize()
    s = min(w / iw, h / ih)
    fw, fh = iw * s, ih * s
    return img, x + (w - fw) / 2, y + (h - fh) / 2, fw, fh

def deco(c, pw=W, ph=H):
    c.setFillColor(CREAM)
    c.rect(0, 0, pw, ph, stroke=0, fill=1)
    c.setStrokeColor(RED); c.setLineWidth(1.6)
    c.rect(18, 18, pw - 36, ph - 36)
    c.setStrokeColor(GREEN); c.setLineWidth(.6)
    c.rect(24, 24, pw - 48, ph - 48)

c = canvas.Canvas("grinchmas-craft-pack.pdf", pagesize=A4)
c.setTitle("Grinchmas Craft Studio — The Complete Printable Pack")
c.setAuthor("Grinchmas Craft Studio")

# ---------- cover ----------
deco(c)
cx = W / 2
c.setFillColor(RED); c.setFont(HB, 10.5)
c.drawCentredString(cx, H - 92, "✦  P R I N T A B L E   P A C K  ✦")
c.setFillColor(INK); c.setFont(PT, 42)
c.drawCentredString(cx, H - 148, "The Grinchmas")
c.setFont(PT, 52); c.setFillColor(GREEN)
c.drawCentredString(cx, H - 200, "Craft Studio")
c.setFillColor(MUTED); c.setFont(EN, 15)
c.drawCentredString(cx, H - 236, "Thirty sheets to print, cut, colour and gift —")
c.drawCentredString(cx, H - 256, "with a little help from the mean one himself.")

thumbs = ["assets/generated/molde-feltro-max.png",
          "assets/uploads/grinch-funny-gift-tags.jpg",
          "assets/generated/coloring-scene.png"]
tw, th, gap = 150, 172, 16
x0 = cx - (3 * tw + 2 * gap) / 2
ty = H - 460
for i, p in enumerate(thumbs):
    img, ix, iy, fw, fh = fit_box(optimized(p), x0 + i * (tw + gap), ty, tw, th)
    c.setFillColor(CARD); c.setStrokeColor(LINE)
    c.roundRect(x0 + i * (tw + gap) - 5, ty - 5, tw + 10, th + 10, 8, stroke=1, fill=1)
    c.drawImage(img, ix, iy, fw, fh, mask="auto")

stats_y = ty - 56
c.setFillColor(RED); c.setFont(HB, 11)
c.drawCentredString(cx, stats_y, "30  SHEETS   ·   5  CATEGORIES   ·   10  ORIGINALS  +  20  NEW")
c.setFillColor(MUTED); c.setFont(HR, 10)
c.drawCentredString(cx, stats_y - 20, "Print on A4 at actual size. Artwork is fitted within each PDF page.")

y = stats_y - 62
c.setStrokeColor(LINE); c.setLineWidth(.8)
c.line(cx - 200, y, cx + 200, y)
c.setFillColor(INK); c.setFont(HB, 9.5); c.drawCentredString(cx, y - 20, "I N S I D E")
yy = y - 42
for cat in CAT_ORDER:
    n = sum(1 for i in items if i["cat"] == cat)
    c.setFillColor(GREEN); c.setFont(HB, 10.5)
    c.drawCentredString(cx, yy, CAT_NAMES[cat])
    c.setFillColor(MUTED); c.setFont(HR, 9)
    c.drawCentredString(cx, yy - 13, f"{n} sheet{'s' if n != 1 else ''}")
    yy -= 34
c.setFillColor(MUTED); c.setFont(EN, 10.5)
c.drawCentredString(cx, 52, "Companion to the Grinchmas Mega Puzzle Pack · grinchmadd.vercel.app")
c.showPage()

# ---------- contents (two columns) ----------
deco(c)
c.setFillColor(RED); c.setFont(HB, 10)
c.drawCentredString(cx, H - 84, "C O N T E N T S")
c.setFillColor(INK); c.setFont(PT, 26)
c.drawCentredString(cx, H - 116, "What's in the pack")

col_x = [M + 12, W / 2 + 12]
col_w = W / 2 - M - 24
groups = [[i for i in items if i["cat"] == cat] for cat in CAT_ORDER]
col_groups = [[groups[0], groups[1]], [groups[2], groups[3], groups[4]]]

page_no = 3
for col in range(2):
    yy = H - 168
    for grp in col_groups[col]:
        cat = grp[0]["cat"]
        c.setFillColor(GREEN); c.setFont(HB, 12)
        c.drawString(col_x[col], yy, CAT_NAMES[cat].upper())
        c.setStrokeColor(GREEN); c.setLineWidth(1)
        c.line(col_x[col], yy - 5, col_x[col] + col_w, yy - 5)
        yy -= 24
        for it in grp:
            # Fit long titles inside the column without colliding with page numbers.
            font_size = 10
            available = col_w - 35
            while c.stringWidth(it["title"], HR, font_size) > available and font_size > 7:
                font_size -= .25
            c.setFillColor(INK); c.setFont(HR, font_size)
            c.drawString(col_x[col] + 10, yy, it["title"])
            c.setFont(HB, 10); c.setFillColor(RED)
            c.drawRightString(col_x[col] + col_w - 6, yy, f"{page_no}")
            page_no += 1
            yy -= 17
        yy -= 12
c.setFillColor(MUTED); c.setFont(EN, 10.5)
c.drawCentredString(cx, 46, "Sheet pages are A4 — some rotate to landscape to fill the paper.")
c.showPage()

# ---------- sheet pages ----------
for idx, it in enumerate(items):
    img = ImageReader(it["path"])
    iw, ih = img.getSize()
    is_landscape = iw > ih * 1.08
    pw, ph = landscape(A4) if is_landscape else A4
    c.setPageSize((pw, ph))
    deco(c, pw, ph)
    c.setFillColor(RED); c.setFont(HB, 8.5)
    c.drawString(M, ph - 42, f"SHEET {idx+1:02d}  ·  {CAT_SHORT[it['cat']]}" + ("  ·  NEW" if it["origin"] == "new" else ""))
    c.setFillColor(MUTED); c.setFont(HR, 8.5)
    c.drawRightString(pw - M, ph - 42, "GRINCHMAS CRAFT STUDIO")
    c.setFillColor(INK); c.setFont(PT, 19)
    c.drawString(M, ph - 66, it["title"])
    c.setStrokeColor(LINE); c.setLineWidth(1)
    c.line(M, ph - 76, pw - M, ph - 76)
    img2, ix, iy, fw, fh = fit_box(it["path"], M + 4, 50, pw - 2 * M - 8, ph - 138)
    c.drawImage(img2, ix, iy, fw, fh, mask="auto")
    c.setFillColor(MUTED); c.setFont(HR, 8.5)
    c.drawCentredString(pw / 2, 32, f"{idx+1} / {len(items)}")
    c.showPage()

c.save()
print(f"OK: {len(items)} sheets -> grinchmas-craft-pack.pdf")
