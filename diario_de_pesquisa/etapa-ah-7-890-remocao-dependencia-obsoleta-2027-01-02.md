# Etapa AH.7.890 — remoção da dependência obsoleta

A execução 53241551759 falhou porque o cross-check ainda chamava `audit.dot`, função removida da AH.854. O teste foi simplificado para verificar diretamente o predicado coordenado compartilhado da AH.839/AH.841. O escopo continua limitado às raízes algébricas compartilhadas já enumeradas; nenhuma afirmação de exaustividade ou homologação da AH.854 é feita.
