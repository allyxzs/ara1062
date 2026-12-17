# ARA 1062 — Atlas de Movilidad Urbana

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="ARA 1062 logo">

**Un mapa esquemático cian de la cobertura de transporte por zona — líneas, estaciones y los vacíos donde la cobertura es fina.**

Interfaz trilingüe: inglés por defecto, con selector PT/ES (preferencia guardada en el navegador).

## Qué hace

- Mapea zonas que describes (líneas, estaciones, población, área, posición esquemática) y calcula estaciones por 10 mil habitantes y por km².
- Señala vacíos de cobertura bajo un umbral que defines y estima cuántas estaciones faltan en cada zona.
- Panel con mapa esquemático clicable y control de umbral; CLI y API JSON para los datos de tu ciudad.
- Python solo con biblioteca estándar; todo corre en 127.0.0.1:10620.

## Demo (determinista, sin conexión)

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

Ejemplo de entrada: [`exemplo/zonas.json`](exemplo/zonas.json) — `./bin/ara1062 atlas exemplo/zonas.json`

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```console
./bin/ara1062 demo
./bin/ara1062 atlas exemplo/zonas.json
./bin/ara1062 serve
```

Then open <http://127.0.0.1:10620>.

## API JSON

- `GET /api/health` → `{"ok":true,"agente":"ara1062","porta":10620}`
- `GET /api/demo` → entrada demo + resultado
- `POST /api/atlas` con `{threshold_per_10k, zones}` (ver `exemplo/zonas.json`) → cobertura, vacíos, mejor/peor zona

## Pruebas

```console
make check   # unittest + diff del gráfico determinista + demo + ejemplo
```

## Privacidad

Local y privado por diseño: el servidor escucha solo en 127.0.0.1, sin nube, sin cuenta, sin telemetría y sin peticiones externas. Los datos de tu ciudad nunca salen de esta máquina.

## Límites honestos

Esquemático, no geográfico: posiciones ilustrativas, el conteo de estaciones ignora frecuencia, capacidad, distancia a pie y transbordos, y la población se acepta como dada. Un 'vacío' vale lo que valgan el umbral y los límites de zona que elijas.

> Solo apoyo a la planificación — no reemplaza mapas oficiales de transporte, datos censales ni un estudio de movilidad licenciado.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
