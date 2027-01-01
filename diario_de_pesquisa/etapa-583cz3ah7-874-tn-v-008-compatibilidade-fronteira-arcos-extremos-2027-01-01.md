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
