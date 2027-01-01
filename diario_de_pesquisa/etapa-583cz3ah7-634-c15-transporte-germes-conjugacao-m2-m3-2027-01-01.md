# AH.7.634-C15 — transporte dos germes locais pela conjugação afim M2–M3

**Data:** 01/01/2027  
**Estado:** implementação registrada; aguardando CI.

## Questão

A conjugação unimodular de AH.552 entre os pares distinguidos `(H_M2,a_M2)` e `(H_M3,a_M3)` transporta também os dados locais finitos de incidência e orientação dos germes de extremidade construídos em AH.583?

## Identidade afim

Retoma-se, sem repetir a busca da testemunha, a matriz

`P = [[1,0,0,1],[-3,1,-2,0],[-3,0,-1,-2],[0,0,0,1]]`.

O verificador confere exatamente `det(P)=-1`, `P H_M2 = H_M3 P` e `P a_M2 = a_M3`. Como `P` é unimodular, induz automorfismo do toro; as duas identidades implicam conjugação das aplicações afins `x ↦ Hx+a/2`.

## Auditoria local

Os registros de extremidade de M2 são transportados por `P), aplicando a transformação tanto às classes de vértice no toro quanto aos vetores direcionais dos germes. Comparam-se com a construção independente de M3:

- contagens globais dos pares de germes classificados como raios opostos, mesmo raio ou não colineares;
- assinaturas locais por classe de vértice;
- bijeção entre as classes de vértice registradas.

## Limites

A auditoria usa a enumeração finita de segmentos de AH.583 e as assinaturas de pares de germes. Não reconstrói links locais completos, não transporta os parâmetros de extensão central `(c,b,q)), e não prova por si só equivalência topológica global dos quocientes.

## Classificação

**Demonstrado algebricamente, retomado de AH.552:** a conjugação unimodular dos pares `(H,a)` induz conjugação das aplicações afins no toro.

**Em verificação computacional:** compatibilidade das assinaturas finitas de pares de germes sob a aplicação induzida.

**Em aberto:** transporte da estrutura local completa, dos parâmetros centrais e dos dados de colagem/topologia global.
