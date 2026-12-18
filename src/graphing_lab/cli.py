"""CLI: demo | analyze <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]"""
import json,sys
from . import __version__
from .core import analyze, chart_svg, demo, predict
from .server import serve
TITLES={"en":"ARA 1646 — Graphing Lab Notebook (demo, 2026-12-18)",
        "pt":"ARA 1646 — Caderno de Gráficos de Laboratório (demo, 2026-12-18)",
        "es":"ARA 1646 — Cuaderno de Gráficos de Laboratorio (demo, 2026-12-18)"}
def show(fit,lang="en"):
    print(TITLES.get(lang,TITLES["en"]))
    for p in fit["points"]:
        print(f"- x={p['x']:>5.1f} y={p['y']:>6.2f} yhat={p['y_hat']:>7.3f} residual {p['residual']:+.3f}"+(" outlier?" if p["outlier"] else ""))
    w=fit["largest_residual"]
    print(f"points {fit['count']} · slope {fit['slope']:.4f} · intercept {fit['intercept']:.4f} · R² {fit['r2']:.4f} · RMSE {fit['rmse']:.4f}")
    print(f"largest residual: x={w['x']:.0f} y={w['y']:.2f} residual {w['residual']:+.2f}")
    print("prediction x=8:",predict(fit,8))
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    lang="en"
    if "--lang" in args:
        i=args.index("--lang"); lang=args[i+1] if i+1<len(args) else "en"
        args=args[:i]+args[i+2:]
    cmd=args[0] if args else "demo"
    try:
        if cmd in ("--version","version"): print(f"ara1646 {__version__}")
        elif cmd=="demo": show(demo(),lang)
        elif cmd in ("analyze","analisar"):
            if len(args)<2: raise ValueError("usage: ara1646 analyze exemplo/pontos.json")
            with open(args[1],encoding="utf-8") as f: data=json.load(f)
            show(analyze(data["points"] if isinstance(data,dict) else data),lang)
        elif cmd=="grafico":
            out=args[1] if len(args)>1 else "assets/grafico.svg"
            with open(out,"w",encoding="utf-8") as f: f.write(chart_svg())
            print(f"wrote {out}")
        elif cmd=="serve": serve()
        else:
            print("commands: demo | analyze <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]",file=sys.stderr); return 2
    except (ValueError,KeyError,OSError,json.JSONDecodeError) as e:
        print(f"error: {e}",file=sys.stderr); return 1
    return 0
