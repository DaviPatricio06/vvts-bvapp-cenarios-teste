"""
UC009 - Exportar relatório de divergências

Objetivo: Verificar a exportação do relatório em formato CSV ou Excel.

Requisitos:
- Feature 23865 - Relatório de divergências (Epic 23763)
- CA04 (24958) - o relatório pode ser exportado em CSV ou Excel

Ator:
- Gestor ou Tesoureiro

Pré-condições:
- O ator acessa o relatório.
- Existem registros listados; filtros podem estar aplicados.
- O ambiente permite obter os arquivos exportados.

Dados de teste:
- Um relatório com pelo menos dois registros.
- Uma execução com CSV e outra com Excel.
- Uma execução adicional com filtro por usina/período, para observar se a exportação acompanha a tela [D10].

Resultado esperado (resumo):
O sistema permite exportar o relatório em CSV ou Excel. O backlog não define se os filtros devem ser aplicados ao arquivo, quais colunas devem constar, nem a resposta a falhas.

Autor: Davi Patricio de Lima

# [FP] - EXPORTAR EM CSV
# ---------------------------------------------------------------

# O ator abre o relatório e seleciona CSV.
# O ator solicita a exportação.
# O sistema gera e disponibiliza um arquivo CSV.
# O ator abre o arquivo e verifica que os dados correspondem ao relatório,
# observando o escopo dos filtros como ponto pendente [D10].

# [A1] - EXPORTAR EM EXCEL
# ---------------------------------------------------------------

# O ator seleciona Excel e solicita a exportação.
# O sistema disponibiliza o arquivo no formato Excel.

# [A2] - EXPORTAR RELATÓRIO FILTRADO
# ---------------------------------------------------------------

# O ator filtra por usina e período antes de exportar.
# Verifica o conteúdo do arquivo; se inclui somente resultados filtrados ou
# todos os resultados precisa de definição [D10].

# [A3] - FALHA NA EXPORTAÇÃO
# ---------------------------------------------------------------

# A geração do arquivo falha.
# Mensagem e recuperação: NÃO DEFINIDAS no CA04 [D10].

# [RN1] - FORMATO DO ARQUIVO
# ---------------------------------------------------------------

# Formatos previstos pelo critério: CSV ou Excel.

"""

# [DÚVIDAS PARA OS STAKEHOLDERS]
# ---------------------------------------------------------------
# [D10] O arquivo deve incluir somente as linhas filtradas ou todo o relatório? Quais colunas devem ser exportadas? Qual mensagem aparece se a geração falhar?
