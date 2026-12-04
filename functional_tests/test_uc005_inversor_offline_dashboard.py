"""
UC005 - Identificar inversor offline no dashboard

Objetivo: Verificar que inversores offline podem ser identificados visualmente no dashboard.

Requisitos:
- Feature 23842 - Dashboard de indicadores (Epic 23761)
- CA04 (25113) - inversores offline são identificados visualmente de forma destacada

Ator:
- Gestor, Operador de Usina ou Técnico de Manutenção

Pré-condições:
- O ator acessa o dashboard da Usina Solar Alfa.
- INV-01 está online e INV-02 está no estado que o ambiente de teste considera offline.

Dados de teste:
- INV-01: online.
- INV-02: offline, segundo o estado configurado para o teste.
- Outros indicadores permanecem disponíveis.

Resultado esperado (resumo):
O dashboard diferencia visualmente o inversor offline e mantém identificável a qual inversor o status se refere. O critério não define a regra de determinação do estado offline nem a aparência exata do destaque.

Autor: Davi Patricio de Lima

# [FP] - EXIBIR INVERSOR OFFLINE
# ---------------------------------------------------------------

# O ator abre o dashboard.
# O sistema apresenta a lista/status dos inversores da usina.
# O ator localiza INV-02 e verifica um destaque visual que permita distingui-lo
# do INV-01 online [D06].
# O ator confirma que o destaque está associado ao inversor correto.

# [A1] - TODOS OS INVERSORES ONLINE
# ---------------------------------------------------------------

# INV-01 e INV-02 estão online.
# O ator confere que nenhum deles é apresentado como offline.

# [A2] - ESTADO INDEFINIDO OU SEM RESPOSTA
# ---------------------------------------------------------------

# O inversor deixa de responder, mas ainda não há regra acordada para o tempo
# que caracteriza offline. Resultado: NÃO DEFINIDO [D06].

# [RN1] - DESTAQUE VISUAL
# ---------------------------------------------------------------

# O CA requer identificação visual destacada; a forma específica precisa de
# definição para permitir validação uniforme [D06].

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D06] Qual evento ou intervalo sem comunicação caracteriza “offline”? Qual elemento visual deve destacar o inversor (rótulo, ícone, cor ou combinação)?
