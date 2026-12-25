#!/usr/bin/env python3
"""Figures for the Erdos #713 partial result.
Generated on chengdu with the Python standard library and system librsvg/libcairo.
Only integers are used for the mathematical data; floats appear only for pixel placement.
"""
import ctypes
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(ROOT, "figures")
os.makedirs(FIG_DIR, exist_ok=True)


def render_svg_to_png(svg_path: str, png_path: str, scale: float = 2.0) -> None:
    rsvg_lib = ctypes.CDLL("librsvg-2.so.2")
    cairo_lib = ctypes.CDLL("libcairo.so.2")

    class RsvgDimensionData(ctypes.Structure):
        _fields_ = [
            ("width", ctypes.c_int),
            ("height", ctypes.c_int),
            ("em", ctypes.c_double),
            ("ex", ctypes.c_double),
        ]

    rsvg_lib.rsvg_handle_new_from_file.argtypes = [ctypes.c_char_p, ctypes.POINTER(ctypes.c_void_p)]
    rsvg_lib.rsvg_handle_new_from_file.restype = ctypes.c_void_p
    rsvg_lib.rsvg_handle_get_dimensions.argtypes = [ctypes.c_void_p, ctypes.POINTER(RsvgDimensionData)]
    rsvg_lib.rsvg_handle_render_cairo.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
    rsvg_lib.rsvg_handle_render_cairo.restype = ctypes.c_bool
    cairo_lib.cairo_image_surface_create.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int]
    cairo_lib.cairo_image_surface_create.restype = ctypes.c_void_p
    cairo_lib.cairo_create.argtypes = [ctypes.c_void_p]
    cairo_lib.cairo_create.restype = ctypes.c_void_p
    cairo_lib.cairo_scale.argtypes = [ctypes.c_void_p, ctypes.c_double, ctypes.c_double]
    cairo_lib.cairo_surface_write_to_png.argtypes = [ctypes.c_void_p, ctypes.c_char_p]
    cairo_lib.cairo_surface_write_to_png.restype = ctypes.c_int
    cairo_lib.cairo_destroy.argtypes = [ctypes.c_void_p]
    cairo_lib.cairo_surface_destroy.argtypes = [ctypes.c_void_p]

    err = ctypes.c_void_p()
    handle = rsvg_lib.rsvg_handle_new_from_file(svg_path.encode("utf-8"), ctypes.byref(err))
    if not handle:
        raise RuntimeError(f"Failed to load SVG: {svg_path}")
    dims = RsvgDimensionData()
    rsvg_lib.rsvg_handle_get_dimensions(handle, ctypes.byref(dims))
    w = int(round(dims.width * scale))
    h = int(round(dims.height * scale))
    surface = cairo_lib.cairo_image_surface_create(0, w, h)
    cr = cairo_lib.cairo_create(surface)
    cairo_lib.cairo_scale(cr, scale, scale)
    ok = rsvg_lib.rsvg_handle_render_cairo(handle, cr)
    if not ok:
        raise RuntimeError("rsvg_handle_render_cairo failed")
    status = cairo_lib.cairo_surface_write_to_png(surface, png_path.encode("utf-8"))
    cairo_lib.cairo_destroy(cr)
    cairo_lib.cairo_surface_destroy(surface)
    if status != 0:
        raise RuntimeError(f"cairo_surface_write_to_png failed with status {status}")



HUB = "#c0392b"
SPOKE = "#2c3e50"
EDGE = "#7f8c8d"
SMALL = "#2980b9"


def k2s(out, hx, hy, s, role_root, label, root_x=None, vertical=False):
    """Draw K₂,ₛ. Hubs are red squares, spokes dark circles.
    role_root: 'hub' or 'spoke' tells which side the shared root r lies on.
    The root is placed at (root_x, hy) and drawn larger with a gold ring."""
    pass


def panel_title(out, x, y, text, sub=None, ok=True):
    col = "#1e8449" if ok else "#a93226"
    out.append(f'<text x="{x}" y="{y}" font-size="17" font-weight="bold" fill="{col}">{text}</text>')
    if sub:
        out.append(f'<text x="{x}" y="{y+20}" font-size="13" fill="#333">{sub}</text>')


def node(out, x, y, kind, root=False):
    if root:
        out.append(f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="#d4ac0d" stroke-width="4"/>')
    if kind == "hub":
        out.append(f'<rect x="{x-8}" y="{y-8}" width="16" height="16" fill="{HUB}"/>')
    else:
        out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{SPOKE}"/>')


def line(out, x1, y1, x2, y2, col=EDGE):
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2"/>')


def fan_hub(out, rx, ry, s, dx, spread, root=True):
    """K₂,ₛ with root r as one hub at (rx, ry); other hub at (rx+dx, ry); spokes between."""
    ox = rx + dx
    node(out, ox, ry, "hub")
    ys = [ry - spread + (2 * spread) * i / max(1, s - 1) for i in range(s)]
    sx = rx + dx / 2 + (40 if dx > 0 else -40)
    for y in ys:
        line(out, rx, ry, sx, y)
        line(out, ox, ry, sx, y)
        node(out, sx, y, "spoke")
    node(out, rx, ry, "hub", root)


def fan_spoke(out, rx, ry, s, dx, spread):
    """K₂,ₛ with root r as one spoke at (rx, ry); two hubs above/below to the side."""
    hx = rx + dx
    h1 = (hx, ry - spread)
    h2 = (hx, ry + spread)
    others = s - 1
    sx = rx + dx / 2
    ys = [ry - spread * 0.55 + (spread * 1.1) * i / max(1, others - 1) for i in range(others)] if others > 1 else [ry]
    for (x, y) in (h1, h2):
        line(out, rx, ry, x, y)
    for y in ys:
        for (x, yy) in (h1, h2):
            line(out, sx + (dx * 0.35), y, x, yy)
        node(out, sx + dx * 0.35, y, "spoke")
    node(out, *h1, "hub")
    node(out, *h2, "hub")
    node(out, rx, ry, "spoke", True)


def figure_blocks():
    W, H = 1200, 760
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="DejaVu Sans, sans-serif">',
           f'<rect width="{W}" height="{H}" fill="white"/>',
           '<text x="30" y="36" font-size="21" font-weight="bold">Erdős #713 partial: block configurations covered by Theorem 1, and two excluded ones</text>',
           '<text x="30" y="60" font-size="13" fill="#333">Red squares: hubs (side of size 2 of K₂,ₛ). Dark circles: spokes. Gold ring: the common vertex r of the large blocks.</text>']
    # panel A: three C4 at one vertex, t=2, plus paths
    panel_title(out, 30, 100, "Covered: three C₄ blocks at one vertex (t = 2)", "three pendant edges; in C₄ the two sides may be named freely")
    rx, ry = 110, 240
    for cy, fx in ((160, 300), (240, 340), (320, 300)):
        for yy in (cy - 24, cy + 24):
            line(out, rx, ry, fx - 55, yy)
            line(out, fx, cy, fx - 55, yy)
            node(out, fx - 55, yy, "spoke")
        node(out, fx, cy, "hub")
    node(out, rx, ry, "hub", True)
    # pendant path
    line(out, 340, 240, 385, 240); node(out, 385, 240, "spoke")
    line(out, 385, 240, 430, 240); node(out, 430, 240, "hub")
    line(out, 300, 320, 300, 352); node(out, 300, 352, "spoke")
    out.append('<text x="30" y="345" font-size="13" fill="#333">|V| = 13, |E| = 15 in the certificate embedding</text>')

    # panel B: two K23 at a hub, t=3, with C4 attached
    panel_title(out, 620, 100, "Covered: two K₂,₃ blocks sharing a hub (t = 3)", "C₄ blocks and edges may attach anywhere")
    rx, ry = 760, 230
    fan_hub(out, rx, ry, 3, 170, 55)
    fan_hub(out, rx, ry, 3, -150, 55)
    # attach a C4 at the right other hub
    hx = rx + 170
    line(out, hx, ry, hx + 50, ry - 30); line(out, hx, ry, hx + 50, ry + 30)
    line(out, hx + 50, ry - 30, hx + 95, ry); line(out, hx + 50, ry + 30, hx + 95, ry)
    node(out, hx + 50, ry - 30, "spoke"); node(out, hx + 50, ry + 30, "spoke"); node(out, hx + 95, ry, "hub")
    out.append('<text x="620" y="345" font-size="13" fill="#333">hub role: r is on the side of size 2 in every large block</text>')

    # panel C: two K23 sharing a spoke
    panel_title(out, 30, 400, "Covered: two K₂,₃ blocks sharing a spoke (t = 3)", "spoke role: r is on the side of size s in every large block")
    rx, ry = 290, 540
    fan_spoke(out, rx, ry, 3, 170, 70)
    fan_spoke(out, rx, ry, 3, -170, 70)
    out.append('<text x="30" y="665" font-size="13" fill="#333">the spoke case is the new counting step (total codegree excess)</text>')

    # panel D: excluded
    panel_title(out, 620, 400, "Not covered: chain, and hub-to-spoke gluing", "large blocks share no vertex in one common role", ok=False)
    # chain of three K23
    y = 500
    xs = [660, 760, 860, 960]
    for i in range(3):
        a, b = xs[i], xs[i + 1]
        midx = (a + b) / 2
        for yy in (y - 28, y + 28):
            line(out, a, y, midx, yy); line(out, b, y, midx, yy)
            node(out, midx, yy, "spoke")
        node(out, a, y, "hub"); node(out, b, y, "hub")
    out.append('<text x="660" y="560" font-size="13" fill="#333">chain of three K₂,₃: consecutive blocks share a hub, no common vertex</text>')
    # hub to spoke
    y2 = 640
    a, b = 700, 820
    midx = 760
    for yy in (y2 - 30, y2 + 30):
        line(out, a, y2, midx, yy); line(out, b, y2, midx, yy)
        node(out, midx, yy, "spoke")
    node(out, a, y2, "hub")
    # second K23 where b is a spoke: hubs above/below right
    for hy in (y2 - 45, y2 + 45):
        line(out, b, y2, 900, hy)
        node(out, 900, hy, "hub")
    line(out, 900, y2 - 45, 950, y2); line(out, 900, y2 + 45, 950, y2)
    node(out, 950, y2, "spoke")
    node(out, b, y2, "spoke")
    out.append('<text x="660" y="715" font-size="13" fill="#333">two K₂,₃ glued hub-to-spoke: shared vertex is a hub on the left, a spoke on the right</text>')
    out.append('<text x="30" y="740" font-size="12" fill="#555">Schematic drawings; the proof and the exact checks are in SUBMISSION_DRAFT.md and checks/witness.py.</text>')
    out.append('</svg>')
    p = os.path.join(FIG_DIR, "block_configurations.svg")
    open(p, "w").write("\n".join(out))
    render_svg_to_png(p, p[:-4] + ".png")


def figure_threshold():
    W, H = 1000, 620
    L, R, T, B = 90, 960, 90, 540
    tmax = 40
    smax = 40
    def X(t): return L + (R - L) * (t - 2) / (tmax - 2)
    def Y(s): return B - (B - T) * (s - 1) / (smax - 1)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="DejaVu Sans, sans-serif">',
           f'<rect width="{W}" height="{H}" fill="white"/>',
           '<text x="30" y="36" font-size="20" font-weight="bold">Large-block cutoff: K₂,ₛ is large exactly when 16(s−1) &gt; 9(t−1)</text>',
           '<text x="30" y="60" font-size="13" fill="#333">Large blocks must share one vertex r in one common role. Blocks on or below the cutoff may attach anywhere.</text>']
    for t in range(2, tmax + 1):
        for s in range(2, smax + 1):
            if s > t:
                continue
            large = 16 * (s - 1) > 9 * (t - 1)
            col = "#c0392b" if large else "#2980b9"
            out.append(f'<circle cx="{X(t):.1f}" cy="{Y(s):.1f}" r="4" fill="{col}"/>')
    # cutoff curve s-1 = 9(t-1)/16
    pts = []
    for i in range(0, 381):
        t = 2 + (tmax - 2) * i / 380
        s = 1 + 9 * (t - 1) / 16
        pts.append(f'{X(t):.1f},{Y(s):.1f}')
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#555" stroke-width="1.5" stroke-dasharray="6,4"/>')
    # diagonal s = t
    out.append(f'<line x1="{X(2):.1f}" y1="{Y(2):.1f}" x2="{X(tmax):.1f}" y2="{Y(tmax):.1f}" stroke="#999" stroke-width="1"/>')
    # axes
    out.append(f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="#000"/>')
    out.append(f'<line x1="{L}" y1="{T}" x2="{L}" y2="{B}" stroke="#000"/>')
    for t in range(2, tmax + 1, 2):
        out.append(f'<text x="{X(t):.1f}" y="{B+20}" font-size="12" text-anchor="middle">{t}</text>')
    for s in range(1, smax + 1, 4):
        out.append(f'<text x="{L-10}" y="{Y(s)+4:.1f}" font-size="12" text-anchor="end">{s}</text>')
    out.append(f'<text x="{(L+R)/2}" y="{B+45}" font-size="14" text-anchor="middle">t = largest block parameter</text>')
    out.append(f'<text x="25" y="{(T+B)/2}" font-size="14" text-anchor="middle" transform="rotate(-90 25 {(T+B)/2})">s = block parameter of K_{{2,s}}</text>')
    # highlight t=17, s=10 and s=11
    out.append(f'<circle cx="{X(17):.1f}" cy="{Y(10):.1f}" r="9" fill="none" stroke="#000" stroke-width="2"/>')
    out.append(f'<circle cx="{X(17):.1f}" cy="{Y(11):.1f}" r="9" fill="none" stroke="#000" stroke-width="2"/>')
    lx, ly = X(18.5), Y(4)
    out.append(f'<rect x="{lx-6:.1f}" y="{ly-15:.1f}" width="372" height="21" fill="white" fill-opacity="0.92"/>')
    out.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="12">t = 17: s = 10 on the cutoff (not large), s = 11 large</text>')
    # legend
    out.append(f'<circle cx="{L+20}" cy="{T+15}" r="5" fill="#c0392b"/><text x="{L+32}" y="{T+20}" font-size="13">large block: must contain r in one common role</text>')
    out.append(f'<circle cx="{L+20}" cy="{T+37}" r="5" fill="#2980b9"/><text x="{L+32}" y="{T+42}" font-size="13">not large: may attach at any vertex</text>')
    out.append(f'<line x1="{L+14}" y1="{T+58}" x2="{L+28}" y2="{T+58}" stroke="#555" stroke-width="1.5" stroke-dasharray="6,4"/><text x="{L+32}" y="{T+63}" font-size="13">cutoff s − 1 = 9(t − 1)/16</text>')
    out.append('</svg>')
    p = os.path.join(FIG_DIR, "large_block_cutoff.svg")
    open(p, "w").write("\n".join(out))
    render_svg_to_png(p, p[:-4] + ".png")


if __name__ == "__main__":
    figure_blocks()
    figure_threshold()
    print("figures written to", FIG_DIR)
