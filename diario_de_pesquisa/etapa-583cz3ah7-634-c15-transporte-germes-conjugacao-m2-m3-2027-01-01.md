# AH.7.634-C15 — transporte dos germes locais pela conjugação afim M2–M3

**Data:** 01/01/2027  
**Estado:** auditoria homologada computacionalmente após CI `53076116884` aprovada; a hipótese de invariância da enumeração cúbica foi rejeitada.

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

**Verificado computacionalmente (resultado negativo para a enumeração bruta):** a CI `53076116884` reproduziu a discrepância entre a família de segmentos recortada no cubo padrão de M2 e a família recortada no cubo padrão de M3 após transporte por P.

**Conclusão:** a conjugação afim entre os toros é preservada, mas a enumeração de AH.583 recortada no cubo padrão não é equivariante sob P. P não preserva esse cubo; as listas de segmentos recortados são dados dependentes do domínio fundamental escolhido.

**Em aberto:** reconstruir a comparação num domínio fundamental transportado por P (paralelepípedo) ou por uma decomposição poliédrica comum; só então comparar estruturas locais completas, parâmetros centrais e dados de colagem/topologia global.


## Homologação e números reproduzidos

A CI `53076116884`, job `affine-germ-transport` (`164354796595`), terminou com sucesso. O log confirma `det(P)=-1`, `P H_M2=H_M3 P` e `P a_M2=a_M3`. A enumeração padrão contém 1.086 segmentos/2.172 germes em M2 e 1.422 segmentos/2.844 germes em M3. Após transportar os registros de M2 por P, as contagens de pares são 25.100 não colineares, 3.530 raios opostos e 2.444 mesmo raio; a enumeração independente de M3 produz 38.188, 4.330 e 2.908, respectivamente. A discrepância é reproduzida exatamente e não é interpretada como obstrução topológica.
