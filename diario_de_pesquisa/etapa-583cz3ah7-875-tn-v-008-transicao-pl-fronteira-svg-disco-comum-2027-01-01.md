# AH.7.875 — transição PL da fronteira do SVG bruto para o disco comum

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; homologação pendente.

A AH.874 revelou que o mapa de fronteira da AH.873 (carta do SVG bruto) e os mapas de arcos da AH.871 (carta do disco comum) não podiam ser comparados diretamente. A AH.875 constrói a transição de cartas na fronteira marcada.

Para cada painel, a fonte é o hexágono dos seis extremos reais extraídos do SVG; o alvo é o hexágono dos seis extremos dos caminhos já transportados ao disco comum. A ordem cíclica (R_B,R_A,R_C,L_B,L_A,L_C) é mantida. Em ambos os polígonos, verifica-se convexidade fraca no sentido horário e seis triângulos não degenerados no leque centrado no centroide. Os determinantes dos triângulos fonte e alvo têm o mesmo sinal, de modo que cada aplicação afim triangular preserva orientação e as seis peças colam num homeomorfismo PL dos discos.

**Objetivo:** fornecer a transição de fronteira entre as cartas usadas por AH.873 e AH.874, removendo a comparação direta indevida de coordenadas.

**Limite:** a transição construída é um mapa de discos marcado. Ainda não foi demonstrado que sua ação interior leve os traços completos dos fios do SVG bruto aos caminhos do disco comum, nem que seja compatível com uma extensão ambiente tridimensional.

Verificador: `verificadores/tn_v_008_raw_to_common_disk_boundary_map.py`. Workflow: `.github/workflows/tn-v-008-raw-to-common-disk-boundary-map.yml`.
