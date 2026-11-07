"""
UC002 - Tratar falha na exportação de medições

Objetivo: Verificar a resposta do sistema quando não consegue gerar ou disponibilizar o arquivo de medições.

Requisitos:
- Feature 23838 - Exportação de medições (Epic 23761)
- CA04 (25105) - em caso de falha na exportação, exibir mensagem de erro informando o problema

Ator:
- Usuário que solicita a exportação

Pré-condições:
- O usuário está na consulta de medições.
- Há uma consulta corrente que pode ser exportada.
- O ambiente de teste permite simular uma falha de geração ou disponibilização do arquivo.

Dados de teste:
- Consulta filtrada com registros disponíveis.
- Formato selecionado: CSV; repetir também em Excel se ambos os formatos estiverem habilitados.
- Condição simulada: falha durante a exportação.

Resultado esperado (resumo):
O sistema informa que houve um problema na exportação. Não apresenta a operação como concluída com sucesso quando o arquivo não foi disponibilizado.

Autor: Davi Patricio de Lima

# [FP] - EXPORTAÇÃO COM FALHA
# ---------------------------------------------------------------

# O ator acessa uma consulta filtrada de medições e seleciona o formato CSV.
# O ator solicita a exportação.
# A geração do arquivo falha.
# O sistema exibe mensagem de erro informando que houve um problema [D02].
# O ator verifica que não recebe um arquivo incompleto como se fosse válido.

# [A1] - FALHA NO FORMATO EXCEL
# ---------------------------------------------------------------

# O ator repete a exportação selecionando Excel.
# A geração falha e o sistema informa o problema, conforme CA04 [D02].

# [RN1] - RESULTADO DA EXPORTAÇÃO
# ---------------------------------------------------------------

# Só indicar sucesso quando o arquivo tiver sido gerado e disponibilizado.
# O CA não define texto da mensagem nem mecanismo de nova tentativa [D02].

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D02] Qual texto deve aparecer na mensagem? Quais situações são consideradas falha? O sistema oferece uma opção para tentar novamente?
