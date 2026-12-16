# Etapa 583-CZ.3-AH.7.6 — decomposição por regra da cadeia: associação intra e entre componentes

**Data:** 16/12/2026  
**Estado:** protocolo matemático registrado; implementação e CI pendentes.

## Motivação

AH.7.5 mostrou que 20.625 componentes C8 positivos com MI local nula se dividem em dois padrões de suporte D8–holonomia. A MI positiva do complemento não é uma associação local dentro dos componentes, mas surge quando eles são agregados. AH.7.6 formaliza essa distinção pela regra da cadeia da informação mútua.

## Variáveis e distribuição

Considerar a distribuição empírica finita induzida pelas decomposições brutas do censo, com variáveis:
- C: componente canônico;
- W: classe de palavra D8;
- H: classe de holonomia ({1,4} ou {2,3}).

Os pesos de cada componente são proporcionais ao seu número de decomposições brutas. Não interpretar C como amostra IID.

## Identidade central

Aplicar a identidade:
I(W;H) = I(W;H|C) + I(W;C) - I(W;C|H).

Calcular:
1. MI marginal I(W;H);
2. MI condicional intra-componente I(W;H|C), como média ponderada das MI locais;
3. I(W;C);
4. I(W;C|H);
5. resíduo numérico da identidade.

Repetir separadamente para o grupo dos 284 componentes com MI local positiva e para o complemento dos componentes com MI local nula, usando a partição AH.7.3.

## Verificações obrigatórias

- Usar o artefato AH.7.1 homologado (run 49803451685/artifact 17008002286).
- Reconciliar as 60 células globais e os totais por componente antes dos cálculos.
- Confirmar que I(W;H|C) coincide com a soma ponderada das MI locais calculadas independentemente.
- Exigir resíduo absoluto da identidade inferior a 10^-12 bits.
- Para o complemento AH.7.5, confirmar I(W;H|C)=0 dentro da tolerância; nesse grupo, a MI marginal deve ser explicada integralmente pelo termo entre componentes I(W;C)-I(W;C|H).
- Não afirmar que os termos entre componentes são necessariamente positivos individualmente; somente a diferença é fixada pela identidade.

## Limites interpretativos

A identidade é uma decomposição informacional exata da distribuição empírica finita da matriz rotulada. Não demonstra mecanismo topológico, causalidade, invariância do enlace ou independência estatística. As MI de subconjuntos não são parcelas aditivas da MI global.


## Implementação AH.7.6

Foram adicionados o analisador Python, os testes sintéticos e o workflow dedicado. A função de informação mútua matricial foi revisada para suportar matrizes com qualquer número de colunas, pois os termos I(W;C) e I(W;C|H) têm dimensão dependente do número de componentes. A CI executa o censo AH.7.1 fixado (run 49803451685), reconcilia as 60 células, calcula os termos para a distribuição global e para os dois estratos e exige resíduo absoluto inferior a 10^-12 bits. Estado: aguardando execução e artefato; nenhum valor AH.7.6 homologado ainda.


## Resultado homologado

- CI final: [run 49904200402](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49904200402), success. Os três controles sintéticos passaram, o artefato AH.7.1 foi baixado, a análise completa executou e o artefato foi publicado.
- Artefato `17048551220`, nome `borromean-stage583cz3ah7-6-chain-rule-mi`; SHA-256 do ZIP `b4c61d6efabb9f923d2c7d8f9055458018e6880b8b6082829b45680c5463ea6d`.
- SHA-256 do JSON `46c72418577f631524c0baf603b096b3909f85721c55fe29fc304ea05cf8f3a4`, conferido contra o manifesto interno.
- Global (20.909 componentes com C8 positivo; 629.743.355.272 decomposições): I(W;H)=`0,0001248228637158455` bits; I(W;H|C)=`0,00018287276341592417`; I(W;C)=`0,24333153773775695`; I(W;C|H)=`0,24338958763745688`; diferença entre componentes =`−0,00005804989969993013` bits; resíduo da identidade `−1,39×10^-16` bits.
- Estrato de MI local positiva (284 componentes; 628.920.609.952 decomposições): I(W;H)=`0,00011844315156062102`; I(W;H|C)=`0,00018311199505800246`; diferença entre componentes =`−0,00006466884349033119` bits; resíduo `8,88×10^-16` bits.
- Complemento de MI local nula (20.625 componentes; 822.745.320 decomposições): I(W;H)=`0,00044449446054817265`; I(W;H|C)=`0`; I(W;C)=`0,006652514256043851`; I(W;C|H)=`0,006208019795495672`; diferença entre componentes =`0,0004444944605481787` bits; resíduo `−6,07×10^-18` bits.
- Todos os resíduos são inferiores a `10^-12` bits. O complemento AH.7.5 confirma exatamente o caso puro de agregação: a MI marginal é inteiramente explicada pela diferença I(W;C)−I(W;C|H), sem associação local dentro de componente.

## Interpretação

O resultado global não deve ser lido como uma soma positiva de dois efeitos. O termo entre componentes é negativo: `I(W;C|H)` excede `I(W;C)`, reduzindo a associação marginal em relação à média condicional local. No complemento, ocorre o inverso: a associação marginal é inteiramente entre componentes. A MI local positiva do estrato de 284 componentes é maior que sua MI marginal, também com correção negativa entre componentes. Isso evidencia uma estrutura de composição/condicionamento que a MI global isolada não revela.

Os valores são propriedades da distribuição empírica finita ponderada pelas contagens brutas. Não demonstram causalidade, mecanismo topológico ou invariância do enlace. As duas primeiras execuções AH.7.6 falharam nos controles sintéticos; os erros de fixture foram corrigidos e a execução final passou sem alterar o insumo científico.
