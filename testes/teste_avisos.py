import unittest
from base import *


class Avisos(unittest.TestCase):
    def test_acha_o_aviso_do_filtro(self):
        r = roda([resp(O56), erro(AVISO)])
        self.assertEqual((len(r["avisos"]), r["outros_erros"]), (1, 0))

    def test_acha_o_aviso_de_imagem(self):
        self.assertEqual(len(roda([erro("can't respond because safeguards flagged an image in it")])["avisos"]), 1)

    def test_acha_stop_reason_refusal(self):
        self.assertEqual(len(roda([resp(O56, stop="refusal", content=[])])["avisos"]), 1)

    def test_conversa_comum_da_zero(self):
        r = roda([pessoa("oi"), resp(O56), resp(O56)])
        self.assertEqual((r["sessoes"], r["respostas"][O56], r["avisos"], r["possiveis_trocas"]), (1, 2, [], []))

    def test_limite_de_uso_vai_para_outros_erros(self):
        r = roda([erro("You've hit your limit")])
        self.assertEqual((r["avisos"], r["outros_erros"]), ([], 1))

    def test_frase_citada_nao_conta(self):
        r = roda([pessoa("o que é 'safeguards flagged this message'?"),
                  resp(O56, texto="'safeguards flagged' é o aviso do filtro"),
                  resp(O56, content=[{"type": "tool_use", "name": "Write", "input": {"content": AVISO}}]),
                  pessoa([{"type": "tool_result", "content": AVISO + ' "stop_reason":"refusal"'}])])
        self.assertEqual((r["avisos"], r["outros_erros"]), ([], 0))

    def test_sem_troca_registrada_pelo_programa(self):
        r = roda([{"type": "system", "subtype": "model_refusal_no_fallback", "uuid": uid(), "timestamp": "2026-12-22T10:00:00Z", "original_model": O56}])
        self.assertEqual(len(r["avisos"]), 1)


if __name__ == "__main__":
    unittest.main()
