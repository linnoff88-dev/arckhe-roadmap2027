import io
import re
import unittest
from contextlib import redirect_stdout

from kit import roadmap
from kit.__main__ import main
from kit.dados import ERAS, HORIZONTE, ESCADA, indice, HOJE


def run(*args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = main(list(args))
    return rc, buf.getvalue()


class Dados(unittest.TestCase):
    def test_sete_fases_em_ordem(self):
        self.assertEqual([e["id"] for e in ERAS], ["2022", "2023", "2024", "2025", "2026", "dez2026", "2027"])

    def test_todo_marco_tem_data_e_fonte_https(self):
        for e in ERAS:
            for data, oque, url in e["marcos"]:
                self.assertTrue(data and oque)
                self.assertTrue(url.startswith("https://"), url)

    def test_so_2027_sem_marco_e_e_hipotese(self):
        for e in ERAS:
            if e["id"] == "2027":
                self.assertTrue(e.get("hipotese"))
                self.assertEqual(e["marcos"], [])
            else:
                self.assertTrue(e["marcos"], e["id"])

    def test_niveis_existem_e_nao_descem(self):
        ordem = list(ESCADA)
        niveis = [ordem.index(e["al"]) for e in ERAS]
        self.assertEqual(niveis, sorted(niveis))

    def test_horizonte_2027_2028_2030_com_quem_previu(self):
        self.assertEqual([h["ano"] for h in HORIZONTE], ["2027", "2028", "2030"])
        for h in HORIZONTE:
            self.assertTrue(h["previsoes"] and h["arckhe"] and h["voce"])
            for quem, oque, url in h["previsoes"]:
                self.assertTrue(quem and oque and url.startswith("https://"))

    def test_links_inema_sao_github_io(self):
        for e in ERAS:
            for _, url in e["arckhe"]:
                self.assertRegex(url, r"^https://linnoff88-dev\.github\.io/")

    def test_toda_fase_tem_pergunta_e_proximo(self):
        for e in ERAS:
            self.assertTrue(e["pergunta"].endswith("?"))
            self.assertTrue(len(e["proximo"]) > 20)


class Avaliar(unittest.TestCase):
    def test_nenhum_sim(self):
        r = roadmap.avaliar([False] * 7)
        self.assertEqual(r["ano"], "antes de 2022")
        self.assertEqual(r["seguinte"]["id"], "2022")
        self.assertEqual(r["atras"], indice(HOJE) + 1)

    def test_parou_em_2023(self):
        r = roadmap.avaliar([True, True, False, False, False, False, False])
        self.assertEqual(r["ano"], "2023")
        self.assertEqual(r["seguinte"]["id"], "2024")
        self.assertEqual(r["atras"], 4)

    def test_em_dia_com_dezembro(self):
        r = roadmap.avaliar([True] * 6 + [False])
        self.assertEqual(r["atras"], 0)
        self.assertFalse(r["adiantado"])
        self.assertEqual(r["seguinte"]["id"], "2027")

    def test_tudo_sim_adiantado(self):
        r = roadmap.avaliar([True] * 7)
        self.assertTrue(r["adiantado"])
        self.assertIsNone(r["seguinte"])

    def test_pulo_de_degrau_e_apontado(self):
        r = roadmap.avaliar([True, False, False, True, False, False, False])
        self.assertEqual(r["ano"], "2022")
        self.assertEqual(r["pulos"], ["2025"])

    def test_quantidade_errada(self):
        with self.assertRaises(ValueError):
            roadmap.avaliar([True])


class Cli(unittest.TestCase):
    def test_linha(self):
        rc, out = run("linha")
        self.assertEqual(rc, 0)
        for v in ("Responda", "Produza", "Construa", "Trabalhe", "Opere", "hipótese"):
            self.assertIn(v, out)

    def test_horizonte(self):
        rc, out = run("horizonte")
        self.assertIn("2030", out)
        self.assertIn("Previsão não é fato", out)

    def test_meuano(self):
        rc, out = run("meuano", "--respostas", "sssnnnn")
        self.assertEqual(rc, 0)
        self.assertIn("Você vive em: 2024", out)
        self.assertIn("Próximo passo (2025", out)

    def test_meuano_respostas_invalidas(self):
        import contextlib
        with contextlib.redirect_stderr(io.StringIO()):
            rc, _ = run("meuano", "--respostas", "sx")
        self.assertEqual(rc, 2)

    def test_pedido_tem_7_perguntas(self):
        _, out = run("pedido")
        self.assertEqual(len(re.findall(r"^- (20\d\d|dez/2026|2027\?):", out, re.M)), 7)

    def test_markdown_bate_com_linha_md(self):
        _, out = run("markdown")
        with open("LINHA.md", encoding="utf-8") as f:
            self.assertEqual(f.read(), out, "rode: python3 -m kit markdown > LINHA.md")


if __name__ == "__main__":
    unittest.main()
