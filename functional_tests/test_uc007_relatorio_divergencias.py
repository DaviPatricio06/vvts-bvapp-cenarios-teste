"""
UC007 - Consultar relatório de divergências por usina e período

Objetivo: Verificar a consulta do relatório de meses/usinas com divergência acima da tolerância e os campos apresentados em cada linha.

Requisitos:
- Feature 23865 - Relatório de divergências (Epic 23763)
- CA01 (24952) - listar meses/usinas em que a divergência ultrapassou a tolerância configurada
- CA02 (24953) - exibir mês/ano, usina, energia medida, energia faturada, diferença absoluta, diferença percentual e status

Ator:
- Gestor ou Tesoureiro (perfis autorizados conforme UC010)

Pré-condições:
- Há dados de geração e faturas para períodos em pelo menos duas usinas.
- Existe uma tolerância configurada para o sistema; seu valor e sua origem precisam ser definidos [D08].
- Os dados de teste permitem distinguir divergência abaixo e acima da tolerância, sem depender do caso limítrofe.

Dados de teste:
- Usinas Solar Alfa e Solar Beta.
- Dois períodos, um com divergência abaixo e outro acima do limite usado no ambiente.
- Valores conhecidos de energia medida e energia faturada.

Resultado esperado (resumo):
O relatório apresenta os meses/usinas cuja divergência supera a tolerância e exibe os sete campos enumerados no CA02. Há uma possível inconsistência: CA01 restringe a listagem às divergências acima da tolerância, enquanto CA02 inclui status “dentro/fora”. O escopo da listagem fica pendente de esclarecimento.

Autor: Davi Patricio de Lima

# [FP] - CONSULTAR RELATÓRIO
# ---------------------------------------------------------------

# O ator acessa o relatório de divergências.
# O sistema exibe os registros conforme a tolerância configurada [D08].
# O ator verifica mês/ano e usina em cada linha.
# O ator verifica energia medida, energia faturada, diferença absoluta,
# diferença percentual e status, conforme CA02.
# O ator compara os dados exibidos com os valores conhecidos da amostra.

# [A1] - DIVERGÊNCIA ABAIXO DA TOLERÂNCIA
# ---------------------------------------------------------------

# Existe um período abaixo do limite configurado.
# CA01 sugere que não deve aparecer; CA02 prevê status dentro/fora.
# Resultado de listagem: NÃO DEFINIDO até esclarecer [D08].

# [A2] - NENHUM PERÍODO ACIMA DA TOLERÂNCIA
# ---------------------------------------------------------------

# Nenhuma usina/período supera o limite.
# Mensagem ou estado vazio não está definido na feature; registrar como
# NÃO DEFINIDO [D08].

# [RN1] - TOLERÂNCIA E CÁLCULO
# ---------------------------------------------------------------

# A regra depende do percentual de tolerância e da fórmula de divergência;
# ambos precisam de definição para formar uma expectativa numérica [D08].

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D08] O relatório lista só divergências acima da tolerância ou todas as faturas? Como se calcula a diferença percentual, qual energia é a base e quem define a tolerância?
