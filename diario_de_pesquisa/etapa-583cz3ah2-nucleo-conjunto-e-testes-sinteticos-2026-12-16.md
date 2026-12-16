# Etapa 583-CZ.3-AH.2 — núcleo conjunto e testes sintéticos

**Data:** 16/12/2026  
**Estado:** núcleo local implementado; testes sintéticos e CI preparados; integração com o enumerador global ainda pendente. Não há censo conjunto nem resultado AH homologado.

## 1. Implementação entregue

Foi criado `scripts/borromean_stage583cz3ah2_joint_kernel.hpp`, com:
- representação de caminho como matriz \(H(s,p)\), com \(s\in\mathbb F_5^*\) e \(p\in\{0,\ldots,7\}\);
- inclusão-exclusão célula a célula, removendo interseção por linha e coluna e adicionando a interseção comum;
- verificação explícita de underflow/overflow;
- combinação de dois estados de caminho com os rótulos algébricos e bits de proveniência das duas arestas de junção;
- cálculo da classe de holonomia \(\{1,4\}/\{2,3\}\);
- montagem da palavra de oito bits e canonização sob \(D_8\);
- acumulação em tabela 16×2 (palavra diedral × classe de holonomia).

O núcleo é uma unidade local de álgebra combinatória. Ainda não lê os arquivos de matriz/proveniência, não realiza a enumeração por componente e não aplica por si só as correções de linhas/colunas sobre os dados completos. Isso deverá ser integrado ao enumerador AH.3; portanto, não se deve confundir os testes locais com homologação do censo.

## 2. Testes sintéticos

Criado `scripts/test_stage583cz3ah2_joint_kernel.cpp`, cobrindo:
1. inclusão-exclusão em uma célula \((s,p)\);
2. produto com holonomia na classe \(\{1,4\}\);
3. produto com holonomia na classe \(\{2,3\}\);
4. inclusão dos bits das arestas de junção na palavra C8 antes do quociente diedral;
5. rejeição de underflow.

Workflow `.github/workflows/verify-stage583cz3ah2.yml` compila em C++17 com avisos estritos e executa os testes. O resultado da CI precisa ser consultado antes de declarar os testes homologados.

## 3. Critérios de integração AH.3

A integração deverá:
- construir e preservar \(H(s,p)\) para cada caminho e par de extremos;
- executar a inclusão-exclusão nas 32 células conjuntas, inclusive para caminhos que compartilham exatamente o mesmo par linha-coluna;
- manter o oráculo direto independente;
- acumular a tabela 16×2 por decomposição, exigir divisibilidade por quatro em cada célula;
- reproduzir exatamente as 16 marginais de palavras e as duas marginais de holonomia da AG;
- conferir a soma bruta 629.743.355.272 e a soma normalizada 157.435.838.818.

A AH só poderá ser homologada após integração global, CI aprovada, artefato auditado e reconciliação completa. Até lá, nenhuma associação palavra–holonomia é afirmada.
