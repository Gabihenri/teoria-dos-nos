# AH.7.848 — alinhamento PL explícito da fronteira com extremos marcados

**Data:** 01/01/2027  
**Escopo:** candidata TN-V-008; Capítulo 34.  
**Estado:** certificado exato criado; CI pendente.

## 1. Motivação

A auditoria de extremos/interseções (run `53194227219`) confirmou a ordem dos extremos nas duas laterais do retângulo, mas não encontrou uma única transformação afim que alinhasse os seis extremos correspondentes (postos 6 e 7). Isso não impede a existência de um homeomorfismo PL da fronteira mais flexível.

## 2. Construção

Após transladar o painel After 800 unidades para a esquerda, consideramos o retângulo `[120,600] × [150,500]`. Na lateral esquerda, os extremos de origem em alturas 190, 250 e 430 são enviados, respectivamente, a 190, 370 e 430. Na lateral direita, as alturas 165, 275 e 430 são enviadas a 155, 370 e 470. Os quatro cantos permanecem fixos.

Os pontos marcados e os cantos formam uma subdivisão cíclica da fronteira. Ligando cada vértice da subdivisão ao centro comum (360,325), obtemos triangulações em leque. A correspondência dos vértices estende-se afim em cada triângulo. A preservação da ordem cíclica e as áreas orientadas estritamente positivas certificam um homeomorfismo PL que alinha os seis extremos.

## 3. Resultado e limite

A construção elimina uma lacuna específica: existe um alinhamento PL da fronteira do retângulo que leva os extremos marcados aos correspondentes. Não depende de uma única transformação afim global.

Isso **não** constrói uma interpolação das cordas internas, não demonstra que os fios permanecem disjuntos durante uma deformação, nem prova isotopia planar relativa à fronteira ou isotopia ambiente. O alinhamento da fronteira é uma condição auxiliar, não a solução do problema TN-V-008.

## 4. Arquivos

- Verificador: `verificadores/tn_v_008_endpoint_relative_boundary_map.py`
- Workflow: `.github/workflows/tn-v-008-endpoint-relative-boundary-map.yml`

**Homologação:** condicionada à CI AH.848.


## Resultado homologado da CI — 01/01/2027

Workflow AH.848, run `53194447272`: **success**. Foram confirmados 6/6 extremos marcados, 10 vértices em cada subdivisão de fronteira, preservação da ordem cíclica e áreas orientadas estritamente positivas nas 10 faces de cada leque. A extensão PL da fronteira ao retângulo está certificada. A própria rotina registra que não constrói a interpolação interior nem prova isotopia planar relativa à fronteira ou isotopia ambiente.
