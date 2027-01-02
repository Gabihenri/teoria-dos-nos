# AH.7.886 — alinhamento do predicado de incidência

A CI 53242643076 falhou porque `root_contacts` ainda chamava `audit.dot`, removido na correção da AH.854. O helper foi atualizado para chamar `audit.on_closed_segment_at_root`, que aplica as duas desigualdades coordenadas exatas. Nenhuma asserção de contagem foi alterada. A execução seguinte deverá determinar se o censo global e a classificação de eventos permanecem coerentes com o critério corrigido.
