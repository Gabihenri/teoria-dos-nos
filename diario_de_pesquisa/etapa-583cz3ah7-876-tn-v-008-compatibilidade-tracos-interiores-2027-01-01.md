# AH.7.876 — compatibilidade dos traços interiores sob o mapa PL de seis pontos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.875 construiu uma transição PL de discos a partir de seis vértices marcados. A AH.876 testa a condição mais forte que faltava: aplicar esse mapa em leque aos caminhos completos do SVG e comparar os traços resultantes com os caminhos no disco comum usados por AH.871.

O transporte é calculado exatamente, subdividindo cada segmento de origem nas interseções com os raios do leque e aplicando a transformação afim do triângulo correspondente. A igualdade dos traços é verificada nas duas inclusões: cada subsegmento da imagem deve estar contido no traço de referência e vice-versa, com aritmética racional.

**Critério:** os três traços completos devem coincidir nos painéis Before e After. Se a condição falhar, o resultado é uma obstrução à identificação do mapa de seis pontos AH.875 com o transporte de caminhos AH.833/AH.871, não uma obstrução à existência de algum outro homeomorfismo de discos.

**Limite:** mesmo uma igualdade dos traços projetados não construiria, por si só, uma extensão ambiente 3D que preserve os dados de altura e cruzamento. Isso requer uma etapa separada.

Verificador: `verificadores/tn_v_008_full_trace_compatibility.py`. Workflow: `.github/workflows/tn-v-008-full-trace-compatibility.yml`.
