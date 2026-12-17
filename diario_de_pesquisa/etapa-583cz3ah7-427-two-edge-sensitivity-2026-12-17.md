# Etapa 583-CZ.3-AH.7.427 — sensibilidade a perturbações simultâneas de duas arestas

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Questão

A seleção lexicográfica da AH.421 resiste a alterações simultâneas de dois pesos? Existem interações que não aparecem nos testes isolados AH.7.425 e AH.7.426?

## Método

- Considerar todos os pares não ordenados de arestas distintas do grafo de 18 arestas: C(18,2)=153.
- Para cada par, aplicar independentemente deltas −1 e +1 a cada peso: 4 combinações por par, 612 cenários candidatos.
- Excluir cenários em que qualquer peso se torne não positivo.
- Para cada cenário admissível, enumerar exaustivamente todos os subconjuntos de sete arestas, selecionar todas as MSTs e aplicar o escore secundário dos ciclos fundamentais.
- Comparar o vencedor lexicográfico com a árvore selecionada em AH.421.
- Validar o cenário-base contra AH.419/AH.421.

## Métricas

Serão registrados: número de cenários admissíveis/excluídos, custos primários, número de MSTs, escores secundários, empates e cenários em que a árvore vencedora muda.

## Estado

Código, teste e workflow publicados. CI pendente. Não há resultados científicos homologados nesta etapa ainda.

## Limites

O experimento trata apenas de pares de arestas, com perturbações inteiras individuais de magnitude 1 em cada membro do par, no grafo ponderado finito certificado. Não cobre perturbações de três ou mais arestas, amplitudes arbitrárias, domínio contínuo, nem invariantes topológicos gerais.
