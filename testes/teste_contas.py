import contextlib, hashlib, io, os, re, tempfile, unittest
from base import *


class Contas(unittest.TestCase):
    def test_mesma_mensagem_em_varias_linhas_conta_uma(self):
        self.assertEqual(roda([resp(O56, "m1"), resp(O56, "m1"), resp(O56, "m2")])["respostas"][O56], 2)

    def test_sessao_retomada_nao_conta_de_novo(self):
        a, b, e = resp(O56, "r1"), resp(O55, "r2"), erro(AVISO)
        r = roda([a, b, e], [a, b, e])
        self.assertEqual((sum(r["respostas"].values()), len(r["possiveis_trocas"]), len(r["avisos"])), (2, 1, 1))

    def test_agente_auxiliar_aparece_separado(self):
        r = roda([resp(O56), resp(O56, isSidechain=True), resp(O55, isSidechain=True)])
        self.assertEqual((r["sessoes"], r["respostas"][O56], r["respostas_auxiliares"][O56], r["sessoes_por_modelo"][O55]), (1, 2, 1, 0))
        t = cb.relatorio(r, None, None)
        self.assertIn("1 em 1 sessões + 1 de agentes auxiliares", t)
        self.assertIn("0 em 0 sessões + 1 de agentes auxiliares", t)

    def test_periodo(self):
        s = [resp(O56, t="2026-12-20T10:00:00Z"), resp(O56, t="2026-12-22T10:00:00Z"), erro(AVISO, t="2026-12-20T10:00:00Z")]
        r = roda(s, desde=utc("2026-12-21T00:00"))
        self.assertEqual((r["respostas"][O56], len(r["avisos"])), (1, 0))
        self.assertEqual(roda(s, ate=utc("2026-12-21T00:00"))["respostas"][O56], 1)

    def test_linha_quebrada_nao_derruba(self):
        r = roda(['{"type":"assistant", quebrada', "[]", resp(O56)])
        self.assertEqual((r["linhas_ilegiveis"], r["respostas"][O56]), (1, 1))

    def test_pasta_que_e_link(self):
        with tempfile.TemporaryDirectory() as d:
            real = Path(d) / "real"; real.mkdir()
            (real / "s.jsonl").write_text(json.dumps(resp(O56)))
            os.symlink(real, Path(d) / "link")
            self.assertEqual(cb.contar(Path(d) / "link")["respostas"][O56], 1)

    def test_nao_imprime_conversa_e_nao_muda_arquivo(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "s.jsonl"
            f.write_text("\n".join(json.dumps(x) for x in (pessoa("SEGREDO1"), resp(O56, texto="SEGREDO2"), resp(O55, texto="SEGREDO3"), erro(AVISO + " SEGREDO4"))))
            antes = hashlib.sha256(f.read_bytes()).hexdigest()
            for extra in ([], ["--json"]):
                s = io.StringIO()
                with contextlib.redirect_stdout(s):
                    self.assertEqual(cb.main(["--pasta", d, "--dias", "0", *extra]), 0)
                self.assertNotIn("SEGREDO", s.getvalue())
            self.assertEqual(antes, hashlib.sha256(f.read_bytes()).hexdigest())

    def test_sem_pasta_avisa(self):
        with contextlib.redirect_stderr(io.StringIO()) as s:
            self.assertEqual(cb.main(["--pasta", "/nao/existe"]), 2)
        self.assertIn("Não achei", s.getvalue())

    def test_sem_internet(self):
        fonte = (RAIZ / "kit/conta_bloqueios.py").read_text()
        self.assertIsNone(re.search(r"import (socket|urllib|http|requests|subprocess)", fonte))


class Receita(unittest.TestCase):
    """O código de para-quem-usa-api.md, rodado com respostas no formato da documentação (sem chamar a API)."""
    def setUp(self):
        md = (RAIZ / "kit/para-quem-usa-api.md").read_text()
        self.g = {}
        exec(re.search(r"```python\n(# ler_resposta.*?)```", md, re.S).group(1), self.g)

    def test_recusa_com_200(self):
        x = self.g["ler_resposta"]({"model": O56, "content": [], "stop_reason": "refusal", "usage": {},
                                    "stop_details": {"type": "refusal", "category": "bio", "explanation": None}}, O56)
        self.assertEqual((x["recusou"], x["categoria"], x["trocou"], x["cobrada_sem_saida"]), (True, "bio", False, True))

    def test_recusa_sem_categoria(self):
        x = self.g["ler_resposta"]({"model": O56, "content": [], "stop_reason": "refusal", "stop_details": None}, O56)
        self.assertEqual((x["recusou"], x["categoria"], x["cobrada_sem_saida"]), (True, None, False))

    def test_outro_modelo_respondeu(self):
        x = self.g["ler_resposta"]({"model": O55, "stop_reason": "end_turn", "stop_details": None,
                                    "content": [{"type": "fallback", "trigger": {"type": "refusal", "category": "cryptanalysis"}}, {"type": "text", "text": "a"}],
                                    "usage": {"iterations": [{"type": "message", "model": O56}, {"type": "fallback_message", "model": O55}]}}, O56)
        self.assertEqual((x["recusou"], x["trocou"], x["respondeu"], x["categoria"]), (False, True, O55, "cryptanalysis"))

    def test_resposta_normal(self):
        x = self.g["ler_resposta"]({"model": O56, "content": [{"type": "text", "text": "a"}], "stop_reason": "end_turn"}, O56)
        self.assertEqual((x["recusou"], x["trocou"]), (False, False))


if __name__ == "__main__":
    unittest.main()
