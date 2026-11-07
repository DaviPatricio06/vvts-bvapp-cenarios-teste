"""
UC006 - Controlar acesso ao dashboard por perfil

Objetivo: Verificar que os perfis explicitamente listados conseguem acessar o dashboard.

Requisitos:
- Feature 23842 - Dashboard de indicadores (Epic 23761)
- CA05 (25114) - acesso para Gestor, Operador de Usina e Técnico de Manutenção

Ator:
- Gestor
- Operador de Usina
- Técnico de Manutenção
- Usuário com perfil não listado, para observar o comportamento sem inferir regra

Pré-condições:
- Há uma conta de teste para cada perfil.
- O dashboard possui dados para a Usina Solar Alfa.
- Cada sessão é iniciada separadamente para que um perfil não reutilize permissões de outro.

Dados de teste:
- Usuários Gestor, Operador de Usina e Técnico de Manutenção.
- Usuário Tesoureiro como perfil fora da lista de autorizados.

Resultado esperado (resumo):
Os três perfis especificados acessam o dashboard. O CA não descreve a resposta para perfis não listados nem para usuários não autenticados.

Autor: Davi Patricio de Lima

# [FP] - ACESSO COMO GESTOR
# ---------------------------------------------------------------

# O Gestor autentica-se e seleciona o dashboard.
# O sistema permite o acesso e exibe os indicadores disponíveis.

# [A1] - ACESSO COMO OPERADOR DE USINA
# ---------------------------------------------------------------

# O Operador de Usina autentica-se e seleciona o dashboard.
# O sistema permite o acesso, conforme CA05.

# [A2] - ACESSO COMO TÉCNICO DE MANUTENÇÃO
# ---------------------------------------------------------------

# O Técnico de Manutenção autentica-se e seleciona o dashboard.
# O sistema permite o acesso, conforme CA05.

# [A3] - PERFIL NÃO LISTADO
# ---------------------------------------------------------------

# O Tesoureiro tenta acessar o dashboard.
# Resultado esperado: NÃO DEFINIDO no CA05 [D07].

# [A4] - USUÁRIO NÃO AUTENTICADO
# ---------------------------------------------------------------

# Uma sessão sem autenticação tenta abrir o dashboard.
# Resultado esperado: NÃO DEFINIDO nos critérios da feature [D07].

# [RN1] - PERFIS COM ACESSO DEFINIDO
# ---------------------------------------------------------------

# Gestor, Operador de Usina e Técnico de Manutenção têm acesso ao dashboard.

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D07] Perfis não mencionados devem ter acesso negado? Como a negativa deve ocorrer (menu, mensagem, redirecionamento)? Qual deve ser o comportamento de usuário não autenticado?
