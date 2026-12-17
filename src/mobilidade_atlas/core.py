"""Urban Mobility Atlas core: map transit coverage by zone.

Input zones carry lines, station count, population and area (plus optional
schematic x/y in 0..100 for the map). Coverage = stations per 10k residents
and per km2; a zone below the threshold is flagged as a coverage gap.
This is a schematic atlas of data you supply — not a geographic map and it
never fetches external data.
"""


def _round2(x):
    return round(float(x) + 0.0, 2)


def validate(data):
    if not isinstance(data, dict) or not data.get("zones"):
        raise ValueError("input must have a non-empty 'zones' list")
    threshold = data.get("threshold_per_10k", 0.2)
    if not isinstance(threshold, (int, float)) or threshold < 0:
        raise ValueError("threshold_per_10k must be a number >= 0")
    for z in data["zones"]:
        if not z.get("name"):
            raise ValueError("zone name must not be empty")
        for field in ("stations", "population", "area_km2"):
            v = z.get(field)
            if not isinstance(v, (int, float)) or v < 0:
                raise ValueError(f"{z['name']}: {field} must be a number >= 0")
        if z["population"] <= 0 or z["area_km2"] <= 0:
            raise ValueError(f"{z['name']}: population and area_km2 must be > 0")
        if not isinstance(z.get("lines", []), list):
            raise ValueError(f"{z['name']}: lines must be a list")
    return threshold


def atlas(data):
    threshold = validate(data)
    zones = []
    lines = set()
    for z in data["zones"]:
        per_10k = z["stations"] / (z["population"] / 10_000)
        per_km2 = z["stations"] / z["area_km2"]
        zone_lines = list(z.get("lines", []))
        lines.update(zone_lines)
        zones.append({
            "name": z["name"],
            "lines": zone_lines,
            "stations": z["stations"],
            "population": z["population"],
            "area_km2": z["area_km2"],
            "x": z.get("x", 50),
            "y": z.get("y", 50),
            "stations_per_10k": _round2(per_10k),
            "stations_per_km2": _round2(per_km2),
            "gap": per_10k < threshold,
            "missing_stations": max(0, int(-(-threshold * z["population"] / 10_000 // 1)) - int(z["stations"]))
            if per_10k < threshold else 0,
        })
    zones.sort(key=lambda z: z["stations_per_10k"], reverse=True)
    total_stations = sum(z["stations"] for z in zones)
    total_population = sum(z["population"] for z in zones)
    return {
        "threshold_per_10k": threshold,
        "zones": zones,
        "lines": sorted(lines),
        "total_stations": total_stations,
        "total_population": total_population,
        "city_stations_per_10k": _round2(total_stations / (total_population / 10_000)),
        "gaps": [z["name"] for z in zones if z["gap"]],
        "best": zones[0]["name"],
        "worst": zones[-1]["name"],
    }


def demo_input():
    return {
        "threshold_per_10k": 0.2,
        "zones": [
            {"name": "Centro", "lines": ["Azul", "Vermelha"], "stations": 14,
             "population": 180_000, "area_km2": 12, "x": 50, "y": 44},
            {"name": "Zona Norte", "lines": ["Azul", "Verde"], "stations": 9,
             "population": 420_000, "area_km2": 38, "x": 50, "y": 14},
            {"name": "Zona Sul", "lines": ["Verde"], "stations": 7,
             "population": 380_000, "area_km2": 34, "x": 42, "y": 76},
            {"name": "Zona Leste", "lines": ["Vermelha"], "stations": 6,
             "population": 650_000, "area_km2": 55, "x": 84, "y": 48},
            {"name": "Zona Oeste", "lines": ["Amarela"], "stations": 8,
             "population": 300_000, "area_km2": 28, "x": 15, "y": 46},
            {"name": "Periferia Sul", "lines": [], "stations": 1,
             "population": 520_000, "area_km2": 70, "x": 72, "y": 88},
        ],
    }


def report(r):
    lines = [
        "Urban Mobility Atlas — coverage by zone (schematic)",
        f"Lines: {', '.join(r['lines'])} · stations: {r['total_stations']} · "
        f"population: {r['total_population']:,}",
        f"City coverage: {r['city_stations_per_10k']:.2f} stations/10k residents · "
        f"gap threshold: {r['threshold_per_10k']:.2f}/10k",
        f"Best covered: {r['best']} · least covered: {r['worst']}",
        "",
        f"{'Zone':<16} {'Lines':<20} {'St.':>4} {'/10k':>6} {'/km2':>6}  Status",
    ]
    for z in r["zones"]:
        status = f"GAP (needs ~{z['missing_stations']} more)" if z["gap"] else "ok"
        lines.append(
            f"{z['name']:<16} {', '.join(z['lines']) or '—':<20} {z['stations']:>4} "
            f"{z['stations_per_10k']:>6.2f} {z['stations_per_km2']:>6.2f}  {status}")
    if r["gaps"]:
        lines += ["", "Coverage gaps: " + ", ".join(r["gaps"])]
    lines += ["", "Note: schematic atlas of supplied data — not a geographic map."]
    return "\n".join(lines)


def grafico_svg(r=None):
    """Deterministic SVG: stations per 10k residents by zone (demo)."""
    if r is None:
        r = atlas(demo_input())
    zones = r["zones"]
    max_v = max((z["stations_per_10k"] for z in zones), default=1) or 1
    width, row_h, top = 880, 64, 96
    height = top + row_h * len(zones) + 56
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" font-family="system-ui,sans-serif">',
        f'<rect width="{width}" height="{height}" fill="#070b12"/>',
        '<text x="40" y="48" fill="#eef4f8" font-size="26" font-weight="700">Stations per 10k residents by zone</text>',
        '<text x="40" y="76" fill="#9db0bd" font-size="15">ARA 1062 Urban Mobility Atlas · demo data · red = coverage gap</text>',
    ]
    for i, z in enumerate(zones):
        y = top + i * row_h
        bw = round(z["stations_per_10k"] / max_v * 520)
        color = "#ff5c5c" if z["gap"] else "#38e1ff"
        parts.append(f'<text x="40" y="{y + 16}" fill="#eef4f8" font-size="16">{z["name"]}</text>')
        parts.append(f'<rect x="40" y="{y + 26}" width="520" height="14" rx="7" fill="#ffffff" opacity="0.09"/>')
        parts.append(f'<rect x="40" y="{y + 26}" width="{bw}" height="14" rx="7" fill="{color}"/>')
        parts.append(f'<text x="580" y="{y + 38}" fill="{color}" font-size="16" font-weight="700">'
                     f'{z["stations_per_10k"]:.2f} /10k · {z["stations"]} stations</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
