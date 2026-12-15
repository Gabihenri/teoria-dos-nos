# Etapa 503 — comparação de invariantes clássicos em exemplos-padrão — 15/12/2026

## Objetivo
Comparar, sob convenções explícitas, número de componentes, números de ligação par a par e polinômio de Jones de seis fechos de tranças: nó trivial, unlink de duas componentes, unlink de três componentes, Hopf positivo, trevo positivo e enlace de Borromeu.

## Convenções
Usa-se o motor de soma de estados da Etapa 460, com
\[
\delta=-A^2-A^{-2},\qquad
V_L(q)=(-A^3)^{-w(D)}\langle D\rangle,\qquad q=A^{-4}.
\]
As apresentações são: identidade em um fio (nó trivial), identidades em dois e três fios (unlinks), fecho de \(\sigma_1^2\) (Hopf), fecho de \(\sigma_1^3\) (trevo) e fecho de \((\sigma_1\sigma_2^{-1})^3\) (Borromeu).

Os números de ligação são calculados seguindo os rótulos dos fios: cada cruzamento contribui com seu sinal ao par de componentes que se encontra naquele cruzamento; divide-se a soma por dois. O número de componentes é o número de ciclos da permutação de fecho.

## Resultados destacados
1. O Hopf positivo tem número de ligação +1, enquanto o unlink de duas componentes tem 0; seus polinômios de Jones também diferem.
2. Borromeu e unlink de três componentes têm três componentes e todos os números de ligação par a par iguais a zero. Entretanto, seus polinômios de Jones diferem. Logo, números de ligação par a par não capturam toda a informação de ligação.
3. O trevo positivo tem polinômio de Jones diferente de 1, o polinômio do nó trivial.
4. Para cada exemplo, inverter todos os sinais de cruzamento reproduz a substituição \(q\mapsto q^{-1}\).

## Limites metodológicos
O cálculo do Jones reutiliza o motor da Etapa 460; não é uma implementação independente. A etapa organiza uma comparação reprodutível, não propõe um novo invariante ou algoritmo. O Jones não é um invariante completo: polinômios iguais não garantem equivalência de enlaces. Os testes cobrem somente as apresentações listadas e não implementam reconhecimento geral de diagramas.

## Arquivos
- Verificador: scripts/borromean_stage503_classical_invariant_comparison.py
- Certificado: certificados/borromean_stage503_classical_invariant_comparison.json
- Workflow: .github/workflows/borromean-stage503.yml

**Status inicial:** aguardando CI.

## Ajuste de representação simbólica antes da homologação
A primeira execução do CI parou na comparação com o espelho. A inspeção do ponto de falha mostrou que a substituição direta em potências fracionárias de q produz expressões como (1/q)^(1/2), cuja simplificação automática não coincide sintaticamente com q^(-1/2). O comparador foi ajustado para normalizar potências com expoentes fracionários antes da igualdade simbólica. A condição matemática não foi enfraquecida: a diferença exata deve continuar sendo zero para cada exemplo, e o nome do caso é incluído na mensagem de falha. A execução seguinte decidirá a homologação.

## Correção da atribuição de cruzamentos a componentes
A segunda execução identificou uma falha conceitual no primeiro rascunho do verificador: ele acumulava cruzamentos entre rótulos de fios como se cada fio fosse uma componente do fecho. Isso é falso em tranças cuja permutação de fecho tem ciclos não triviais, como o trevo, cujos dois fios pertencem à mesma componente. O algoritmo foi corrigido para primeiro decompor a permutação de fecho em ciclos, atribuir cada fio à componente efetiva e só então acumular cruzamentos entre componentes distintas; cruzamentos intracomponente são descartados no cálculo de linking. A condição de paridade é aplicada agora apenas aos pares de componentes efetivos. Esta correção torna explícita a distinção entre fios da apresentação e componentes do enlace.

## Homologação
- CI aprovado: execução 49599543376.
- Artefato: borromean-stage503-invariant-comparison, ID 16909026597.
- SHA-256 do ZIP: 145c3343bc95e46eaa61d2675efe80df1ada042a16ea1d15e0f79b95f4991e94.
- SHA-256 do JSON extraído: 038c60762f9480a47b18e344b769d260e8e1f881b6261aab94840979af8684f1.
- Certificado preservado em certificados/borromean_stage503_classical_invariant_comparison.json.
- As oito verificações exatas passaram, incluindo os espelhamentos para todos os seis exemplos.
