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
