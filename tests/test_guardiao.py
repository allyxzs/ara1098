import contextlib, io, json, os, re, sys, threading, unittest
import urllib.request
from http.server import HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from guardiao_agricultura import cli
from guardiao_agricultura.core import (WEIGHTS, analyze, assess_garden,
                                      chart_svg, demo_gardens, level_for,
                                      severity_for)
from guardiao_agricultura.server import Handler
from guardiao_agricultura.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")
I18N_KEYS = ["title", "subtitle", "gardens", "average", "urgent", "area",
             "matrix", "matrixhint", "actions", "ranking", "try", "tryhint",
             "assess", "limits", "score", "dominant", "pests", "soil",
             "drought", "theft", "low", "moderate", "high", "critical",
             "sev_urgent", "sev_planned", "sev_monitor",
             "act_pests_urgent", "act_pests_planned", "act_pests_monitor",
             "act_soil_urgent", "act_soil_planned", "act_soil_monitor",
             "act_drought_urgent", "act_drought_planned", "act_drought_monitor",
             "act_theft_urgent", "act_theft_planned", "act_theft_monitor",
             "ok", "err"]


class TestGuardiao(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_gardens())
        self.assertEqual(s["count"], 5)
        self.assertEqual(s["average_score"], 4.86)
        self.assertEqual(s["average_level"], "moderate")
        self.assertEqual(s["highest"], "Praça Central")
        self.assertEqual(s["highest_score"], 6.6)
        self.assertEqual(s["urgent_actions"], 4)
        self.assertEqual(s["total_area_m2"], 770.0)
        self.assertEqual(s["date"], "2026-12-17")

    def test_weighted_score_and_dominant(self):
        g = assess_garden(demo_gardens()[0])
        self.assertAlmostEqual(sum(WEIGHTS.values()), 1.0)
        self.assertEqual(g["score"], 5.47)
        self.assertEqual(g["level"], "moderate")
        self.assertEqual(g["dominant"], "pests")
        self.assertEqual(g["urgent"], 2)
        self.assertEqual(assess_garden(demo_gardens()[1])["dominant"], "soil")
        self.assertEqual(assess_garden(demo_gardens()[3])["dominant"], "theft")

    def test_levels_and_severity(self):
        self.assertEqual(level_for(2.99), "low")
        self.assertEqual(level_for(3.0), "moderate")
        self.assertEqual(level_for(5.5), "high")
        self.assertEqual(level_for(7.5), "critical")
        self.assertEqual(severity_for(7.0), "urgent")
        self.assertEqual(severity_for(4.5), "planned")
        self.assertEqual(severity_for(4.4), "monitor")

    def test_action_plan_order_and_codes(self):
        g = assess_garden(demo_gardens()[0])
        self.assertEqual([a["code"] for a in g["actions"]],
                         ["pests:urgent", "drought:urgent",
                          "soil:monitor", "theft:monitor"])

    def test_ranking_and_summary(self):
        s = analyze(demo_gardens())
        self.assertEqual([r["name"] for r in s["ranking"]],
                         ["Praça Central", "Beco Verde", "Rooftop Aurora",
                          "Escola Girassol", "Quintal Coletivo"])
        self.assertEqual(s["by_level"], {"high": 2, "low": 1, "moderate": 2})
        self.assertEqual(s["by_dominant"]["drought"], 2)

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        bad = [dict(demo_gardens()[0], risks={"pests": 11, "soil": 1,
                                              "drought": 1, "theft": 1})]
        with self.assertRaises(ValueError):
            analyze(bad)
        bad2 = [dict(demo_gardens()[0], risks={"pests": 1, "soil": 1, "drought": 1})]
        with self.assertRaises(ValueError):
            analyze(bad2)
        with self.assertRaises(ValueError):
            analyze([demo_gardens()[0], demo_gardens()[0]])
        with self.assertRaises(ValueError):
            analyze([dict(demo_gardens()[0], area_m2=0)])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_gardens()), chart_svg(demo_gardens()))
        svg = chart_svg(demo_gardens())
        self.assertIn("Praça Central", svg)
        self.assertIn("#ff8a3d", svg)

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1098-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "#ff8a3d"]:
            self.assertIn(needle, PAGE)
        # equivalent key sets: every UI key appears once per language
        for key in I18N_KEYS:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z_])' + key + r':"', PAGE)), 3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "assets/logo.svg", "10980"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/hortas.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh)["gardens"])["count"], 5)

    def test_cli_languages_and_version(self):
        for lang, needle in [("en", "Urban Agriculture Guardian"),
                             ("pt", "Guardião de Agricultura Urbana"),
                             ("es", "Guardián de Agricultura Urbana")]:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(cli.main(["demo", "--lang", lang]), 0)
            self.assertIn(needle, buf.getvalue())
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(cli.main(["--version"]), 0)
        self.assertEqual(buf.getvalue().strip(), "ara1098 1.0.0")

    def test_api_health_demo_post(self):
        server = HTTPServer(("127.0.0.1", 0), Handler)
        port = server.server_address[1]
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1098", "porta": 10980})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["count"], 5)
            body = json.dumps({"gardens": demo_gardens()}).encode()
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/guardiao",
                                         data=body, method="POST",
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["highest"], "Praça Central")
        finally:
            server.shutdown(); server.server_close()


if __name__ == "__main__":
    unittest.main()
