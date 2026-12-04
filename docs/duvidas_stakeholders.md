# Dúvidas para esclarecimento com os stakeholders

As dúvidas abaixo vêm das lacunas apontadas no walkthrough e no backlog das quatro features do escopo. Quando não há resultado verificável, o cenário registra **NÃO DEFINIDO**; nenhuma regra foi presumida.

| Código | Requisito | Dúvida | Cenários |
|---|---|---|---|
| D01 | 23838 / CA02 25103 | O arquivo contém todos os resultados da consulta ou somente os registros da página atual? Há outras colunas e qual a unidade do valor? | UC001 |
| D02 | 23838 / CA04 25105 | A implementação exibe “Não foi possível exportar as medições.” após exceção na geração. Confirmar a redação final, quais situações caracterizam falha e se deve haver retentativa. | UC002 |
| D03 | 23842 / CA01 25110 | Quais são os indicadores de desempenho da usina e como é calculada a geração atual? | UC003 |
| D04 | 23842 / CA03 25112 | Em quais condições (ambiente, carga e usuários) se mede o limite de 2 segundos do RNF-03? | UC003 |
| D05 | 23842 / CA02 25111 | Confirmar tolerância em torno dos 15 minutos e o que a interface deve fazer quando a atualização falhar ou os dados permanecerem indisponíveis. Hoje uma resposta HTTP não bem-sucedida não altera os valores visíveis nem mostra mensagem; falhas de rede não têm tratamento visual. | UC004 |
| D06 | 23842 / CA04 25113 | A implementação destaca o status explícito `Offline` com etiqueta vermelha. Confirmar a regra que determina offline e se esse destaque visual é adequado. | UC005 |
| D07 | 23842 / CA05 25114 | A implementação permite os três grupos listados; hoje perfil autenticado não listado recebe HTTP 403 e usuário sem sessão é redirecionado ao login. Confirmar se essa política e essas respostas são as esperadas. | UC006 |
| D08 | 23865 / CA01-CA02 24952-24953 | A tela exibe as linhas e os status recebidos no JSON, sem calcular nem filtrar. Confirmar se a fonte deve fornecer somente itens acima da tolerância ou todas as faturas, além da fórmula percentual, energia de referência e origem/valor da tolerância. | UC007 |
| D09 | 23865 / CA03 24956 | O UC008 usa o texto `MM/AAAA` presente no cenário e permite combinar os dois campos; os filtros isolados também funcionam por decisão técnica. Confirmar formato oficial e se o uso isolado deve ser suportado. | UC008 |
| D10 | 23865 / CA04 24958 | A implementação exporta as linhas filtradas e os sete campos exibidos em tela, em CSV ou XLSX. Confirmar se o arquivo deve acompanhar os filtros, quais colunas são oficiais e como informar falha na geração. | UC009 |
| D11 | 23865 / CA05 24959 | A implementação permite Gestor/Tesoureiro e responde HTTP 403 para Operador de Usina; usuários anônimos são encaminhados ao login. Confirmar se a resposta técnica/visual da negativa e o tratamento de anônimos estão adequados. | UC010 |
| D12 | 28874 (sem CA; US 28875 e Tasks 28876-28877) | UC011 foi pulado por decisão do usuário. Se voltar ao escopo, esclarecer: ator e perfis autorizados; origem e granularidade dos dados de geração; formato do período e filtros obrigatórios; formato de arquivo, colunas, unidades e conteúdo; parâmetros/contrato do endpoint GET; quando e com qual conteúdo o modal de feedback aparece; comportamento em sucesso, dados vazios, filtros inválidos e falha; diferença em relação à exportação de medições 23838. | UC011 |
