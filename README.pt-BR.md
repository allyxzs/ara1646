<p align="center"><img src="assets/demo.gif" alt="ARA 1646 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1646 logo" width="120"></p>

# ARA 1646 — Caderno de Gráficos de Laboratório

**Dispersão, linha de tendência e resíduos em papel quadriculado — privado e offline.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1646/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1646 ajusta uma reta de tendência por mínimos quadrados aos pontos (x, y) que você fornece: inclinação, intercepto, r de Pearson, R², RMSE, resíduos por ponto, sinalização de outliers e previsão.

- Prancheta de papel quadriculado com pontos, reta e hastes de resíduo
- Clique num cartão para destacar o resíduo
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística

## Interface

![ARA 1646](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão.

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

## Entrada de exemplo

Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Veja [`exemplo/`](exemplo/)

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1646","porta":16460}` |
| GET | `/api/demo` | ajuste da demo determinística |
| POST | `/api/analyze` | ajusta `{"points":[{"x":0,"y":2.1},...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Uma reta é um modelo, não a verdade: correlação não é causalidade, extrapolar além da faixa de x é arriscado e um outlier pode arrastar o ajuste. Não substitui um curso de estatística nem software profissional de análise.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
