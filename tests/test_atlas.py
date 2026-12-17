import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from mobilidade_atlas.core import atlas, demo_input, grafico_svg
from mobilidade_atlas.server import make_server
from mobilidade_atlas.web import I18N, PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestAtlas(unittest.TestCase):
    def test_demo_coverage_and_gaps(self):
        r = atlas(demo_input())
        self.assertEqual(r["best"], "Centro")
        self.assertEqual(r["worst"], "Periferia Sul")
        self.assertEqual(set(r["gaps"]), {"Zona Sul", "Zona Leste", "Periferia Sul"})
        self.assertEqual(r["total_stations"], 45)
        self.assertEqual(r["lines"], ["Amarela", "Azul", "Verde", "Vermelha"])
        centro = r["zones"][0]
        self.assertAlmostEqual(centro["stations_per_10k"], 0.78, places=2)

    def test_missing_stations_estimate(self):
        r = atlas(demo_input())
        periferia = [z for z in r["zones"] if z["name"] == "Periferia Sul"][0]
        # threshold 0.2/10k x 52 (10k units) = 10.4 -> 11 stations, has 1
        self.assertEqual(periferia["missing_stations"], 10)

    def test_threshold_changes_gaps(self):
        data = demo_input()
        data["threshold_per_10k"] = 0.0
        self.assertEqual(atlas(data)["gaps"], [])
        data["threshold_per_10k"] = 0.8
        self.assertEqual(len(atlas(data)["gaps"]), 6)

    def test_validation(self):
        with self.assertRaises(ValueError):
            atlas({"zones": []})
        bad = demo_input()
        bad["zones"][0]["population"] = 0
        with self.assertRaises(ValueError):
            atlas(bad)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertTrue(grafico_svg().startswith("<svg"))
        self.assertIn("#38e1ff", grafico_svg())


class TestI18n(unittest.TestCase):
    def test_dictionaries_equal_keys(self):
        en = sorted(I18N["en"])
        self.assertEqual(sorted(I18N["pt"]), en)
        self.assertEqual(sorted(I18N["es"]), en)
        self.assertGreaterEqual(len(en), 15)
        for lang in I18N.values():
            self.assertTrue(all(lang.values()))

    def test_page_selector_and_preference(self):
        for frag in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     "localStorage", "ara1062-lang", '|| "en"'):
            self.assertIn(frag, PAGE)

    def test_readmes_cross_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            self.assertIn("README.pt-BR.md", text, name)
            self.assertIn("README.es.md", text, name)
            self.assertIn("assets/demo.gif", text, name)


class TestServer(unittest.TestCase):
    def test_health_demo_atlas(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{port}"
            with urllib.request.urlopen(base + "/api/health") as resp:
                health = json.load(resp)
            self.assertEqual(health, {"ok": True, "agente": "ara1062", "porta": 10620})
            with urllib.request.urlopen(base + "/api/demo") as resp:
                demo = json.load(resp)
            self.assertEqual(len(demo["result"]["zones"]), 6)
            req = urllib.request.Request(
                base + "/api/atlas",
                data=json.dumps(demo_input()).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as resp:
                result = json.load(resp)
            self.assertEqual(result["best"], "Centro")
            with urllib.request.urlopen(base + "/") as resp:
                self.assertIn("Urban Mobility Atlas", resp.read().decode())
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
