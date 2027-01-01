# AH.7.860 — comparação exata dos sistemas locais de rotação

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; aguarda resultado.

A AH.859 estabeleceu igualdade da ordem dos cruzamentos rotulados em cada fio e dos dados over/under entre o SVG TN-V-008 e a forma normal do Capítulo 33. A AH.860 aprofunda a comparação local: em cada cruzamento, calcula as quatro semirretas incidentes (dois ramos de cada fio) e compara sua ordem cíclica orientada no plano.

O critério usa aritmética exata e compara ordens cíclicas por rotação, sem permitir reversão. Isso verifica se as vizinhanças locais dos cruzamentos têm a mesma estrutura de rotação em ambos os modelos, nos painéis Before e After.

**Limite lógico:** coincidência dos sistemas locais de rotação, junto com a ordem dos cruzamentos e a informação over/under, é uma equivalência combinatória local. Não constrói automaticamente um homeomorfismo PL global do disco que leve simultaneamente os seis caminhos de uma realização aos da outra, nem uma isotopia relativa à fronteira. Não se reivindica conjugação ambiente ponto a ponto.

Verificador: `verificadores/tn_v_008_local_rotation_system.py`. Workflow: `.github/workflows/tn-v-008-local-rotation-system.yml`.


**Resultado CI AH.7.860:** execução `53197323811` concluída com sucesso. Nos painéis Before e After, os três cruzamentos rotulados AB, AC e BC têm sistemas locais de rotação cíclica compatíveis com os do modelo normal-form do Capítulo 33, por comparação exata das quatro semirretas incidentes. A comparação preserva a orientação do plano (admite apenas rotação cíclica, não reversão). Isso confirma a equivalência combinatória local das vizinhanças de cruzamento, em complemento à ordem dos cruzamentos e aos dados over/under certificados em AH.859.

**Limite:** a verificação local não constrói um homeomorfismo PL global do disco que identifique simultaneamente os seis caminhos, nem uma isotopia relativa à fronteira. Portanto, a correspondência geométrica global entre o SVG e a forma normal continua pendente.
