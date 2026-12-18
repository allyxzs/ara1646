import json,os,re,sys,threading,unittest,urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from graphing_lab.core import analyze,chart_svg,demo,predict,DEMO_POINTS
from graphing_lab.web import PAGE
from graphing_lab.server import make_server
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo_fit(self):
        f=demo(); self.assertEqual(f["count"],8)
        self.assertAlmostEqual(f["slope"],1.985714,places=5)
        self.assertAlmostEqual(f["intercept"],2.05,places=5)
        self.assertGreater(f["r2"],0.99); self.assertGreater(f["r"],0.99)
    def test_perfect_line(self):
        f=analyze([{"x":0,"y":1},{"x":2,"y":5},{"x":4,"y":9}])
        self.assertEqual((f["slope"],f["intercept"],f["r2"],f["rmse"]),(2.0,1.0,1.0,0.0))
    def test_residuals_sum_zero(self):
        self.assertAlmostEqual(sum(p["residual"] for p in demo()["points"]),0,places=5)
    def test_validation(self):
        for bad in ([{"x":1,"y":1}],[{"x":1,"y":1},{"x":1,"y":2}],[{"x":"a","y":1},{"x":2,"y":2}],"no"):
            with self.assertRaises(ValueError): analyze(bad)
    def test_predict_extrapolation(self):
        f=demo(); self.assertFalse(predict(f,4)["extrapolation"]); self.assertTrue(predict(f,99)["extrapolation"])
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(),chart_svg()); self.assertIn("R²",chart_svg())
    def test_example_matches_demo(self):
        with open(os.path.join(ROOT,"exemplo/pontos.json")) as fh: data=json.load(fh)
        self.assertEqual(analyze(data["points"])["slope"],demo()["slope"])
class I18n(unittest.TestCase):
    def test_page_trilingual(self):
        self.assertIn('data-lang="en"',PAGE); self.assertIn('data-lang="pt"',PAGE); self.assertIn('data-lang="es"',PAGE)
        self.assertIn('localStorage.getItem("ara1646-lang")||"en"',PAGE)
        m=re.search(r"const I18N=(\{.*\});\nlet lang",PAGE,re.S); self.assertIsNotNone(m)
        d=json.loads(m.group(1)); self.assertEqual(set(d),{"en","pt","es"})
        self.assertEqual(set(d["en"]),set(d["pt"])); self.assertEqual(set(d["en"]),set(d["es"]))
    def test_readmes_link(self):
        for fn in ("README.md","README.pt-BR.md","README.es.md"):
            with open(os.path.join(ROOT,fn),encoding="utf-8") as fh: txt=fh.read()
            for other in ("README.md","README.pt-BR.md","README.es.md"): self.assertIn(other,txt)
class Server(unittest.TestCase):
    def test_health_demo_post(self):
        srv=make_server(0); port=srv.server_address[1]
        th=threading.Thread(target=srv.serve_forever,daemon=True); th.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r),{"ok":True,"agente":"ara1646","porta":16460})
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/analyze",data=json.dumps({"points":DEMO_POINTS}).encode(),headers={"Content-Type":"application/json"})
            with urllib.request.urlopen(req) as r: self.assertEqual(json.load(r)["count"],8)
        finally: srv.shutdown(); srv.server_close()
if __name__=="__main__": unittest.main()
