# Estabilidade topológica e geométrica de emaranhamentos sob perturbações

**Autor:** Leandro Sabino dos Santos  
**Data de abertura:** 14/12/2026  
**Estado:** problema em formulação; sem alegação de originalidade.

## 1. Pergunta central

Em uma classe de objetos de Teoria dos Nós previamente especificada, quais perturbações de uma configuração preservam sua classe topológica e como quantificar a variação geométrica do diagrama durante essas perturbações?

A pergunta será estudada primeiro para nós fechados e, separadamente, para fios abertos modelados como arcos relativos à fronteira ou tangles.

## 2. Modelos topológicos possíveis

### 2.1 Nó fechado

Um nó é um embedding \(K:S^1\hookrightarrow S^3\) (ou, equivalentemente para muitos propósitos, em \(\mathbb R^3\) com a compactificação apropriada), considerado até isotopia ambiente.

Uma família de embeddings que realiza uma isotopia não muda o tipo de nó. Logo, a dinâmica de um fio fechado sem autointerseções não pode alterar sua classe de nó.

### 2.2 Fio aberto

Uma primeira opção é um arco embutido \(a:[0,1]\hookrightarrow B^3\), com extremos em pontos especificados de \(\partial B^3\). A equivalência deve fixar a fronteira ou, ao menos, os pontos marcados, conforme a categoria escolhida.

Se as extremidades forem livres, movimentos das pontas podem desfazer ou criar emaranhamentos relativos. Para evitar convenções ambíguas, pode ser mais adequado usar tangles com pontos de fronteira marcados.

**Decisão pendente:** selecionar arcos relativos ou tangles como objeto principal para o fio aberto.

## 3. Evoluções admissíveis e eventos de mudança

É necessário distinguir:
- isotopia de embeddings: preserva a classe;
- deformação geométrica de um diagrama: pode alterar ângulos e posições sem mudar o nó;
- degeneração da projeção: pode criar ou eliminar cruzamentos no desenho sem que a curva espacial se auto-intersecte;
- autointerseção da curva espacial, corte ou reconexão: pode permitir mudança de tipo;
- movimento de extremidade livre: pode alterar a classe relativa de um arco.

Assim, cruzamento projetado não deve ser interpretado automaticamente como contato físico ou mudança topológica.

## 4. Estabilidade geométrica: formulação a desenvolver

Para uma curva espacial regular e um vetor de projeção \(v\), uma projeção genérica produz um diagrama com cruzamentos duplos transversais e informação de sobre/baixo. Pode-se investigar a persistência desses cruzamentos sob perturbações em normas adequadas.

Um enunciado de estabilidade exigirá, no mínimo, hipóteses precisas sobre:
- regularidade da curva e da perturbação;
- ausência de autointerseções espaciais;
- transversalidade dos cruzamentos projetados;
- ausência de pontos triplos e tangências na projeção;
- separação positiva entre os eventos relevantes, quando necessária.

Ainda não há lema demonstrado neste projeto para essa afirmação. A formulação e a prova devem ser construídas sem omitir condições de compactação ou genericidade.

## 5. Grandezas geométricas candidatas

Para um cruzamento projetado \(x\) de um diagrama poligonal \(D\), com direções não nulas \(u_x,v_x\), considere
\[
q(x;D)=\frac{|\det(u_x,v_x)|}{\|u_x\|\,\|v_x\|}.
\]
Em diagramas com ao menos um cruzamento, pode-se considerar
\[
\alpha(D)=\min_{x\in X(D)}q(x;D).
\]

Essas grandezas medem transversalidade angular da representação. Dependem da projeção e do diagrama; não são invariantes topológicos. A otimização angular de diagramas para um tipo de nó fixado é uma linha complementar já registrada em outro documento, não um resultado transferível para este problema.

## 6. Relação com modelos físicos

Fios flexíveis podem motivar exemplos com comprimento, diâmetro, rigidez, massa, energia, atrito e condições de contorno. A modelagem física deverá respeitar a distinção entre:
- tipo topológico do objeto;
- geometria instantânea;
- complexidade do diagrama projetado;
- dinâmica e energia do fio.

Não se deve inferir um máximo físico de emaranhamento apenas a partir do número de cruzamentos de uma projeção ou de um número de segmentos de discretização.

## 7. Programa de trabalho

1. Fixar a categoria topológica para fios abertos.
2. Definir o espaço de configurações e as relações de equivalência.
3. Estabelecer um resultado básico de preservação da classe sob isotopia.
4. Formular estabilidade quantitativa de diagramas sob perturbações.
5. Distinguir singularidades espaciais de degenerações de projeção.
6. Auditar a literatura sobre arcos/tangles, isotopias de filamentos, estabilidade de diagramas e emaranhamento de filamentos.
7. Só depois estudar modelos dinâmicos e limites geométricos/físicos.

## 8. Critério de publicação

Nenhuma afirmação de problema inédito, teorema novo ou limite ótimo será feita antes de revisão bibliográfica específica, demonstração completa e verificação independente. Resultados numéricos serão identificados como evidência computacional.
