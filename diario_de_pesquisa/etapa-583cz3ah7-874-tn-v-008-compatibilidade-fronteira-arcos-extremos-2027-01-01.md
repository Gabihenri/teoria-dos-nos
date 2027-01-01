# AH.7.874 — compatibilidade exata entre o mapa de disco e os extremos dos mapas de arcos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.873 construiu um homeomorfismo PL entre os discos marcados, a partir dos seis extremos reais do SVG. A AH.871 construiu três homeomorfismos PL individuais de arcos, preservando os extremos e os dois marcos de cruzamento de cada fio. A AH.874 verifica a condição de compatibilidade necessária na fronteira: a restrição do mapa de disco aos seis pontos marcados deve coincidir exatamente com o pareamento de extremos utilizado pelos três mapas de arcos.

Para cada painel Before/After e cada fio A/B/C, o teste compara em aritmética exata:
1. os extremos da poligonal fonte no disco comum com os seis pontos reais extraídos do SVG;
2. os extremos da poligonal-alvo com os seis pontos normalizados da AH.873;
3. o rótulo de fronteira esquerdo/direito associado a cada fio.

**Critério:** as seis correspondências de extremos devem coincidir exatamente em ambos os painéis.

**Limite:** esta etapa verifica compatibilidade apenas nos seis extremos. Não verifica que o mapa de disco AH.873 leve os traços interiores completos dos três fios aos traços-alvo da AH.871, nem constrói uma extensão ambiente tridimensional comum. A compatibilidade interior permanece em aberto.

Verificador: `verificadores/tn_v_008_boundary_arc_endpoint_compatibility.py`. Workflow: `.github/workflows/tn-v-008-boundary-arc-endpoint-compatibility.yml`.


## Resultado da CI — 01/01/2027

CI AH.874 `53201644220`: **success**. A primeira execução falhou ao comparar diretamente as coordenadas do SVG bruto com as coordenadas dos caminhos já transportados ao disco comum. Essa falha identificou uma incompatibilidade de cartas: AH.873 usa os seis extremos do SVG bruto, enquanto AH.871 usa os caminhos no disco comum. Não se deve identificar essas duas cartas sem compor explicitamente o transporte.

A versão corrigida constrói a triangulação em leque na mesma carta do disco comum usada por AH.871. Para Before e After, o centro do leque é ((-52/3,29/2)), e os seis determinantes orientados são estritamente negativos: (-76213/6,-28223/3,-22912/3,-16253/6,-16511/6,-58813/6). As razões de determinantes afins em relação ao hexágono-alvo são todas positivas: (3/152426,3/112892,3/45824,3/32506,3/33022,3/58813).

Os seis extremos coincidem exatamente com os pares usados nos mapas de arcos AH.871: A (L_A\to R_A), B (L_B\to R_B), C (L_C\to R_C), nos dois painéis. Portanto, a restrição do novo mapa de disco comum aos seis pontos marcados é compatível com os extremos dos três mapas individuais.

**Limite importante:** AH.874 não demonstra que o mapa de disco comum seja o mesmo mapa obtido em AH.873 a partir das coordenadas brutas do SVG; a transição entre as cartas precisa ser explicitada. Também não verifica que os traços interiores completos dos fios sejam levados aos traços-alvo, nem constrói extensão ambiente 3D comum.
