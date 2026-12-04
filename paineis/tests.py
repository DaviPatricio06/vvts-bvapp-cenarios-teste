from django.test import TestCase


class RespostaInclusaoPainelTest(TestCase):
    """Verifica a resposta da view de inclusão de painel."""

    def test_responde_200_em_paineis_novo(self):
        resposta = self.client.get("/paineis/novo/")
        self.assertEqual(resposta.status_code, 200)

    def test_usa_template_de_inclusao(self):
        resposta = self.client.get("/paineis/novo/")
        self.assertTemplateUsed(resposta, "paineis/inclusao.html")

    def test_pagina_tem_titulo_incluir_painel(self):
        resposta = self.client.get("/paineis/novo/")
        self.assertContains(resposta, "<h1>Incluir painel</h1>", html=True)
