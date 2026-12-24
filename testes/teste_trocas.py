import unittest
from base import *


class Trocas(unittest.TestCase):
    def pares(self, r, k="possiveis_trocas"):
        return [(x["de"], x["para"]) for x in r[k]]

    def test_troca_automatica_para_cada_modelo_anterior(self):
        for para in (O55, O5, O48):
            self.assertEqual(self.pares(roda([resp(O56), resp(para)])), [(O56, para)])

    def test_troca_com_model_e_a_mao(self):
        for linha in (pessoa(MODEL), pessoa("<local-command-stdout>Set model to `Opus 5.5`</local-command-stdout>"),
                      {"type": "system", "subtype": "local_command", "uuid": uid(), "timestamp": "2026-12-22T10:00:00Z", "content": MODEL}):
            r = roda([resp(O56), linha, resp(O55)])
            self.assertEqual((r["possiveis_trocas"], r["trocas_a_mao"]), ([], 1))

    def test_model_citado_na_conversa_nao_esconde_a_troca(self):
        r = roda([resp(O56), pessoa("li sobre " + MODEL), resp(O55)])
        self.assertEqual((len(r["possiveis_trocas"]), r["trocas_a_mao"]), (1, 0))

    def test_model_antigo_nao_cobre_troca_de_depois(self):
        r = roda([resp(O55), pessoa(MODEL), resp(O56), resp(O56), resp(O5)])
        self.assertEqual((self.pares(r), r["trocas_a_mao"]), ([(O56, O5)], 1))

    def test_subir_de_modelo_nao_e_troca_do_filtro(self):
        self.assertEqual(roda([resp(O55), resp(O56)])["possiveis_trocas"], [])

    def test_evento_oficial_conta_uma_vez_so(self):
        ev = {"type": "system", "subtype": "model_refusal_fallback", "uuid": uid(), "timestamp": "2026-12-22T10:00:00Z", "original_model": O56, "fallback_model": O55}
        r = roda([resp(O56), ev, resp(O55)])
        self.assertEqual((self.pares(r, "trocas_registradas"), r["possiveis_trocas"]), ([(O56, O55)], []))

    def test_troca_registrada_de_agente_auxiliar_vem_marcada(self):
        ev = {"type": "system", "subtype": "model_refusal_fallback", "uuid": uid(), "timestamp": "2026-12-22T10:00:00Z", "original_model": O56, "fallback_model": O55}
        t = cb.relatorio(roda([resp(O56), ev, resp(O55)], sub=True), None, None)
        self.assertIn("Trocas registradas:          1   (1 de agentes auxiliares)", t)
        self.assertIn("(agente auxiliar)", t)
        self.assertNotIn("(1 de agentes auxiliares)", cb.relatorio(roda([resp(O56), ev, resp(O55)]), None, None))

    def test_resposta_de_outro_modelo(self):
        self.assertEqual(self.pares(roda([resp(O55, pedido=O56)]), "outro_modelo"), [(O56, O55)])

    def test_sessoes_diferentes_nao_viram_troca(self):
        self.assertEqual(roda([resp(O56)], [resp(O55)])["possiveis_trocas"], [])

    def test_ajudante_em_outro_modelo_nao_e_troca(self):
        self.assertEqual(roda([resp(O56), resp(O55, isSidechain=True), resp(O56)])["possiveis_trocas"], [])
        self.assertEqual(roda([resp(O56), resp(O55)], sub=True)["possiveis_trocas"], [])

    def test_sufixo_do_modelo_nao_e_troca(self):
        r = roda([resp("claude-opus-5-6[1m]"), resp(O56), resp("claude-opus-5-6-20261221")])
        self.assertEqual((r["respostas"][O56], r["possiveis_trocas"]), (3, []))


if __name__ == "__main__":
    unittest.main()
