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


## 4. Correção de auditoria da indexação diedral

A primeira versão do núcleo continha um erro de dimensão: usava o representante binário canônico (um inteiro entre 0 e 255) diretamente como índice de uma tabela com 16 linhas. A CI inicial passou nos exemplos, mas esses exemplos não cobriam todas as palavras e não detectaram o problema.

A revisão exaustiva estabeleceu a distinção necessária:
- existem **30** classes de palavras binárias de comprimento oito sob rotações e reversão (bracelets binários);
- a AG observou apenas **16 classes ocupadas** no conjunto de dados, não 16 classes possíveis.

O núcleo foi corrigido para mapear cada representante diedral a um índice denso entre 0 e 29 e a tabela passou a ter dimensão 30×2. O teste agora percorre as 256 palavras e exige que todas as 30 classes sejam alcançadas. A CI foi novamente disparada para o HEAD corrigido; seu resultado ainda precisa ser verificado.

A execução inicial bem-sucedida da CI certifica apenas os testes locais da versão anterior e **não** certifica a correção exaustiva posterior. A AH.2 permanece em validação, e a integração AH.3 no enumerador global continua pendente.


## 5. CI da versão corrigida

A execução `49781049029` concluiu com sucesso no commit `32fc458f9c9e9c95dd155456437e7448a0d3fccd`. O job `joint-kernel` compilou com `-Wall -Wextra -Wconversion -Werror` e executou os testes sintéticos e a enumeração exaustiva das 256 palavras. A verificação confirmou 30 índices densos D8, todos no intervalo 0–29, além dos casos de inclusão-exclusão, holonomia e montagem da palavra.

Link: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49781049029

**Estado atualizado:** núcleo local AH.2 e sua CI homologados. A etapa AH global permanece aberta: falta integrar os estados conjuntos e a inclusão-exclusão 32×32 no enumerador completo, executar o oráculo independente de joins, gerar o artefato integral e reconciliar as 30 linhas (incluindo zeros) com as 16 classes ocupadas e as duas marginais da AG. Nenhuma associação empírica palavra–holonomia está homologada.
