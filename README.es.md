<p align="center"><img src="assets/demo.gif" alt="ARA 1646 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1646 logo" width="120"></p>

# ARA 1646 — Cuaderno de Gráficos de Laboratorio

**Dispersión, línea de tendencia y residuos en papel cuadriculado — privado y sin conexión.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1646/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1646 ajusta una recta de tendencia por mínimos cuadrados a los puntos (x, y) que aportas: pendiente, intercepto, r de Pearson, R², RMSE, residuos por punto, marcas de valores atípicos y predicción.

- Tablero de papel cuadriculado con puntos, recta y tallos de residuo
- Haz clic en una ficha para resaltar su residuo
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo sin conexión determinística

## Interfaz

![ARA 1646](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar.

```bash
./bin/ara1646 demo
./bin/ara1646 analyze exemplo/pontos.json
./bin/ara1646 grafico assets/grafico.svg
./bin/ara1646 serve   # http://127.0.0.1:16460
make check
```

## Demo determinística

```text
ARA 1646 — Graphing Lab Notebook (demo, 2026-12-18)
points 8 · slope 1.9857 · intercept 2.0500 · R² 0.9988 · RMSE 0.1547
largest residual: x=6 y=14.20 residual +0.24
```

## Entrada de ejemplo

Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Ver [`exemplo/`](exemplo/)

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1646","porta":16460}` |
| GET | `/api/demo` | ajuste de la demo determinística |
| POST | `/api/analyze` | ajusta `{"points":[{"x":0,"y":2.1},...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Una recta es un modelo, no la verdad: correlación no es causalidad, extrapolar fuera del rango de x es arriesgado y un valor atípico puede arrastrar el ajuste. No sustituye un curso de estadística ni software profesional de análisis.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
