# AH.7.860 — comparação exata dos sistemas locais de rotação

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; aguarda resultado.

A AH.859 estabeleceu igualdade da ordem dos cruzamentos rotulados em cada fio e dos dados over/under entre o SVG TN-V-008 e a forma normal do Capítulo 33. A AH.860 aprofunda a comparação local: em cada cruzamento, calcula as quatro semirretas incidentes (dois ramos de cada fio) e compara sua ordem cíclica orientada no plano.

O critério usa aritmética exata e compara ordens cíclicas por rotação, sem permitir reversão. Isso verifica se as vizinhanças locais dos cruzamentos têm a mesma estrutura de rotação em ambos os modelos, nos painéis Before e After.

**Limite lógico:** coincidência dos sistemas locais de rotação, junto com a ordem dos cruzamentos e a informação over/under, é uma equivalência combinatória local. Não constrói automaticamente um homeomorfismo PL global do disco que leve simultaneamente os seis caminhos de uma realização aos da outra, nem uma isotopia relativa à fronteira. Não se reivindica conjugação ambiente ponto a ponto.

Verificador: `verificadores/tn_v_008_local_rotation_system.py`. Workflow: `.github/workflows/tn-v-008-local-rotation-system.yml`.
