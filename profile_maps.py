"""profile_maps.py - draws the project maps for the GitHub profile from projects.yaml.
Writes two small, hand-built SVGs that follow the viewer's light/dark theme:
  chain_coverage.svg  - which signal-chain stages each project covers
  bandwidth_map.svg   - projects placed by the bandwidth of their main signal
Usage: python profile_maps.py [projects.yaml] [output_dir]   (needs PyYAML)"""
import sys, os, math, yaml
from xml.sax.saxutils import escape as esc

src = sys.argv[1] if len(sys.argv) > 1 else "projects.yaml"
out = sys.argv[2] if len(sys.argv) > 2 else "."
D = yaml.safe_load(open(src)); P, ST, DOM = D["projects"], D["stage_names"], D["domains"]

CSS = """<style>
text{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;fill:#1f2328}
.m{fill:#656d76}.g{stroke:#d0d7de}.e{fill:#eaeef2}.bg{fill:#fff}.h{fill:#fff}
@media (prefers-color-scheme:dark){text{fill:#e6edf3}.m{fill:#8d96a0}.g{stroke:#30363d}.e{fill:#21262d}.bg{fill:#0d1117}.h{fill:#0d1117}}
</style>"""

def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{CSS}'
            f'<rect class="bg" width="{w}" height="{h}"/>' + "".join(body) + "</svg>\n")

def dot(x, y, c, kind, r=9):
    if kind == 2: return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
    if kind == 1: return f'<circle class="h" cx="{x}" cy="{y}" r="{r-1}" stroke="{c}" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="{r/2.6:.1f}" fill="{c}"/>'
    return f'<circle class="e" cx="{x}" cy="{y}" r="3.5"/>'

def legend(y, x0=30):
    b, x = [], x0
    for lab, k in [("core part", 2), ("partly", 1)]:
        b.append(dot(x, y, "#8d96a0", k, 7)); b.append(f'<text x="{x+13}" y="{y+4}" font-size="12">{lab}</text>'); x += 95
    x, y = x0, y + 24
    for d, c in DOM.items():
        b.append(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" rx="2" fill="{c}"/>')
        b.append(f'<text x="{x+12}" y="{y+4}" font-size="12">{esc(d)}</text>'); x += 30 + 6.8*len(d)
    return b

def coverage():
    L, top, row, colw = 265, 70, 30, 92
    W, H = L + colw*len(ST) + 10, top + row*len(P) + 78
    b = []
    for j, s in enumerate(ST):
        x = L + colw*j + colw/2
        b.append(f'<line class="g" x1="{x}" y1="{top-12}" x2="{x}" y2="{top+row*(len(P)-1)+12}" stroke-width="1"/>')
        for k, part in enumerate(s.split("\n")):
            b.append(f'<text x="{x}" y="{24+15*k}" font-size="12.5" text-anchor="middle">{esc(part)}</text>')
    for i, p in enumerate(P):
        y = top + row*i; c = DOM[p["domain"]]
        lab = p["short"] + (" (in progress)" if p["status"] == "progress" else "")
        b.append(f'<text x="{L-14}" y="{y+4.5}" font-size="13" text-anchor="end">{esc(lab)}</text>')
        for j, v in enumerate(p["stages"]):
            b.append(dot(L + colw*j + colw/2, y, c, v))
    b += legend(H - 46)
    return svg(W, H, b)

def bandwidth():
    lanes = list(DOM); L, R, top, lane = 170, 900, 30, 62
    W, H = R + 30, top + lane*len(lanes) + 75
    xmin, xmax = -5.5, 8.5
    X = lambda f: L + (math.log10(f) - xmin) / (xmax - xmin) * (R - L)
    b = [f'<rect x="{X(1e3):.0f}" y="{top-18}" width="{X(10**xmax)-X(1e3):.0f}" height="{lane*len(lanes)+8}" fill="#c05621" opacity="0.07"/>',
         f'<text class="m" x="{(X(1e3)+R)/2:.0f}" y="{top-4}" font-size="12" font-style="italic" text-anchor="middle">next: kHz – MHz signal chains</text>']
    for e, lab in [(-5, "10 µHz"), (-3, "1 mHz"), (-1, "0.1 Hz"), (1, "10 Hz"), (3, "1 kHz"), (5, "100 kHz"), (7, "10 MHz")]:
        x = X(10**e)
        b.append(f'<line class="g" x1="{x:.0f}" y1="{top-18}" x2="{x:.0f}" y2="{top+lane*len(lanes)-10}" stroke-width="1"/>')
        b.append(f'<text x="{x:.0f}" y="{top+lane*len(lanes)+8}" font-size="12" text-anchor="middle">{lab}</text>')
    b.append(f'<text class="m" x="{(L+R)/2:.0f}" y="{top+lane*len(lanes)+30}" font-size="12" text-anchor="middle">signal bandwidth (log scale, approximate)</text>')
    for i, d in enumerate(lanes):
        b.append(f'<text x="{L-12}" y="{top+lane*i+18}" font-size="13" text-anchor="end">{esc(d)}</text>')
    for p in P:
        i = lanes.index(p["domain"]); y = top + lane*i + 14 - 46*p.get("lane_offset", 0)
        x = X(p["bandwidth_hz"]); c = DOM[p["domain"]]
        b.append(dot(x, y, c, 2 if p["status"] == "done" else 1, 8))
        left = p.get("label_side", "right") == "left"
        b.append(f'<text x="{x-14 if left else x+14:.0f}" y="{y+4.5:.0f}" font-size="12.5" text-anchor="{"end" if left else "start"}">{esc(p["short"])}</text>')
    yl = H - 20
    b += [dot(30, yl, "#8d96a0", 2, 7), f'<text x="43" y="{yl+4}" font-size="12">done</text>',
          dot(100, yl, "#8d96a0", 1, 7), f'<text x="113" y="{yl+4}" font-size="12">in progress</text>']
    return svg(W, H, b)

os.makedirs(out, exist_ok=True)
open(os.path.join(out, "chain_coverage.svg"), "w").write(coverage())
open(os.path.join(out, "bandwidth_map.svg"), "w").write(bandwidth())
print("written to", out)
