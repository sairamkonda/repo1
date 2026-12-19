# Extract and simplify the Telangana + Andhra Pradesh outlines from Natural Earth (public domain).
# Usage: python3 make_map.py ne_10m_admin_1_states_provinces.geojson assets/map-ts-ap.json
# (the geojson is in github.com/nvkelso/natural-earth-vector, folder geojson)
import json, sys, math
src, out = sys.argv[1], sys.argv[2]
def dp(pts, tol):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy) or 1e-12
    dmax, idx = 0, 0
    for i in range(1, len(pts)-1):
        p = pts[i]
        d = abs(dy*p[0] - dx*p[1] + b[0]*a[1] - b[1]*a[0]) / L
        if d > dmax: dmax, idx = d, i
    if dmax <= tol: return [a, b]
    return dp(pts[:idx+1], tol)[:-1] + dp(pts[idx:], tol)
d = json.load(open(src))
res = {}
for f in d['features']:
    p = f['properties']
    if p.get('admin') == 'India' and p.get('name') in ('Telangana', 'Andhra Pradesh'):
        g = f['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        ring = max((pp[0] for pp in polys), key=len)
        h = len(ring) // 2  # a closed ring: simplify the two halves separately
        s = dp(ring[:h+1], 0.012)[:-1] + dp(ring[h:], 0.012)
        res[p['name']] = [[round(x, 3), round(y, 3)] for x, y in s]
        print(p['name'], len(ring), '->', len(s), file=sys.stderr)
json.dump({"source": "Natural Earth 1:10m admin-1 (public domain), simplified", "shapes": res}, open(out, 'w'), separators=(',', ':'))
