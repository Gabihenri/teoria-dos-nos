# Estabilidade local \(C^1\) de arcos próprios — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Projeto:** Teoria dos Nós  
**Estado:** proposição local formulada e demonstrada sob hipótese de colares fixos; auditoria das referências do teorema de extensão relativa pendente.

## Resultado desta etapa

Foi formulada a proposição de que, para um arco suave próprio \(a:[0,1]\to B^3\), com extremos marcados, existe uma vizinhança \(C^1\) na qual perturbações que coincidam com \(a\) em colares fixos das extremidades continuam sendo embeddings próprios e pertencem à mesma classe relativa à fronteira.

A demonstração usa:
1. o mínimo positivo de \(\|a'(s)\|\) para impedir perda de imersividade;
2. continuidade uniforme da derivada para obter injetividade local uniforme;
3. compacidade do conjunto de pares de parâmetros afastados e injetividade de \(a\), que fornecem uma separação mínima positiva;
4. a interpolação \(a_t=(1-t)a+tb\), que permanece uma família de embeddings para perturbação suficientemente pequena;
5. extensão de isotopia relativa ao colar para obter isotopia ambiente que fixa a fronteira.

## Hipóteses essenciais

A prova foi deliberadamente formulada com a condição forte \(b=a\) em colares dos extremos. Isso mantém o comportamento junto à fronteira e permite usar a versão relativa do teorema de extensão de isotopia. Não se deve remover essa hipótese sem substituir por um argumento específico de transversalidade e controle da fronteira.

A convexidade de \(B^3\) garante que a interpolação entre pontos interiores permanece no interior. O controle local da injetividade deve ser uniforme em uma cobertura finita; o controle global trata pares de parâmetros separados por uma distância \(\eta\).

## Limitações

O resultado é local e dependente do arco. Não produz constante universal, limite de cruzamentos, nem estabilidade para pontas livres, cortes, reconexões, autointerseções ou contato não permitido com a fronteira. Não é uma classificação de emaranhamentos físicos.

## Auditoria pendente

A extensão de isotopia relativa à fronteira/colar deve ser confrontada com fonte padrão de topologia diferencial. Até essa checagem, a proposição deve ser apresentada como prova condicionada à forma relativa do teorema de extensão de isotopia, explicitamente citada na etapa bibliográfica.

## Próximo passo

Auditar a etapa de extensão ambiente relativa e depois desenvolver a versão PL e uma estimativa geométrica explícita para o raio de estabilidade.
