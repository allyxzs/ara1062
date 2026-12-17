# ARA 1062 — Urban Mobility Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="ARA 1062 logo">

**A cyan schematic map of transit coverage by zone — lines, stations and the gaps where coverage runs thin.**

Trilingual interface: English by default, with PT/ES selector (preference saved in your browser).

## What it does

- Maps zones you describe (lines, stations, population, area, schematic position) and computes stations per 10k residents and per km².
- Flags coverage gaps below a threshold you set and estimates how many stations each gap zone is missing.
- Clickable schematic map dashboard with a threshold slider; CLI and JSON API for your own city data.
- Python standard library only; everything runs on 127.0.0.1:10620.

## Demo (deterministic, offline)

```console
$ ./bin/ara1062 demo
Urban Mobility Atlas — coverage by zone (schematic)
Lines: Amarela, Azul, Verde, Vermelha · stations: 45 · population: 2,450,000
City coverage: 0.18 stations/10k residents · gap threshold: 0.20/10k
Best covered: Centro · least covered: Periferia Sul

Zone             Lines                 St.   /10k   /km2  Status
Centro           Azul, Vermelha         14   0.78   1.17  ok
Zona Oeste       Amarela                 8   0.27   0.29  ok
Zona Norte       Azul, Verde             9   0.21   0.24  ok
Zona Sul         Verde                   7   0.18   0.21  GAP (needs ~1 more)
Zona Leste       Vermelha                6   0.09   0.11  GAP (needs ~7 more)
Periferia Sul    —                       1   0.02   0.01  GAP (needs ~10 more)

Coverage gaps: Zona Sul, Zona Leste, Periferia Sul

Note: schematic atlas of supplied data — not a geographic map.
```

Example input: [`exemplo/zonas.json`](exemplo/zonas.json) — `./bin/ara1062 atlas exemplo/zonas.json`

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

```console
./bin/ara1062 demo
./bin/ara1062 atlas exemplo/zonas.json
./bin/ara1062 serve
```

Then open <http://127.0.0.1:10620>.

## JSON API

- `GET /api/health` → `{"ok":true,"agente":"ara1062","porta":10620}`
- `GET /api/demo` → demo input + result
- `POST /api/atlas` with `{threshold_per_10k, zones}` (see `exemplo/zonas.json`) → coverage, gaps, best/worst zone

## Tests

```console
make check   # unittest + deterministic chart diff + demo + example
```

## Privacy

Local and private by design: the server binds only to 127.0.0.1, there is no cloud, no account, no telemetry and no external request. Your city data never leaves this machine.

## Honest limits

Schematic, not geographic: positions are illustrative, station counts ignore frequency, capacity, walking distance and transfers, and population is taken as given. A 'gap' is only as meaningful as the threshold and zone boundaries you choose.

> Planning aid only — it does not replace official transit maps, census data or a licensed mobility study.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
