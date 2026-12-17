# ARA 1062 — Atlas de Mobilidade Urbana

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="72" alt="ARA 1062 logo">

**Um mapa esquemático ciano da cobertura de transporte por zona — linhas, estações e os vazios onde a cobertura é fina.**

Interface trilíngue: inglês como padrão, com seletor PT/ES (preferência salva no navegador).

## O que faz

- Mapeia zonas que você descreve (linhas, estações, população, área, posição esquemática) e calcula estações por 10 mil habitantes e por km².
- Sinaliza vazios de cobertura abaixo de um limiar que você define e estima quantas estações faltam em cada zona.
- Painel com mapa esquemático clicável e controle de limiar; CLI e API JSON para os dados da sua cidade.
- Python só com biblioteca padrão; tudo roda em 127.0.0.1:10620.

## Demo (determinística, offline)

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

Exemplo de entrada: [`exemplo/zonas.json`](exemplo/zonas.json) — `./bin/ara1062 atlas exemplo/zonas.json`

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```console
./bin/ara1062 demo
./bin/ara1062 atlas exemplo/zonas.json
./bin/ara1062 serve
```

Then open <http://127.0.0.1:10620>.

## API JSON

- `GET /api/health` → `{"ok":true,"agente":"ara1062","porta":10620}`
- `GET /api/demo` → entrada demo + resultado
- `POST /api/atlas` com `{threshold_per_10k, zones}` (veja `exemplo/zonas.json`) → cobertura, vazios, melhor/pior zona

## Testes

```console
make check   # unittest + diff do gráfico determinístico + demo + exemplo
```

## Privacidade

Local e privado por desenho: o servidor escuta só em 127.0.0.1, sem nuvem, sem conta, sem telemetria e sem requisições externas. Os dados da sua cidade nunca saem desta máquina.

## Limites honestos

Esquemático, não geográfico: posições ilustrativas, contagem de estações ignora frequência, capacidade, distância a pé e baldeações, e a população é aceita como dada. Um 'vazio' só vale o limiar e os limites de zona que você escolher.

> Apenas apoio ao planejamento — não substitui mapas oficiais de transporte, dados censitários nem estudo de mobilidade licenciado.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
