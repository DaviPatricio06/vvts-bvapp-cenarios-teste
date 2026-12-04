"""
UC003 - Visualizar dashboard e tempo de carregamento

Objetivo: Verificar a apresentação do dashboard com a geração atual, o status dos inversores e os indicadores de desempenho da usina.

Requisitos:
- Feature 23842 - Dashboard de indicadores (Epic 23761)
- CA01 (25110) - exibir métricas de geração atual, status de cada inversor e indicadores de desempenho da usina
- CA03 (25112) - carregar em até 2 segundos conforme RNF-03

Ator:
- Gestor, Operador de Usina ou Técnico de Manutenção (perfis com acesso definidos no CA05; ver UC006)

Pré-condições:
- O ator autenticou-se e tem acesso ao dashboard.
- A usina possui dados de geração e ao menos um inversor cadastrado.
- Estão disponíveis os dados necessários para exibição.

Dados de teste:
- Usina Solar Alfa.
- Inversores INV-01 e INV-02 com status e medições conhecidos.
- Valores de geração do período atual conhecidos para comparação visual.

Resultado esperado (resumo):
O dashboard exibe as categorias indicadas no CA01 e termina de carregar em até 2 segundos. O requisito não enumera os indicadores de desempenho nem as condições de medição do tempo, que ficam registradas como dúvidas.

Autor: Davi Patricio de Lima

# [FP] - ABRIR O DASHBOARD
# ---------------------------------------------------------------

# O ator seleciona a opção do dashboard.
# O sistema apresenta a página com as métricas de geração atual, o status
# individual dos inversores e os indicadores de desempenho da usina [D03].
# O ator confere os valores apresentados com os dados de teste conhecidos.
# Mede-se o intervalo entre a solicitação da página e o carregamento conforme
# condições a esclarecer [D04]; o limite especificado é de 2 segundos.

# [A1] - AUSÊNCIA DE ALGUM DADO
# ---------------------------------------------------------------

# Uma fonte de dados não possui valor para um dos indicadores.
# Resultado esperado para valor ausente: NÃO DEFINIDO no CA01 [D03].
# Não se presume exibição de zero, mensagem ou ocultação do indicador.

# [RN1] - TEMPO DE CARREGAMENTO
# ---------------------------------------------------------------

# O CA03 estabelece até 2 segundos conforme RNF-03. Método e ambiente de
# medição precisam ser definidos para que a verificação seja reproduzível [D04].

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D03] Quais indicadores de desempenho devem aparecer e como são calculados? O que significa “geração atual” (instante, dia ou ciclo)?
# [D04] Em qual ambiente, volume de dados e número de usuários simultâneos deve ser medido o limite de 2 segundos do RNF-03? O tempo inclui toda a página ou apenas os indicadores?
