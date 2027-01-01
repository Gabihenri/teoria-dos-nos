# AH.7.876 — compatibilidade dos traços interiores sob o mapa PL de seis pontos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.875 construiu uma transição PL de discos a partir de seis vértices marcados. A AH.876 testa a condição mais forte que faltava: aplicar esse mapa em leque aos caminhos completos do SVG e comparar os traços resultantes com os caminhos no disco comum usados por AH.871.

O transporte é calculado exatamente, subdividindo cada segmento de origem nas interseções com os raios do leque e aplicando a transformação afim do triângulo correspondente. A igualdade dos traços é verificada nas duas inclusões: cada subsegmento da imagem deve estar contido no traço de referência e vice-versa, com aritmética racional.

**Critério:** os três traços completos devem coincidir nos painéis Before e After. Se a condição falhar, o resultado é uma obstrução à identificação do mapa de seis pontos AH.875 com o transporte de caminhos AH.833/AH.871, não uma obstrução à existência de algum outro homeomorfismo de discos.

**Limite:** mesmo uma igualdade dos traços projetados não construiria, por si só, uma extensão ambiente 3D que preserve os dados de altura e cruzamento. Isso requer uma etapa separada.

Verificador: `verificadores/tn_v_008_full_trace_compatibility.py`. Workflow: `.github/workflows/tn-v-008-full-trace-compatibility.yml`.


## Resultado da CI — 01/01/2027

CI AH.876 `53202330164`: **success**, homologando um resultado negativo para o mapa específico de leque com seis pontos.

Nos três fios do painel Before, a imagem obtida pelo leque de seis pontos não coincide com o traço de referência AH.871. As falhas de inclusão (segmentos da imagem que não pertencem ao traço de referência; segmentos do traço de referência que não pertencem à imagem) foram: A (3,15), B (5,9), C (7,10). A auditoria usa subdivisão racional e testes exatos de pertinência em segmentos.

No painel After, os caminhos completos A, B e C contêm pontos fora do hexágono formado pelos seis extremos. O mapa em leque de seis pontos não está definido nesses traços: foram detectados, respectivamente, os pontos ((920,370)), ((920,190)) e ((920,430)) fora do domínio coberto pelo leque.

**Conclusão precisa:** o mapa de disco construído apenas a partir dos seis extremos em AH.873/AH.875 não é o transporte dos caminhos completos usado por AH.871. Portanto, a compatibilidade interior não foi obtida; o mapa de seis pontos é inadequado para essa finalidade. Isso não prova que inexista outro homeomorfismo de discos, outra triangulação comum ou uma isotopia ambiente 3D. AH.876 é homologada como certificado negativo do modelo específico, não como obstrução topológica geral.
