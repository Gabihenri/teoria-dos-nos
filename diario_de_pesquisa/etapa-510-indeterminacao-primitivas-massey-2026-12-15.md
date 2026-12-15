# Etapa 510 — indeterminação das primitivas de Massey — 15/12/2026

## Pergunta

A avaliação orientada da classe tripla de Massey obtida na Etapa 509 permanece a mesma quando as primitivas integrais P12 e P23 são alteradas pela soma de cociclos integrais de grau 1? A diferença observada é exatamente a indeterminação clássica, e ela representa uma classe nula neste modelo?

## Estado inicial auditado

O HEAD consultado de main era d3b3d559e1fde2a9d13ae1d856d53386b8f125aa (Etapa 509). Não foram encontrados artefatos ou commits de uma execução anterior da Etapa 510. A verificação parte, portanto, do certificado versionado da Etapa 509 e recalcula os dados.

## Perturbação explícita

Mantêm-se os três cociclos meridianos integrais u1,u2,u3 e o gauge alternativo da Etapa 509. Escolhem-se os cociclos integrais

- z12 = u1 + 2u2;
- z23 = -u2 + u3,

e definem-se P12' = P12 + z12 e P23' = P23 + z23.

Como dz12 = dz23 = 0, as novas cochains continuam sendo primitivas das mesmas cochains cup: dP12' = u1 cup u2 e dP23' = u2 cup u3.

Pela bilinearidade do produto de Alexander–Whitney, a diferença dos representantes é exatamente

M' - M = u1 cup z23 + z12 cup u3.

Esta é a forma cochain-level da indeterminação clássica [u1] cup H1 + H1 cup [u3].

## Verificações computacionais implementadas

O verificador:
1. reconstrói o modelo semissimplicial e o gauge alternativo da Etapa 509;
2. verifica que z12 e z23 são cociclos integrais;
3. calcula os nove produtos cup ordenados da base meridiana e procura primitivas integrais explícitas para cada um;
4. soma z12 e z23 às primitivas originais e recalcula M';
5. verifica a identidade exata para M' - M e procura uma primitiva integral da diferença;
6. recalcula as avaliações nos ciclos fundamentais de fronteira orientados e compara, componente a componente, com a avaliação anterior;
7. grava um certificado JSON reproduzível.

Se os nove produtos da base forem cobordos integrais, a bilinearidade mostra que o produto cup H1 x H1 -> H2 é nulo para todas as classes de H1 geradas pela base meridiana. Nesse caso, a indeterminação clássica se anula em H2 e a classe de Massey é independente da escolha das primitivas, dentro do modelo e das convenções aqui fixadas.

## Limites

A conclusão depende da verificação integral no modelo semissimplicial usado nas etapas anteriores. Não é uma triangulação independente nem uma identificação adicional por isotopia ambiente com um diagrama externo. A etapa não prova classificação geral de enlaces, nem prioridade ou originalidade. Bibliografia preliminar; estudo em andamento.

## Homologação

Status inicial: aguardando CI e inspeção do certificado. Não registrar a invariância como resultado computacional aprovado antes de a execução terminar com sucesso e o artefato ser recuperado.
