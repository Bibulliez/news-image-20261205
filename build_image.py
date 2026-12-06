#!/usr/bin/env python3
"""Build entry.png v4 for make.fun: "Sum up 5 December's world news in one image".
1024x1024, drawn with PIL so every glyph is exact (no AI-image typos).
Run: python3 build_image.py  ->  writes entry.png next to this script.

v4 (built 2026-12-06, after Bibul's review of v3):
Bibul's three orders:
1. SPACING — "BERIKAN JARAK PADA SETIAP GAMBAR ATAU TULISAN! AKU GAMAU
   KELIATAN ADA YANG NUMPUK SEDIKIT PUN." Every section got bigger gaps
   and every box got more inner padding: panel gaps 8 -> 10, panel inner
   padding 7-8 -> 10-12, ALSO list leading 12 -> 13 with the font capped
   at 11, footer reduced to 3 lines with real line spacing, stats ref
   numbers moved away from the big numbers, map labels re-placed so none
   touches a dot, a coastline, the equator line, or another label.
   Nothing touches a box edge, a line, an illustration, or other text.
2. ILLUSTRATIONS — Bibul: the v3 panel art was ugly/abstract. All 8
   main-panel illustrations are redrawn as detailed editorial scenes in
   one consistent style (flat colour + dark outline accents): Kyiv night
   skyline + dam + missile streaks + blast glow; Reko Diq layered
   mountains + headframe + conveyor + camp; Fujairah tanker with deck
   structures, fire and smoke; Hormuz F-16 with contrail + rescue boat
   and life ring; Fujian tunnel arch + lights + bus + flames; Gambia
   ballot box + ballot paper + marble tray; Washington podium + speaker
   silhouette + microphones + flags; Tunisia sailboat + waves + life
   buoy. No graphic victims, no unverified detail.
3. MAP AUDIT — every dot re-checked against true lat/lon:
   Hormuz 26.5N 56.5E, Kyiv 50.45N 30.52E, Fujian 26.0N 118.0E,
   Reko Diq 29.05N 62.03E, Fujairah offshore 25.2N 56.6E (18 nm east),
   Washington 38.9N -77.0W, Tunis 36.8N 10.2E, Banjul 13.45N -16.58W.
   Fixes vs v3: SOUTH AMERICA label moved onto Brazil land (was over
   the Atlantic); EUROPE moved to (8E, 48N) clear of the KYIV label;
   NORTH AMERICA moved north so it no longer crowds WASHINGTON;
   WASHINGTON label now sits BELOW its dot; FUJAIRAH label moved to the
   LEFT of its dot so it no longer collides with the INDIAN OCEAN label;
   INDIAN OCEAN moved south; the inset is narrower (140 px) so it no
   longer covers the west coast of South America; inset labels re-spaced
   with real gaps from their dots; longitude/latitude graticule labels
   got white halos; scale bar moved with its caption beside it, not
   under it; "scale at equator" no longer touches the map edge.
   Content unchanged from v3: same 32 stories, same facts and numbers
   (all re-verified 2026-12-06, see README.md). Identity kept:
   "EARTH IN FOCUS" — A Daily Geospatial News Atlas. Navy / ivory /
   terracotta / teal / gold.

v5 (built 2026-12-06, after Bibul's review of v4):
Bibul's two orders:
1. SHARPNESS — "BUAT LEBIH JELAS YA, RESOLUSI TERTINGGI YG BISA KM
   BUAT LAH." The contest caps the final image at 1024x1024 px and
   1 MB, so the final size stays 1024x1024. v4 ALREADY renders at 4x
   supersampling (4096x4096, Lanczos downscale). v5 adds on top of
   that: a mild unsharp mask after the downscale (radius 1.2, 55%,
   threshold 2) to sharpen edges and small text, and a thicker map
   neatline (2 -> 3) plus slightly thicker key outlines, so lines stay
   crisp at 1024. File stays under 1 MB.
2. MAP LEGEND — Bibul asked whether the map legend is complete.
   Audit vs the 8 standard map elements: v4 had title (MISSING — the
   page header is not a map title), legend (PARTIAL — colours listed
   but dot colour meaning, dashed Equator and the inset box were
   unexplained), scale (yes), compass (yes), graticule (yes),
   date (only in the page header, not with the map), source (yes),
   neatline (yes). v5 completes it: the legend strip now starts with
   a proper map title "WORLD MAP — 5 DEC 2026 (UTC)"; a second line
   explains dot colour = category, dashed line = Equator, dashed box
   = area enlarged in the inset, N arrow = north, and the offshore 06
   dot; the inset's coverage area is now drawn as a dashed box on the
   main map itself. To make room for the third legend line without
   squeezing anything, the map lat range is trimmed slightly
   (76/-54 -> 72/-52, MH 195 -> 187) and the stats strip moves up
   4 px; hero panels and all spacing below stay exactly as in v4.
   Content unchanged from v4: same 32 stories, same facts and numbers.
- Map: real Natural Earth 110m data, equirectangular.
  main.py stays offline and deterministic: it only copies entry.png.
"""
import json
import os
import textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
NAVY = (15, 42, 74)
NAVY2 = (23, 58, 102)
TERRA = (196, 84, 48)
TEAL = (0, 128, 128)
GOLD = (232, 178, 44)
BG = (247, 243, 232)
CARD = (255, 255, 255)
INK = (18, 24, 32)
MUTED = (90, 96, 104)
OCEAN = (196, 218, 232)
LAND = (208, 200, 158)
LAND_LINE = (150, 165, 115)
GRID = (185, 208, 226)
RED = (178, 44, 34)      # conflict & security
BLUE = (28, 80, 200)     # politics & government
TEALC = (0, 128, 128)    # disaster & humanitarian

S = 4  # supersampling: draw at 4x, downscale to 1024 at the end.
_FONT_REG = {}
_FONT_CACHE = {}


def font(name, size):
    # v4: DejaVuSans-Oblique.ttf is missing from this VM's system fonts,
    # so a copy is bundled in fonts/ next to this script (downloaded once
    # from the official DejaVu 2.37 release tarball). Prefer the bundled
    # copy when present, so the build stays reproducible offline.
    bundled = os.path.join(HERE, "fonts", os.path.basename(name))
    path = bundled if os.path.exists(bundled) else f"/usr/share/fonts/truetype/{name}"
    f = ImageFont.truetype(path, size)
    _FONT_REG[id(f)] = (name, size)
    return f


def _scaled_font(f):
    key = id(f)
    if key not in _FONT_CACHE:
        name, size = _FONT_REG[key]
        bundled = os.path.join(HERE, "fonts", os.path.basename(name))
        path = bundled if os.path.exists(bundled) else f"/usr/share/fonts/truetype/{name}"
        _FONT_CACHE[key] = ImageFont.truetype(path, size * S)
    return _FONT_CACHE[key]


def _sc_xy(xy):
    if isinstance(xy, (list, tuple)) and xy and isinstance(xy[0], (list, tuple)):
        return [(x * S, y * S) for x, y in xy]
    return tuple(v * S for v in xy)


class ScaledDraw:
    """ImageDraw wrapper: coordinates in 1024-space, rendered at 4x."""

    def __init__(self, image):
        self._d = ImageDraw.Draw(image)

    def _kw(self, kw):
        kw = dict(kw)
        if kw.get("font") is not None:
            kw["font"] = _scaled_font(kw["font"])
        if kw.get("width") is not None:
            kw["width"] = kw["width"] * S
        return kw

    def text(self, xy, text, fill=None, font=None, anchor=None, **kw):
        if font is not None:
            font = _scaled_font(font)
        return self._d.text(_sc_xy(xy), text, fill=fill, font=font, anchor=anchor, **kw)

    def textlength(self, text, font=None, **kw):
        return self._d.textlength(text, font=font, **kw)

    def rectangle(self, xy, **kw):
        return self._d.rectangle(_sc_xy(xy), **self._kw(kw))

    def ellipse(self, xy, **kw):
        return self._d.ellipse(_sc_xy(xy), **self._kw(kw))

    def line(self, xy, **kw):
        return self._d.line(_sc_xy(xy), **self._kw(kw))

    def polygon(self, xy, **kw):
        return self._d.polygon(_sc_xy(xy), **self._kw(kw))

    def arc(self, xy, start, end, **kw):
        return self._d.arc(_sc_xy(xy), start, end, **self._kw(kw))


F_TITLE = font("dejavu/DejaVuSans-Bold.ttf", 40)
F_SUB = font("dejavu/DejaVuSans.ttf", 14)
F_SUB_B = font("dejavu/DejaVuSans-Bold.ttf", 13)
F_SEC = font("dejavu/DejaVuSans-Bold.ttf", 15)
F_STAT_N = font("dejavu/DejaVuSans-Bold.ttf", 20)
F_STAT_L = font("dejavu/DejaVuSans.ttf", 9)
F_BOX_T = font("dejavu/DejaVuSans-Bold.ttf", 13)
F_BOX = font("dejavu/DejaVuSans.ttf", 11)
F_BOX_B = font("dejavu/DejaVuSans-Bold.ttf", 11)
F_LOC = font("dejavu/DejaVuSans-Bold.ttf", 12)
F_HEAD = font("dejavu/DejaVuSans-Bold.ttf", 13)
F_HERO_H = font("dejavu/DejaVuSans-Bold.ttf", 15)
F_HERO_S = font("dejavu/DejaVuSans-Bold.ttf", 11)
F_WHY = font("dejavu/DejaVuSans-Oblique.ttf", 10)
F_WHY_S = font("dejavu/DejaVuSans-Oblique.ttf", 9)
F_SRC = font("dejavu/DejaVuSans.ttf", 8)
F_TAG = font("dejavu/DejaVuSans-Bold.ttf", 8)
F_BADGE = font("dejavu/DejaVuSans-Bold.ttf", 13)
F_BADGE_H = font("dejavu/DejaVuSans-Bold.ttf", 15)
F_LIST11 = font("dejavu/DejaVuSans.ttf", 11)
F_LIST11_B = font("dejavu/DejaVuSans-Bold.ttf", 11)
F_LIST10 = font("dejavu/DejaVuSans.ttf", 10)
F_LIST10_B = font("dejavu/DejaVuSans-Bold.ttf", 10)
F_SMALL = font("dejavu/DejaVuSans.ttf", 10)
F_SMALL_B = font("dejavu/DejaVuSans-Bold.ttf", 10)
F_MAPNUM = font("dejavu/DejaVuSans-Bold.ttf", 11)
F_MAPNUM_S = font("dejavu/DejaVuSans-Bold.ttf", 9)
F_MAP = font("dejavu/DejaVuSans-Bold.ttf", 9)
F_MAP_S = font("dejavu/DejaVuSans.ttf", 8)
F_MAP_SB = font("dejavu/DejaVuSans-Bold.ttf", 8)
F_OCEAN = font("dejavu/DejaVuSans-Oblique.ttf", 10)
F_CONT = font("dejavu/DejaVuSans-Bold.ttf", 9)
F_FOOT = font("dejavu/DejaVuSans.ttf", 9)
F_FOOT_B = font("dejavu/DejaVuSans-Bold.ttf", 9)

img = Image.new("RGB", (W * S, H * S), BG)
d = ScaledDraw(img)
d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=6)

# ---------- header: EARTH IN FOCUS ----------
d.rectangle([4, 4, W - 5, 76], fill=NAVY)
d.text((24, 8), "EARTH IN FOCUS", font=F_TITLE, fill=(255, 255, 255))
d.text((24, 52), "A DAILY GEOSPATIAL NEWS ATLAS  \u2022  One planet. One day. Connected stories.",
       font=F_SUB, fill=(200, 214, 230))
_hdr_r = "05 DECEMBER 2026  \u2022  SATURDAY"
d.text((1000 - d.textlength(_hdr_r, font=F_SUB_B), 52), _hdr_r, font=F_SUB_B, fill=GOLD)
d.text((1000 - d.textlength("32 STORIES \u2022 6 REGIONS", font=F_SUB_B), 12),
       "32 STORIES \u2022 6 REGIONS", font=F_SUB_B, fill=GOLD)

# ---------- stats strip: 6 numbers, varied across topics ----------
# v4: ref number moved to the far right corner with a clear gap from the
# big number; label lines start lower so nothing touches the number.
STATS = [
    ("12+", "killed in Ukraine attacks overnight", "02"),
    ("$100B", "World Bank goal for poorest nations", "14"),
    ("7", "candidates in Gambia's vote", "04"),
    ("100", "days since Nepal floods; 2,700 displaced", "11"),
    ("26", "killed in Fujian tunnel fire", "03"),
    ("\u224830", "hostages taken at Reko Diq mine", "05"),
]
SX, SY, SW, SH, SG = 16, 82, 160, 48, 7
for i, (num, lab, ref) in enumerate(STATS):
    x = SX + i * (SW + SG)
    col = TERRA if i % 2 == 0 else TEAL
    d.rectangle([x, SY, x + SW, SY + SH], fill=CARD, outline=(210, 205, 190), width=1)
    d.rectangle([x, SY, x + SW, SY + 3], fill=col)
    d.text((x + 10, SY + 6), num, font=F_STAT_N, fill=col)
    for j, ln in enumerate(textwrap.wrap(lab, width=26)[:2]):
        d.text((x + 10, SY + 29 + j * 10), ln, font=F_STAT_L, fill=INK)
    d.text((x + SW - 22, SY + 6), ref, font=F_TAG, fill=MUTED)

# ---------- regions line ----------
d.text((16, 136),
       "REGIONS:  Middle East 7  \u2022  Asia 6  \u2022  Americas 10  \u2022  Europe 4  \u2022  Africa 3  \u2022  World 2",
       font=F_SMALL_B, fill=NAVY)

# ---------- map (real data, equirectangular, square pixels) ----------
# v5: lat range trimmed 76/-54 -> 72/-52 (MH 195 -> 187) to make room
# for the third legend line; no story dot is near the trimmed edges.
MX, MY, MW = 16, 152, 542
LAT_TOP, LAT_BOT = 72.0, -52.0
MH = int(MW * (LAT_TOP - LAT_BOT) / 360.0)  # 195
PXDEG = MW / 360.0

def ll_l(lon, lat):
    return ((lon + 180) * PXDEG, (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * MH)

with open(os.path.join(HERE, "world_countries.geojson")) as fh:
    WORLD = json.load(fh)["features"]

def draw_countries(dr, proj, fill=LAND, outline=LAND_LINE, width=1):
    for feat in WORLD:
        geom = feat["geometry"]
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        for poly in polys:
            for ring in poly:
                pts = [proj(lon, lat) for lon, lat in ring]
                if len(pts) >= 3:
                    dr.polygon(pts, fill=fill, outline=outline)

def halo_text(dr, x, y, text, fnt, fill, halo=(255, 255, 255), anchor_left=True):
    if anchor_left:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            dr.text((x + dx, y + dy), text, font=fnt, fill=halo)
        dr.text((x, y), text, font=fnt, fill=fill)
    else:
        w = dr.textlength(text, font=fnt)
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            dr.text((x - w + dx, y + dy), text, font=fnt, fill=halo)
        dr.text((x - w, y), text, font=fnt, fill=fill)

def centre_text(dr, x, y, text, fnt, fill, halo=None):
    w = dr.textlength(text, font=fnt)
    if halo:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            dr.text((x - w / 2 + dx, y + dy), text, font=fnt, fill=halo)
    dr.text((x - w / 2, y), text, font=fnt, fill=fill)

mlayer = Image.new("RGB", (MW * S, MH * S), OCEAN)
md = ScaledDraw(mlayer)
for lon in range(-150, 151, 30):
    x, _ = ll_l(lon, 0)
    md.line([(x, 0), (x, MH)], fill=GRID, width=1)
for lat in range(-30, 61, 30):
    _, y = ll_l(0, lat)
    md.line([(0, y), (MW, y)], fill=GRID, width=1)
_, eq_y = ll_l(0, 0)
_x = 0
while _x < MW:
    md.line([(_x, eq_y), (min(_x + 7, MW), eq_y)], fill=(90, 130, 170), width=2)
    _x += 12
draw_countries(md, ll_l)
# v5: dashed box showing the area the inset enlarges (Middle East,
# lon 25-67, lat 12-38). Drawn under the dots and labels so it never
# covers them; the legend below the map explains what it means.
def _dashed_rect(dr, x0, y0, x1, y1, fill=(60, 60, 60), seg=6, gap=4):
    def _dash_line(xa, ya, xb, yb):
        import math
        L = math.hypot(xb - xa, yb - ya)
        n = max(1, int(L // (seg + gap)))
        for i in range(n + 1):
            t0 = i * (seg + gap) / L
            t1 = min(1.0, t0 + seg / L)
            if t0 >= 1:
                break
            dr.line([(xa + (xb - xa) * t0, ya + (yb - ya) * t0),
                     (xa + (xb - xa) * t1, ya + (yb - ya) * t1)], fill=fill, width=1)
    _dash_line(x0, y0, x1, y0)
    _dash_line(x1, y0, x1, y1)
    _dash_line(x1, y1, x0, y1)
    _dash_line(x0, y1, x0, y0)

_bx0, _by0 = ll_l(25.0, 38.0)
_bx1, _by1 = ll_l(67.0, 12.0)
_dashed_rect(md, _bx0, _by0, _bx1, _by1)
# graticule labels with white halos so they never blend into the land
for lon in range(-150, 151, 30):
    lab = "0\u00b0" if lon == 0 else f"{abs(lon)}\u00b0{'W' if lon < 0 else 'E'}"
    x, _ = ll_l(lon, 0)
    centre_text(md, x, 4, lab, F_MAP_S, (90, 110, 140), halo=(255, 255, 255))
for lat in (60, 30, 0, -30):
    lab = "0\u00b0" if lat == 0 else f"{abs(lat)}\u00b0{'N' if lat > 0 else 'S'}"
    _, y = ll_l(0, lat)
    halo_text(md, 4, y - 4, lab, F_MAP_S, (90, 110, 140))

def ocean(lon, lat, text):
    x, y = ll_l(lon, lat)
    centre_text(md, x, y, text, F_OCEAN, (74, 102, 128))
ocean(-135, 18, "P A C I F I C   O C E A N")
ocean(-22, -2, "A T L A N T I C   O C E A N")
ocean(65, -18, "I N D I A N   O C E A N")
centre_text(md, MW - 30, eq_y - 12, "EQUATOR", F_MAP_SB, (70, 100, 130))

def continent(lon, lat, text):
    x, y = ll_l(lon, lat)
    centre_text(md, x, y, text, F_CONT, (96, 110, 84), halo=(255, 255, 255))
# v4 audit: NORTH AMERICA moved north (was crowding WASHINGTON);
# SOUTH AMERICA sits on Brazil land (was over the Atlantic);
# EUROPE moved to (8E, 48N), clear of the KYIV label.
continent(-110, 55, "NORTH AMERICA")
continent(-52, -12, "SOUTH AMERICA")
continent(8, 48, "EUROPE")
# v5: AFRICA at (8E, 12N) — clear of the FUJAIRAH label (ends x=362)
# and clear of the dashed Equator line (v4's 2N spot sat on the line).
continent(8, 12, "AFRICA")
continent(95, 52, "ASIA")
continent(134, -25, "AUSTRALIA")

# story dots from TRUE lat/lon. Colours = story category (see legend
# strip below the map): RED conflict & security, BLUE politics &
# government, TEAL disaster & humanitarian.
# 06 Fujairah dot is OFFSHORE: 25.2N 56.6E (18 nm east of Fujairah).
# 05 Reko Diq at 29.05N 62.03E (verified). 01/05/06 cluster, so circles
# are offset with leader lines from their true points.
DOTS = [
    ("01", 56.5, 26.5, RED, 0, 0),
    ("02", 30.52, 50.45, RED, 0, 0),
    ("03", 118.0, 26.0, TEALC, 0, 0),
    ("04", -16.58, 13.45, BLUE, 0, 0),
    ("05", 62.03, 29.05, RED, 34, -16),
    ("06", 56.6, 25.2, RED, 22, 30),
    ("07", -77.0, 38.9, BLUE, 0, 0),
    ("08", 10.2, 36.8, TEALC, 0, 0),
]
# v4 audit: WASHINGTON now BELOW its dot (was left, crowding NORTH
# AMERICA); FUJAIRAH now LEFT of its dot (was below, colliding with the
# INDIAN OCEAN label); every label keeps >=4 px from its dot and from
# any other label.
DOT_LABEL = {
    "01": ("HORMUZ", "left", -16, -2),
    "02": ("KYIV", "above", 0, -22),
    "03": ("FUJIAN", "below", 0, 14),
    "04": ("BANJUL", "above", 0, -22),
    "05": ("REKO DIQ", "above-r", 24, -14),
    "06": ("FUJAIRAH", "left", -16, -3),
    "07": ("WASHINGTON", "below", 0, 14),
    "08": ("TUNIS", "left", -16, -3),
}
for num, lon, lat, col, dx, dy in DOTS:
    if dx or dy:
        x, y = ll_l(lon, lat)
        md.line([(x, y), (x + dx, y + dy)], fill=(60, 60, 60), width=1)
        md.ellipse([x - 3, y - 3, x + 3, y + 3], fill=col)
for num, lon, lat, col, dx, dy in DOTS:
    x, y = ll_l(lon, lat)
    cx, cy = x + dx, y + dy
    md.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=col, outline=(255, 255, 255), width=2)
    tw = md.textlength(num, font=F_MAPNUM)
    md.text((cx - tw / 2, cy - 7), num, font=F_MAPNUM, fill=(255, 255, 255))
    lab, mode, ldx, ldy = DOT_LABEL[num]
    if mode in ("above", "below"):
        centre_text(md, cx + ldx, cy + ldy, lab, F_MAP, NAVY, halo=(255, 255, 255))
    elif mode == "left":
        halo_text(md, cx + ldx, cy + ldy, lab, F_MAP, NAVY, anchor_left=False)
    else:
        halo_text(md, cx + ldx, cy + ldy, lab, F_MAP, NAVY)

# inset: MIDDLE EAST — CLOSER LOOK. v4: narrowed to 140 px so it ends
# at lon -81.7 and no longer covers the west coast of South America
# (v3 ended at lon -71.7 and clipped the Peru/Chile coast). Labels
# re-spaced with real gaps from their dots.
INSET_X, INSET_Y, INSET_W, INSET_H = 8, MH - 112, 140, 106
inset = Image.new("RGB", (INSET_W * S, INSET_H * S), OCEAN)
idraw = ScaledDraw(inset)
IX0, IY0, IW, IH = 3, 18, 134, 84
ILO0, ILO1, ILA0, ILA1 = 25.0, 67.0, 12.0, 38.0
def ill(lon, lat):
    return (IX0 + (lon - ILO0) / (ILO1 - ILO0) * IW,
            IY0 + (ILA1 - lat) / (ILA1 - ILA0) * IH)
inner = Image.new("RGB", (IW * S, IH * S), OCEAN)
ind = ScaledDraw(inner)
def ill_inner(lon, lat):
    return ((lon - ILO0) / (ILO1 - ILO0) * IW,
            (ILA1 - lat) / (ILA1 - ILA0) * IH)
for lon in (30, 40, 50, 60):
    x, _ = ill_inner(lon, 0)
    ind.line([(x, 0), (x, IH)], fill=GRID, width=1)
for lat in (20, 30):
    _, y = ill_inner(0, lat)
    ind.line([(0, y), (IW, y)], fill=GRID, width=1)
draw_countries(ind, ill_inner)
inset.paste(inner, (IX0 * S, IY0 * S))
idraw.rectangle([0, 0, INSET_W - 1, 15], fill=NAVY)
idraw.text((5, 3), "MIDDLE EAST \u2014 CLOSE-UP", font=F_MAP_SB, fill=(255, 255, 255))
for num, lon, lat, col, dx, dy in DOTS:
    if num not in ("01", "05", "06"):
        continue
    x, y = ill(lon, lat)
    if num == "06":
        idraw.line([(x, y), (x, y + 11)], fill=(60, 60, 60), width=1)
        idraw.ellipse([x - 3, y - 3, x + 3, y + 3], fill=col)
        x, y = x, y + 11
    idraw.ellipse([x - 7, y - 7, x + 7, y + 7], fill=col, outline=(255, 255, 255), width=1)
    tw = idraw.textlength(num, font=F_MAPNUM_S)
    idraw.text((x - tw / 2, y - 5), num, font=F_MAPNUM_S, fill=(255, 255, 255))
rx, ry = ill(46.7, 24.6)
idraw.ellipse([rx - 4, ry - 4, rx + 4, ry + 4], fill=(120, 120, 120), outline=(255, 255, 255), width=1)
halo_text(idraw, 92, 50, "HORMUZ", F_MAP_SB, NAVY, anchor_left=False)
centre_text(idraw, 110, 26, "REKO DIQ", F_MAP_SB, NAVY, halo=(255, 255, 255))
centre_text(idraw, 104, 82, "FUJAIRAH", F_MAP_SB, NAVY, halo=(255, 255, 255))
halo_text(idraw, 64, 60, "RIYADH", F_MAP_SB, NAVY, anchor_left=False)
idraw.rectangle([0, 0, INSET_W - 1, INSET_H - 1], outline=NAVY, width=2)
mlayer.paste(inset, (INSET_X * S, INSET_Y * S))

# compass (north arrow, top-right)
_ccx, _ccy = MW - 26, 26
md.ellipse([_ccx - 13, _ccy - 13, _ccx + 13, _ccy + 13], fill=(255, 255, 255), outline=NAVY, width=2)
md.text((_ccx - md.textlength("N", font=F_MAP_SB) / 2, _ccy - 11), "N", font=F_MAP_SB, fill=NAVY)
md.polygon([(_ccx, _ccy - 1), (_ccx - 5, _ccy + 9), (_ccx + 5, _ccy + 9)], fill=NAVY)

# scale bar (0-2000-4000 km, true at equator). v4: "4000 km" is drawn
# left-aligned past the bar end so it cannot touch "2000"; the caption
# sits below the bar with a clear margin to the map edge.
_sbx, _sby = 200, MH - 26
_seg = 2000 / 111.32 * PXDEG
md.rectangle([_sbx, _sby, _sbx + _seg, _sby + 5], fill=NAVY)
md.rectangle([_sbx + _seg, _sby, _sbx + 2 * _seg, _sby + 5], fill=(255, 255, 255), outline=NAVY, width=1)
md.rectangle([_sbx, _sby, _sbx + 2 * _seg, _sby + 5], outline=NAVY, width=1)
centre_text(md, _sbx, _sby - 11, "0", F_MAP_S, NAVY)
centre_text(md, _sbx + _seg, _sby - 11, "2000", F_MAP_S, NAVY)
md.text((_sbx + 2 * _seg + 3, _sby - 11), "4000 km", font=F_MAP_S, fill=NAVY)
md.text((_sbx, _sby + 8), "scale at equator", font=F_MAP_S, fill=MUTED)

img.paste(mlayer, (MX * S, MY * S))
d.rectangle([MX, MY, MX + MW, MY + MH], outline=NAVY, width=3)

# ---------- map legend + projection strip (below the map, full width) ----------
# v5: THREE lines now, completing the 8 standard map elements.
# Line 1 = map title + date + numbered-dot meaning + category colours
#          + country border. Line 2 = what the other symbols mean
#          (dot colour, dashed Equator, dashed inset box, N arrow,
#          offshore 06 dot). Line 3 = projection + basemap source.
# Lines are 14 px apart with real gaps; hero panels still start at
# y=388, so nothing below moves.
LY1 = MY + MH + 6
d.text((16, LY1), "WORLD MAP \u2014 5 DEC 2026 (UTC)", font=F_SMALL_B, fill=NAVY)
_lx = 16 + d.textlength("WORLD MAP \u2014 5 DEC 2026 (UTC)   ", font=F_SMALL_B)
d.ellipse([_lx, LY1 + 1, _lx + 10, LY1 + 11], fill=NAVY)
d.text((_lx + 14, LY1), "01\u201308 = main story", font=F_SMALL_B, fill=INK)
_lx = _lx + 14 + d.textlength("01\u201308 = main story   ", font=F_SMALL_B)
for col, lab in ((RED, "conflict & security"), (BLUE, "politics & government"), (TEALC, "disaster & humanitarian")):
    d.rectangle([_lx, LY1 + 1, _lx + 10, LY1 + 11], fill=col)
    d.text((_lx + 14, LY1), lab, font=F_SMALL, fill=INK)
    _lx += 14 + d.textlength(lab + "   ", font=F_SMALL)
d.line([(_lx, LY1 + 6), (_lx + 12, LY1 + 6)], fill=LAND_LINE, width=2)
d.text((_lx + 15, LY1), "country border", font=F_SMALL, fill=INK)
d.text((16, LY1 + 14),
       "Dot colour = story category (above)  \u2022  Dashed line = Equator  \u2022  Dashed box = area enlarged in the inset  \u2022  N arrow = north  \u2022  06 dot is offshore, 18 nm east of Fujairah",
       font=F_SMALL, fill=INK)
d.text((16, LY1 + 28),
       "Projection: equirectangular  \u2022  Basemap: Natural Earth 110m countries (naturalearthdata.com)  \u2022  Dots from true lat/lon",
       font=F_SMALL, fill=MUTED)

# ---------- right column: Global Connections + What Changed Today ----------
RX, RW = 566, 442
# A. Global Connections — NETWORK DIAGRAM (nodes + links), not a text list.
# v4: rows re-spaced (title 20, A nodes y+52, B nodes y+106) so labels
# never touch the nodes above or below them.
d.rectangle([RX, MY, RX + RW, MY + 120], fill=CARD, outline=(210, 205, 190), width=1)
d.rectangle([RX, MY, RX + RW, MY + 20], fill=TEAL)
d.text((RX + 12, MY + 3), "GLOBAL CONNECTIONS \u2014 links, not proof of cause", font=F_BOX_T, fill=(255, 255, 255))

def gnode(cx, cy, num, col, r=11):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(255, 255, 255), width=2)
    tw = d.textlength(num, font=F_MAPNUM)
    d.text((cx - tw / 2, cy - 7), num, font=F_MAPNUM, fill=(255, 255, 255))

def glink(x1, y1, x2, y2, dashed=False):
    if dashed:
        n = max(1, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 // 9))
        for i in range(n):
            t0 = i / n
            t1 = (i + 0.55) / n
            d.line([(x1 + (x2 - x1) * t0, y1 + (y2 - y1) * t0),
                    (x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1)], fill=(90, 90, 90), width=2)
    else:
        d.line([(x1, y1), (x2, y2)], fill=(90, 90, 90), width=2)

# Row A: Gulf shipping — same sea route
d.text((RX + 12, MY + 25), "A  GULF SHIPPING \u2022 same sea route", font=F_BOX_B, fill=TERRA)
_ay = MY + 52
_ax = [RX + 38, RX + 118, RX + 198, RX + 278]
for i in range(3):
    glink(_ax[i], _ay, _ax[i + 1], _ay)
for cx, (num, lab) in zip(_ax, [("01", "HORMUZ"), ("06", "FUJAIRAH"), ("09", "RIYADH"), ("30", "RED SEA")]):
    gnode(cx, _ay, num, RED)
    centre_text(d, cx, _ay + 15, lab, F_MAP_SB, NAVY)
# Row B: Ukraine (same war) + claim vs account (dashed = contested)
d.text((RX + 12, MY + 82), "B  UKRAINE \u2022 same war", font=F_BOX_B, fill=TERRA)
d.text((RX + 198, MY + 82), "C  CLAIM vs ACCOUNT", font=F_BOX_B, fill=TERRA)
_by = MY + 106
glink(RX + 38, _by, RX + 118, _by)
gnode(RX + 38, _by, "02", RED)
gnode(RX + 118, _by, "20", BLUE)
glink(RX + 234, _by, RX + 314, _by, dashed=True)
gnode(RX + 234, _by, "01", RED)
gnode(RX + 314, _by, "29", RED)
# B. What Changed Today
BY = MY + 128
d.rectangle([RX, BY, RX + RW, MY + MH + 4], fill=CARD, outline=(210, 205, 190), width=1)
d.rectangle([RX, BY, RX + RW, BY + 20], fill=TERRA)
d.text((RX + 12, BY + 3), "WHAT CHANGED TODAY \u2014 5 DEC 2026", font=F_BOX_T, fill=(255, 255, 255))
_changed = [
    ("12", "Hasan executed by firing squad, 1:17 p.m. CT"),
    ("09", "Coalition launches \u201cdecisive\u201d response vs Houthis"),
    ("05", "Reko Diq siege ends; 8 hostages dead"),
]
for j, (num, txt) in enumerate(_changed):
    yy = BY + 22 + j * 13
    d.ellipse([RX + 12, yy, RX + 32, yy + 13], fill=NAVY)
    tw = d.textlength(num, font=F_TAG)
    d.text((RX + 22 - tw / 2, yy + 2), num, font=F_TAG, fill=(255, 255, 255))
    d.text((RX + 38, yy + 2), txt, font=F_BOX_B, fill=INK)

# ---------- scene illustrations (v4: redrawn, detailed editorial scenes,
# one consistent flat-colour style; each scene shows the event itself) ----------
def ill_kyiv(x, y, w, h):
    # night sky, moon, Kyiv skyline with lit windows, dam with spillway,
    # missile streaks, blast glow, river
    d.rectangle([x, y, x + w, y + h * 0.62], fill=(22, 30, 56))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(14, 20, 38))
    for i in range(14):
        sx = x + w * ((i * 37) % 100) / 100.0
        sy = y + h * ((i * 23) % 30) / 100.0
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 240))
    d.ellipse([x + w * 0.80, y + h * 0.06, x + w * 0.90, y + h * 0.22], fill=(235, 230, 200))
    d.ellipse([x + w * 0.83, y + h * 0.08, x + w * 0.90, y + h * 0.22], fill=(22, 30, 56))
    # skyline: buildings with lit windows, kept clear of the blast
    for bx, bw, bh in ((0.02, 0.13, 0.42), (0.17, 0.11, 0.55), (0.30, 0.10, 0.36), (0.78, 0.10, 0.48), (0.90, 0.08, 0.60)):
        d.rectangle([x + w * bx, y + h * (0.62 - bh * 0.62), x + w * (bx + bw), y + h * 0.62], fill=(12, 18, 34))
        for wy in range(2):
            d.rectangle([x + w * (bx + 0.02), y + h * (0.62 - bh * 0.62) + 5 + wy * 14,
                         x + w * (bx + bw - 0.02), y + h * (0.62 - bh * 0.62) + 8 + wy * 14], fill=(232, 178, 44))
    # dam wall with spillway water — wide and clearly readable
    d.polygon([(x + w * 0.62, y + h * 0.28), (x + w * 0.76, y + h * 0.28), (x + w * 0.76, y + h * 0.92),
               (x + w * 0.62, y + h * 0.92)], fill=(128, 118, 100))
    d.rectangle([x + w * 0.62, y + h * 0.28, x + w * 0.76, y + h * 0.35], fill=(90, 110, 140))
    d.line([(x + w * 0.62, y + h * 0.35), (x + w * 0.76, y + h * 0.35)], fill=(200, 190, 170), width=2)
    for wx in (0.65, 0.69, 0.73):
        d.line([(x + w * wx, y + h * 0.35), (x + w * wx, y + h * 0.90)], fill=(150, 190, 220), width=2)
    # blast glow, kept smaller than v4 so the dam and skyline stay readable
    d.ellipse([x + w * 0.40, y + h * 0.26, x + w * 0.54, y + h * 0.48], fill=(240, 120, 30))
    d.ellipse([x + w * 0.44, y + h * 0.31, x + w * 0.50, y + h * 0.43], fill=(250, 200, 60))
    for rx in range(8):
        import math
        a = rx * 3.14159 / 4
        d.line([(x + w * 0.47 + 11 * math.cos(a), y + h * 0.37 + 11 * math.sin(a)),
                (x + w * 0.47 + 19 * math.cos(a), y + h * 0.37 + 19 * math.sin(a))], fill=(250, 180, 40), width=2)
    # missile streaks
    d.line([(x + w * 0.06, y + h * 0.08), (x + w * 0.36, y + h * 0.24)], fill=(255, 220, 120), width=3)
    d.ellipse([x + w * 0.35, y + h * 0.22, x + w * 0.38, y + h * 0.26], fill=(255, 240, 180))
    d.line([(x + w * 0.96, y + h * 0.06), (x + w * 0.78, y + h * 0.22)], fill=(255, 220, 120), width=3)
    d.ellipse([x + w * 0.76, y + h * 0.20, x + w * 0.79, y + h * 0.24], fill=(255, 240, 180))
    # river
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(60, 90, 130))
    d.line([(x + w * 0.10, y + h - 3), (x + w * 0.30, y + h - 3)], fill=(120, 160, 200), width=1)
    d.line([(x + w * 0.60, y + h - 3), (x + w * 0.80, y + h - 3)], fill=(120, 160, 200), width=1)

def ill_mine(x, y, w, h):
    # desert sky, sun, layered mountains with snow caps, mine headframe,
    # conveyor, camp tents, truck, dust
    d.rectangle([x, y, x + w, y + h], fill=(238, 222, 178))
    d.ellipse([x + w * 0.82, y + h * 0.06, x + w * 0.94, y + h * 0.24], fill=(250, 220, 120))
    d.polygon([(x, y + h * 0.58), (x + w * 0.22, y + h * 0.14), (x + w * 0.42, y + h * 0.58)], fill=(176, 138, 92))
    d.polygon([(x + w * 0.16, y + h * 0.26), (x + w * 0.22, y + h * 0.14), (x + w * 0.28, y + h * 0.26)], fill=(245, 240, 225))
    d.polygon([(x + w * 0.34, y + h * 0.58), (x + w * 0.60, y + h * 0.06), (x + w * 0.84, y + h * 0.58)], fill=(150, 112, 72))
    d.polygon([(x + w * 0.54, y + h * 0.20), (x + w * 0.60, y + h * 0.06), (x + w * 0.66, y + h * 0.20)], fill=(245, 240, 225))
    d.rectangle([x, y + h * 0.58, x + w, y + h], fill=(214, 186, 138))
    # conveyor line from the mountain to the headframe
    d.line([(x + w * 0.44, y + h * 0.56), (x + w * 0.58, y + h * 0.44)], fill=(90, 60, 40), width=3)
    # headframe: two legs, cross braces, top wheel, cable
    hx, hy, hs = x + w * 0.60, y + h * 0.30, h * 0.56
    d.line([(hx, hy + hs), (hx + hs * 0.26, hy)], fill=(90, 60, 40), width=4)
    d.line([(hx + hs * 0.52, hy + hs), (hx + hs * 0.26, hy)], fill=(90, 60, 40), width=4)
    d.line([(hx + hs * 0.08, hy + hs * 0.62), (hx + hs * 0.44, hy + hs * 0.62)], fill=(90, 60, 40), width=3)
    d.line([(hx + hs * 0.04, hy + hs * 0.82), (hx + hs * 0.48, hy + hs * 0.82)], fill=(90, 60, 40), width=3)
    d.ellipse([hx + hs * 0.16, hy - 6, hx + hs * 0.36, hy + 6], fill=(120, 70, 40))
    d.line([(hx + hs * 0.26, hy + 4), (hx + hs * 0.26, hy + hs * 0.55)], fill=(60, 40, 30), width=2)
    d.rectangle([hx + hs * 0.16, hy + hs * 0.50, hx + hs * 0.36, hy + hs * 0.62], fill=(140, 90, 50))
    # camp tents + truck
    for tx in (0.05, 0.20, 0.35):
        d.polygon([(x + w * tx, y + h * 0.88), (x + w * (tx + 0.07), y + h * 0.68), (x + w * (tx + 0.14), y + h * 0.88)], fill=(120, 110, 90))
    d.rectangle([x + w * 0.84, y + h * 0.74, x + w * 0.97, y + h * 0.86], fill=(150, 110, 60))
    d.rectangle([x + w * 0.94, y + h * 0.70, x + w * 0.99, y + h * 0.80], fill=(90, 90, 90))
    d.ellipse([x + w * 0.86, y + h * 0.86, x + w * 0.89, y + h * 0.90], fill=(40, 40, 40))
    d.ellipse([x + w * 0.93, y + h * 0.86, x + w * 0.96, y + h * 0.90], fill=(40, 40, 40))
    # dust puffs
    d.ellipse([x + w * 0.44, y + h * 0.80, x + w * 0.54, y + h * 0.88], fill=(230, 210, 170))
    d.ellipse([x + w * 0.52, y + h * 0.76, x + w * 0.60, y + h * 0.84], fill=(230, 210, 170))

def ill_tanker(x, y, w, h):
    # sky, sun, clouds, sea, big tanker with deck structures and
    # containers, fire + smoke, projectile streak, small tugboat
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(186, 214, 236))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(110, 172, 212))
    d.ellipse([x + w * 0.78, y + h * 0.05, x + w * 0.90, y + h * 0.21], fill=(250, 240, 200))
    d.ellipse([x + w * 0.06, y + h * 0.10, x + w * 0.16, y + h * 0.18], fill=(255, 255, 255))
    d.ellipse([x + w * 0.12, y + h * 0.08, x + w * 0.22, y + h * 0.16], fill=(255, 255, 255))
    # hull with bow
    d.polygon([(x + w * 0.06, y + h * 0.58), (x + w * 0.94, y + h * 0.58), (x + w * 0.88, y + h * 0.80),
               (x + w * 0.12, y + h * 0.80)], fill=(150, 40, 30))
    d.rectangle([x + w * 0.06, y + h * 0.58, x + w * 0.94, y + h * 0.62], fill=(120, 30, 25))
    # deck containers
    d.rectangle([x + w * 0.10, y + h * 0.46, x + w * 0.24, y + h * 0.58], fill=(0, 128, 128))
    d.rectangle([x + w * 0.26, y + h * 0.46, x + w * 0.40, y + h * 0.58], fill=(232, 178, 44))
    # bridge tower + funnel
    d.rectangle([x + w * 0.62, y + h * 0.36, x + w * 0.76, y + h * 0.58], fill=(240, 240, 240))
    for wy in range(2):
        d.rectangle([x + w * 0.64, y + h * 0.40 + wy * 8, x + w * 0.74, y + h * 0.45 + wy * 8], fill=(40, 80, 130))
    d.rectangle([x + w * 0.80, y + h * 0.42, x + w * 0.86, y + h * 0.58], fill=(196, 84, 48))
    # fire on deck + smoke plume
    d.ellipse([x + w * 0.42, y + h * 0.30, x + w * 0.56, y + h * 0.58], fill=(240, 120, 30))
    d.ellipse([x + w * 0.46, y + h * 0.38, x + w * 0.52, y + h * 0.54], fill=(250, 200, 60))
    d.ellipse([x + w * 0.46, y + h * 0.14, x + w * 0.58, y + h * 0.30], fill=(90, 90, 90))
    d.ellipse([x + w * 0.52, y + h * 0.04, x + w * 0.64, y + h * 0.18], fill=(120, 120, 120))
    # projectile streak from the upper left
    d.line([(x + w * 0.04, y + h * 0.06), (x + w * 0.40, y + h * 0.34)], fill=(60, 60, 60), width=3)
    d.ellipse([x + w * 0.39, y + h * 0.32, x + w * 0.43, y + h * 0.37], fill=(40, 40, 40))
    # waves + tugboat
    for wy in (0.84, 0.92):
        for wx in range(0, w, 26):
            d.arc([x + wx, y + h * wy, x + wx + 22, y + h * wy + 10], 0, 180, fill=(40, 110, 180), width=2)
    d.polygon([(x + w * 0.88, y + h * 0.86), (x + w * 0.99, y + h * 0.86), (x + w * 0.96, y + h * 0.94),
               (x + w * 0.90, y + h * 0.94)], fill=(232, 120, 30))
    d.rectangle([x + w * 0.91, y + h * 0.80, x + w * 0.96, y + h * 0.86], fill=(255, 255, 255))

def ill_jet(x, y, w, h):
    # sky, clouds, F-16 with delta wings + tail + canopy + contrail,
    # sea below, rescue boat with life ring
    d.rectangle([x, y, x + w, y + h * 0.62], fill=(170, 205, 230))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(110, 175, 210))
    d.ellipse([x + w * 0.80, y + h * 0.06, x + w * 0.92, y + h * 0.20], fill=(250, 240, 200))
    d.ellipse([x + w * 0.08, y + h * 0.12, x + w * 0.18, y + h * 0.20], fill=(255, 255, 255))
    d.ellipse([x + w * 0.14, y + h * 0.10, x + w * 0.24, y + h * 0.18], fill=(255, 255, 255))
    # F-16: nose right, fuselage, delta wing, tail fin, canopy
    d.polygon([(x + w * 0.08, y + h * 0.34), (x + w * 0.88, y + h * 0.26), (x + w * 0.94, y + h * 0.30),
               (x + w * 0.88, y + h * 0.34), (x + w * 0.30, y + h * 0.42)], fill=(52, 84, 130))
    d.polygon([(x + w * 0.42, y + h * 0.30), (x + w * 0.62, y + h * 0.46), (x + w * 0.48, y + h * 0.40)], fill=(40, 70, 110))
    d.polygon([(x + w * 0.34, y + h * 0.32), (x + w * 0.40, y + h * 0.18), (x + w * 0.46, y + h * 0.30)], fill=(40, 70, 110))
    d.ellipse([x + w * 0.66, y + h * 0.24, x + w * 0.78, y + h * 0.31], fill=(30, 50, 80))
    d.line([(x + w * 0.06, y + h * 0.40), (x + w * 0.02, y + h * 0.44)], fill=(255, 255, 255), width=2)
    d.line([(x + w * 0.10, y + h * 0.44), (x + w * 0.02, y + h * 0.50)], fill=(220, 235, 245), width=2)
    # sea waves
    for wy in (0.70, 0.82, 0.94):
        for wx in range(0, w, 20):
            d.arc([x + wx, y + h * wy, x + wx + 16, y + h * wy + 9], 0, 180, fill=(40, 110, 180), width=2)
    # rescue boat: orange hull, white cabin, mast, life ring floating
    d.polygon([(x + w * 0.52, y + h * 0.72), (x + w * 0.86, y + h * 0.72), (x + w * 0.80, y + h * 0.84),
               (x + w * 0.58, y + h * 0.84)], fill=(232, 120, 30))
    d.rectangle([x + w * 0.62, y + h * 0.62, x + w * 0.74, y + h * 0.72], fill=(255, 255, 255))
    d.line([(x + w * 0.68, y + h * 0.52), (x + w * 0.68, y + h * 0.62)], fill=(60, 60, 60), width=2)
    d.ellipse([x + w * 0.16, y + h * 0.80, x + w * 0.26, y + h * 0.92], fill=(232, 120, 30))
    d.ellipse([x + w * 0.19, y + h * 0.83, x + w * 0.23, y + h * 0.89], fill=(110, 175, 210))

def ill_tunnel(x, y, w, h):
    # tunnel interior: arch, ceiling lights, road with dashes, bus,
    # flames + smoke rising to the arch
    d.rectangle([x, y, x + w, y + h], fill=(52, 52, 58))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(70, 70, 76))
    d.arc([x + 4, y + 6, x + w - 4, y + h * 1.30], 180, 360, fill=(180, 180, 180), width=4)
    d.arc([x + 14, y + 16, x + w - 14, y + h * 1.10], 180, 360, fill=(120, 120, 120), width=2)
    for lx in (0.20, 0.50, 0.80):
        d.rectangle([x + w * lx - 4, y + h * 0.14, x + w * lx + 4, y + h * 0.20], fill=(250, 220, 120))
    for dx in range(0, 10):
        d.rectangle([x + w * (0.05 + dx * 0.10), y + h * 0.86, x + w * (0.09 + dx * 0.10), y + h * 0.89], fill=(220, 220, 220))
    # bus on the left
    d.rectangle([x + w * 0.08, y + h * 0.56, x + w * 0.34, y + h * 0.74], fill=(30, 90, 160))
    d.rectangle([x + w * 0.11, y + h * 0.60, x + w * 0.31, y + h * 0.66], fill=(180, 220, 240))
    d.ellipse([x + w * 0.12, y + h * 0.74, x + w * 0.15, y + h * 0.78], fill=(20, 20, 20))
    d.ellipse([x + w * 0.28, y + h * 0.74, x + w * 0.31, y + h * 0.78], fill=(20, 20, 20))
    # flames + glow + smoke on the right — kept inside the arch
    d.ellipse([x + w * 0.56, y + h * 0.40, x + w * 0.86, y + h * 0.74], fill=(240, 120, 20))
    d.polygon([(x + w * 0.62, y + h * 0.72), (x + w * 0.69, y + h * 0.42), (x + w * 0.76, y + h * 0.72)], fill=(250, 190, 40))
    d.polygon([(x + w * 0.73, y + h * 0.72), (x + w * 0.80, y + h * 0.48), (x + w * 0.87, y + h * 0.72)], fill=(250, 200, 60))
    d.ellipse([x + w * 0.64, y + h * 0.22, x + w * 0.74, y + h * 0.34], fill=(100, 100, 100))
    d.ellipse([x + w * 0.71, y + h * 0.14, x + w * 0.81, y + h * 0.26], fill=(130, 130, 130))

def ill_ballot(x, y, w, h):
    # warm background, bunting, ballot box with slot, ballot paper with
    # a checkmark going in, marble tray (Gambia votes with marbles)
    d.rectangle([x, y, x + w, y + h], fill=(238, 224, 186))
    for i, col in enumerate((TERRA, TEAL, GOLD, BLUE, TERRA, TEAL)):
        bx = x + w * (0.06 + i * 0.15)
        d.polygon([(bx, y + h * 0.04), (bx + w * 0.11, y + h * 0.04), (bx + w * 0.055, y + h * 0.16)], fill=col)
    # ballot paper sliding into the slot — kept below the bunting
    d.polygon([(x + w * 0.40, y + h * 0.20), (x + w * 0.58, y + h * 0.20), (x + w * 0.58, y + h * 0.44),
               (x + w * 0.40, y + h * 0.44)], fill=(255, 255, 255), outline=(150, 150, 150))
    d.line([(x + w * 0.44, y + h * 0.34), (x + w * 0.48, y + h * 0.39), (x + w * 0.55, y + h * 0.27)], fill=(0, 150, 80), width=3)
    # box: lid + body + VOTE
    d.rectangle([x + w * 0.16, y + h * 0.42, x + w * 0.84, y + h * 0.52], fill=(90, 40, 140))
    d.rectangle([x + w * 0.44, y + h * 0.44, x + w * 0.56, y + h * 0.50], fill=(40, 30, 60))
    d.rectangle([x + w * 0.20, y + h * 0.52, x + w * 0.80, y + h * 0.90], fill=(120, 60, 180))
    d.text((x + w * 0.36, y + h * 0.64), "VOTE", font=F_BOX_B, fill=(255, 255, 255))
    # marble tray: wooden tray with three marbles
    d.rectangle([x + w * 0.06, y + h * 0.90, x + w * 0.44, y + h * 0.98], fill=(150, 110, 60))
    for mx, col in ((0.12, RED), (0.22, BLUE), (0.32, TEAL)):
        d.ellipse([x + w * mx, y + h * 0.78, x + w * (mx + 0.07), y + h * 0.90], fill=col, outline=(255, 255, 255), width=1)
    d.ellipse([x + w * 0.86, y + h * 0.80, x + w * 0.93, y + h * 0.92], fill=GOLD, outline=(255, 255, 255), width=1)

def ill_podium(x, y, w, h):
    # stage: navy backdrop with stars, speaker silhouette behind a
    # navy podium with gold seal, two microphones, two small flags
    d.rectangle([x, y, x + w, y + h], fill=(205, 218, 232))
    d.rectangle([x, y, x + w, y + h * 0.30], fill=(23, 58, 102))
    for i in range(10):
        sx = x + w * ((i * 31) % 100) / 100.0
        sy = y + h * ((i * 17) % 24) / 100.0
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # flags on poles at both sides
    for fx, cols in ((0.06, ((178, 44, 34), (255, 255, 255))), (0.86, ((0, 128, 128), (232, 178, 44)))):
        d.line([(x + w * fx, y + h * 0.30), (x + w * fx, y + h * 0.78)], fill=(60, 60, 60), width=2)
        for s in range(3):
            d.rectangle([x + w * fx, y + h * (0.30 + s * 0.07), x + w * (fx + 0.08), y + h * (0.37 + s * 0.07)], fill=cols[s % 2])
    # speaker silhouette: head + shoulders
    d.ellipse([x + w * 0.44, y + h * 0.26, x + w * 0.56, y + h * 0.44], fill=(160, 120, 90))
    d.polygon([(x + w * 0.36, y + h * 0.62), (x + w * 0.64, y + h * 0.62), (x + w * 0.60, y + h * 0.44),
               (x + w * 0.40, y + h * 0.44)], fill=(40, 50, 70))
    d.polygon([(x + w * 0.47, y + h * 0.44), (x + w * 0.53, y + h * 0.44), (x + w * 0.50, y + h * 0.52)], fill=(255, 255, 255))
    # microphones
    for mx in (0.42, 0.58):
        d.line([(x + w * mx, y + h * 0.50), (x + w * mx, y + h * 0.62)], fill=(40, 40, 40), width=2)
        d.ellipse([x + w * (mx - 0.02), y + h * 0.46, x + w * (mx + 0.02), y + h * 0.52], fill=(30, 30, 30))
    # podium with gold seal
    d.polygon([(x + w * 0.30, y + h * 0.62), (x + w * 0.70, y + h * 0.62), (x + w * 0.76, y + h * 0.98),
               (x + w * 0.24, y + h * 0.98)], fill=(15, 42, 74))
    d.rectangle([x + w * 0.30, y + h * 0.62, x + w * 0.70, y + h * 0.66], fill=(232, 178, 44))
    d.ellipse([x + w * 0.44, y + h * 0.72, x + w * 0.56, y + h * 0.88], fill=(232, 178, 44))
    d.ellipse([x + w * 0.47, y + h * 0.76, x + w * 0.53, y + h * 0.84], fill=(15, 42, 74))

def ill_boat(x, y, w, h):
    # sky, sun, sea, wooden sailboat with plank lines, life buoy,
    # distant shore
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(175, 208, 232))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(110, 175, 210))
    d.ellipse([x + w * 0.78, y + h * 0.06, x + w * 0.90, y + h * 0.22], fill=(250, 240, 200))
    d.ellipse([x + w * 0.08, y + h * 0.10, x + w * 0.18, y + h * 0.18], fill=(255, 255, 255))
    d.ellipse([x + w * 0.14, y + h * 0.08, x + w * 0.24, y + h * 0.16], fill=(255, 255, 255))
    d.rectangle([x, y + h * 0.52, x + w, y + h * 0.56], fill=(150, 165, 115))
    # hull with plank lines
    d.polygon([(x + w * 0.10, y + h * 0.56), (x + w * 0.90, y + h * 0.56), (x + w * 0.80, y + h * 0.78),
               (x + w * 0.20, y + h * 0.78)], fill=(120, 80, 50))
    d.line([(x + w * 0.14, y + h * 0.64), (x + w * 0.86, y + h * 0.64)], fill=(90, 55, 35), width=2)
    d.line([(x + w * 0.18, y + h * 0.71), (x + w * 0.82, y + h * 0.71)], fill=(90, 55, 35), width=2)
    # mast + sails
    d.line([(x + w * 0.50, y + h * 0.06), (x + w * 0.50, y + h * 0.56)], fill=(90, 60, 40), width=3)
    d.polygon([(x + w * 0.52, y + h * 0.08), (x + w * 0.52, y + h * 0.50), (x + w * 0.84, y + h * 0.50)], fill=(232, 120, 20))
    d.polygon([(x + w * 0.48, y + h * 0.12), (x + w * 0.48, y + h * 0.50), (x + w * 0.26, y + h * 0.50)], fill=(255, 255, 255))
    # waves + life buoy
    for wy in (0.82, 0.92):
        for wx in range(0, w, 20):
            d.arc([x + wx, y + h * wy, x + wx + 16, y + h * wy + 9], 0, 180, fill=(40, 110, 180), width=2)
    d.ellipse([x + w * 0.06, y + h * 0.82, x + w * 0.14, y + h * 0.92], fill=(232, 120, 30))
    d.ellipse([x + w * 0.08, y + h * 0.85, x + w * 0.12, y + h * 0.89], fill=(110, 175, 210))

def pill(x, y, text, fill):
    vw = d.textlength(text, font=F_TAG) + 12
    d.rectangle([x, y, x + vw, y + 14], fill=fill)
    d.text((x + 6, y + 2), text, font=F_TAG, fill=(255, 255, 255))
    return vw

# ---------- 3 HERO panels ----------
# v4 spacing: badge row y+9, illustration y+40..y+100 (60 tall, 10 px side
# margins), headline y+106/123, sub y+141, why y+156, bottom row y+170.
HERO = [
    ("02", "KYIV & KANIV, UKRAINE",
     ["Missiles hit Kyiv", "and Kaniv dam"],
     "12+ killed across Ukraine", "5 DEC 2026 \u2022 Reuters", RED, ill_kyiv,
     "REPORTED", "REGIONAL", "UPDATE \u2022 ONGOING",
    ["Why: missiles hit targets Ukraine cannot intercept."]),
    ("05", "REKO DIQ, PAKISTAN",
     ["Mine siege ends \u2014", "8 hostages killed"],
     "incl. 3 foreign workers", "5 DEC 2026 \u2022 Pakistan govt / AP", RED, ill_mine,
     "OFFICIAL", "REGIONAL", "UPDATE",
    ["Why: 1 Australian, 2 South Africans."]),
    ("06", "FUJAIRAH, UAE",
     ["Tanker hit 18 nm", "off Fujairah"],
     "04:56 UTC \u2014 fire out, all crew safe", "5 DEC 2026 \u2022 UKMTO", RED, ill_tanker,
     "OFFICIAL", "REGIONAL", "NEW",
    ["Why: third tanker hit here in under a day."]),
]
HX, HY, HW, HH, HGAP = 16, 388, 325, 176, 8
for i, (num, loc, head, sub, src, col, ill, valid, scale, status, why) in enumerate(HERO):
    x = HX + i * (HW + HGAP)
    y = HY
    d.rectangle([x, y, x + HW, y + HH], fill=CARD, outline=(200, 200, 190), width=1)
    d.rectangle([x, y, x + HW, y + 4], fill=col)
    # number badge + location + validity pill on row 1
    d.ellipse([x + 10, y + 9, x + 34, y + 33], fill=col)
    tw = d.textlength(num, font=F_BADGE_H)
    d.text((x + 22 - tw / 2, y + 13), num, font=F_BADGE_H, fill=(255, 255, 255))
    d.text((x + 40, y + 13), loc, font=F_LOC, fill=INK)
    pill(x + HW - 10 - (d.textlength(valid, font=F_TAG) + 12), y + 10, valid,
         NAVY if valid == "OFFICIAL" else TEAL)
    # DOMINANT illustration: full-width banner showing the event itself
    ill(x + 10, y + 40, HW - 20, 58)
    # headline below the illustration, full width
    hy = y + 104
    for ln in head:
        d.text((x + 10, hy), ln, font=F_HERO_H, fill=INK)
        hy += 17
    d.text((x + 10, y + 138), sub, font=F_HERO_S, fill=col)
    # one "why" line with NEW factual context
    d.text((x + 10, y + 152), why[0], font=F_WHY, fill=(60, 60, 60))
    d.text((x + 10, y + 166), src, font=F_SRC, fill=MUTED)
    tag = f"{scale} \u2022 {status}"
    d.text((x + HW - d.textlength(tag, font=F_TAG) - 10, y + 166), tag, font=F_TAG, fill=NAVY)

# ---------- 5 SUPPORTING panels ----------
# v4 spacing: badge row y+8, pill row y+33, illustration y+53..y+103
# (50 tall, 7 px side margins), headline y+109/124, why y+141,
# source y+156.
SUPP = [
    ("01", "STRAIT OF HORMUZ", ["F-16 down in Hormuz", "\u2014 pilot rescued"], "5 DEC 2026 \u2022 US CENTCOM", RED, ill_jet,
     "OFFICIAL", "REGIONAL", "UPDATE",
     ["Why: cause unknown \u2014 pilot OK."]),
    ("03", "FUJIAN, CHINA", ["Tunnel truck fire", "kills 26"], "5 DEC 2026 \u2022 CCTV / Reuters", TEALC, ill_tunnel,
     "REPORTED", "NATIONAL", "UPDATE",
     ["Why: all 26 dead were on the bus."]),
    ("04", "GAMBIA", ["Gambia votes", "for president"], "5 DEC 2026 \u2022 Reuters / IEC", BLUE, ill_ballot,
     "OFFICIAL", "NATIONAL", "NEW",
     ["Why: voters cast marbles, not paper."]),
    ("07", "WASHINGTON, US", ["Waltz named", "press secretary"], "5 DEC 2026 \u2022 Reuters", BLUE, ill_podium,
     "REPORTED", "NATIONAL", "NEW",
     ["Why: post vacant since October."]),
    ("08", "TUNISIA", ["Boat sinks off Tunisia", "\u2014 23 dead"], "5 DEC 2026 \u2022 Reuters / AFP", TEALC, ill_boat,
     "REPORTED", "REGIONAL", "UPDATE",
     ["Why: 4 of the dead are children."]),
]
PX, PY, PW, PH, PGAP = 16, 574, 192, 166, 8
for i, (num, loc, head, src, col, ill, valid, scale, status, why) in enumerate(SUPP):
    x = PX + i * (PW + PGAP)
    y = PY
    d.rectangle([x, y, x + PW, y + PH], fill=CARD, outline=(200, 200, 190), width=1)
    d.rectangle([x, y, x + PW, y + 4], fill=col)
    # row 1: badge + location (no pill here, so the headline can never clip)
    d.ellipse([x + 9, y + 8, x + 29, y + 28], fill=col)
    tw = d.textlength(num, font=F_BADGE)
    d.text((x + 19 - tw / 2, y + 12), num, font=F_BADGE, fill=(255, 255, 255))
    d.text((x + 34, y + 11), loc, font=F_LOC, fill=INK)
    # row 2: validity pill left, impact scale + status right
    pill(x + 9, y + 32, valid, NAVY if valid == "OFFICIAL" else TEAL)
    tag = f"{scale} \u2022 {status}"
    d.text((x + PW - d.textlength(tag, font=F_TAG) - 9, y + 34), tag, font=F_TAG, fill=NAVY)
    # illustration: full-width banner showing the event itself
    ill(x + 9, y + 52, PW - 18, 48)
    # headline below the illustration, full width
    hy = y + 106
    for ln in head:
        d.text((x + 9, hy), ln, font=F_HEAD, fill=INK)
        hy += 15
    # one short "why" line with NEW factual context
    d.text((x + 9, y + 138), why[0], font=F_WHY_S, fill=(60, 60, 60))
    d.text((x + 9, y + 152), src, font=F_SRC, fill=MUTED)

# ---------- ALSO TODAY (24 short stories, each with a short source) ----------
# v4: 13 px leading, font capped at 11 (was 12 px leading / 12 pt font),
# columns 28 px apart, so no line touches the next.
AY = 750
d.rectangle([16, AY, 1008, AY + 26], fill=NAVY)
d.text((28, AY + 5), "ALSO TODAY \u2014 24 MORE STORIES", font=F_SEC, fill=(255, 255, 255))
d.text((1008 - d.textlength("TOTAL: 32 STORIES", font=F_SEC) - 28, AY + 5),
       "TOTAL: 32 STORIES", font=F_SEC, fill=GOLD)

ALSO = [
    ("09", "RIYADH", "Coalition launches \u201cdecisive\u201d response vs Houthis", "Reuters"),
    ("10", "PLATEAU, NIGERIA", "At least 30 killed in village attacks", "Reuters"),
    ("11", "NEPAL", "100 days after floods, 2,700 still displaced", "IOM / AP"),
    ("12", "FORT HOOD, US", "Nidal Hasan executed by firing squad", "US Army"),
    ("13", "FUJAIRAH", "Another tanker hit at anchor; 3 crew in hospital", "UKMTO"),
    ("14", "TASHKENT", "World Bank aims for $100B for poorest nations", "Reuters"),
    ("15", "LONDON, UK", "MI6 warns of AI risks to security", "wire reports"),
    ("16", "DOHA, QATAR", "Syria's al-Sharaa speaks at Doha Forum", "wire reports"),
    ("17", "VENEZUELA", "Stones thrown at Machado convoy", "wire reports"),
    ("18", "CALIFORNIA, US", "Trump renames forest after John Wayne", "wire reports"),
    ("19", "CHINA\u2013RUSSIA", "New cross-border rail freight route launches", "wire reports"),
    ("20", "PARIS & LONDON", "France, UK denounce Kremlin disinformation", "wire reports"),
    ("21", "HAVANA, CUBA", "Plane drops leaflets calling for elections", "wire reports"),
    ("22", "ARGENTINA", "OECD cuts 2026 growth forecast to 0.8%", "wire reports"),
    ("23", "BRUSSELS, BELGIUM", "PM calls coalition talks to avoid collapse", "wire reports"),
    ("24", "WASHINGTON, US", "Agency hacks tied to China-linked actors", "wire reports"),
    ("25", "INDIA", "El Ni\u00f1o hits harvests; food prices rise", "wire reports"),
    ("26", "SOUTHERN US", "Tornado threat; heavy snow in the Rockies", "wire reports"),
    ("27", "MARKETS", "S&P 500 and Nasdaq fall; gold rises", "wire reports"),
    ("28", "NEW YORK, US", "Mangione lawyers seek max 25 years", "wire reports"),
    ("29", "TEHRAN, IRAN", "Iran claims F-16 downed by friendly fire [CLAIM]", "wire reports"),
    ("30", "RED SEA", "Shipping faces renewed uncertainty", "wire reports"),
    ("31", "COLORADO, US", "Winter storm hits eastern Colorado", "wire reports"),
    ("32", "OIL", "Brent crude falls to $91.63 a barrel", "Reuters"),
]
ly = AY + 34
ALSO_MAXW = 460  # per column; shrink the font, never overflow the column
for j, (num, loc, txt, src) in enumerate(ALSO):
    col_x = 28 if j < 12 else 516
    row = j % 12
    yy = ly + row * 13
    for fnt, fnt_b in ((F_LIST11, F_LIST11_B), (F_LIST10, F_LIST10_B)):
        rest = f"  {loc} \u2014 {txt}  ({src})"
        total = d.textlength(num + " ", font=fnt_b) + d.textlength(rest, font=fnt)
        if total <= ALSO_MAXW:
            break
    else:
        fnt, fnt_b = F_LIST10, F_LIST10_B
        while txt and d.textlength(num + " ", font=fnt_b) + d.textlength(
                f"  {loc} \u2014 {txt}\u2026  ({src})", font=fnt) > ALSO_MAXW:
            txt = txt[:-1].rstrip()
        rest = f"  {loc} \u2014 {txt}\u2026  ({src})"
    d.text((col_x, yy), num, font=fnt_b, fill=NAVY)
    d.text((col_x + d.textlength(num + " ", font=fnt_b), yy), rest, font=fnt, fill=INK)

# ---------- WHAT TO WATCH NEXT (concrete, not questions) ----------
WY = 948
d.rectangle([16, WY, 1008, WY + 24], fill=NAVY, outline=NAVY, width=1)
d.text((28, WY + 5), "WHAT TO WATCH NEXT", font=F_SMALL_B, fill=GOLD)
_watch = "Gambia results due 6 Dec  \u2022  UKMTO: ships told to transit with caution  \u2022  Kaniv dam and Kyiv power repairs"
d.text((28 + d.textlength("WHAT TO WATCH NEXT   ", font=F_SMALL_B), WY + 5),
       _watch, font=F_SMALL, fill=(255, 255, 255))

# ---------- footer: verified timeline + date rule + labels + sources ----------
# v4: 4 lines, 10 px leading, 9 pt font. The labels/sources line was
# 1125 px wide in the first v4 draft (it ran off the right edge), so
# labels and sources are now on separate lines that both fit.
FY = 978
d.line([(16, FY - 2), (1008, FY - 2)], fill=(180, 180, 170), width=1)
d.text((28, FY),
       "TIMELINE (UTC, verified):  04:56 Tanker hit off Fujairah (UKMTO)  \u2022  08:00 Gambia polls open (IEC)  "
       "\u2022  19:17 Hasan executed, Fort Hood (US Army)",
       font=F_FOOT_B, fill=NAVY)
d.text((28, FY + 10),
       "WHAT COUNTS AS 5 DEC: stories reported or developed on 5 Dec 2026 (UTC). NEW = happened 5 Dec. "
       "UPDATE = earlier event with a 5 Dec development.",
       font=F_FOOT, fill=INK)
d.text((28, FY + 20),
       "Labels: OFFICIAL = from the authority involved  \u2022  REPORTED = reported by outlets  \u2022  "
       "CLAIM = one party's claim, unverified.",
       font=F_FOOT, fill=MUTED)
d.text((28, FY + 30),
       "Sources: Reuters, AP, AFP, BBC, UKMTO, US Army, IOM, IEC, CCTV, wire reports. "
       "AI-assisted summary \u2014 verify via sources.",
       font=F_FOOT, fill=MUTED)

img = img.resize((W, H), Image.LANCZOS)
# v5 sharpness: the contest caps the final at 1024x1024, and v4 already
# renders at 4x supersampling, so the extra clarity here comes from a
# mild unsharp mask after the downscale — edges and small text get
# crisper without halos (radius 1.2, 55%, threshold 2).
img = img.filter(ImageFilter.UnsharpMask(radius=1.2, percent=55, threshold=2))
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
