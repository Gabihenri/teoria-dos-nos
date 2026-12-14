# Registro de pesquisa — dinâmica topológica de fios e emaranhamentos

**Data:** 14/12/2026  
**Autor:** Leandro Sabino dos Santos  
**Projeto:** Teoria dos Nós

## Delimitação científica

Abre-se uma linha de investigação cujo núcleo matemático é a Teoria dos Nós. A motivação física são fios flexíveis que evoluem no espaço e podem adquirir configurações visualmente emaranhadas. A mecânica fornece modelos e exemplos; não substitui a pergunta topológica.

Esta linha é distinta da questão já registrada sobre otimização da transversalidade angular de diagramas poligonais. Também não incorpora nem modifica os resultados do repositório *Trajetórias Poligonais de Cruzamento Máximo*.

## Objetos matemáticos a distinguir

1. **Fio fechado:** uma aplicação \(K:S^1\hookrightarrow \mathbb R^3\), em categoria suave ou PL, considerada até isotopia ambiente. É o objeto usual da teoria dos nós.
2. **Fio aberto:** um arco embutido \(a:[0,1]\hookrightarrow B^3\), com condições de contorno explicitadas. Com extremidades fixas na fronteira, a equivalência deve ser relativa à fronteira; com extremidades livres, a classe pode mudar por movimento das pontas. Uma alternativa é trabalhar com tangles e marcar os pontos de entrada e saída.
3. **Diagrama:** projeção genérica acompanhada dos dados de sobre/baixo. Cruzamentos no desenho não são, por si, contatos ou interseções físicas no espaço.

Não se deve aplicar invariantes de nós fechados diretamente a arcos abertos sem especificar fechamento ou a categoria de tangles adotada.

## Princípio topológico básico

Se \(K_t:S^1\hookrightarrow\mathbb R^3\), \(t\in[0,1]\), é uma família contínua que constitui uma isotopia de embeddings, então os nós \(K_0\) e \(K_1\) têm o mesmo tipo. Portanto, uma deformação contínua de um fio fechado que permaneça embutido não altera seu tipo de nó.

Uma mudança de tipo exige sair dessa classe de evoluções: por exemplo, ocorrência de autointerseção/singularidade, corte ou reconexão. Para fios abertos, a passagem de uma extremidade por uma região de cruzamento também pode alterar o emaranhamento relativo.

## Problema de pesquisa em formulação

**Estabilidade topológica e geométrica de emaranhamentos sob perturbações.**

Dado um nó, enlace, arco ou tangle em uma classe precisamente definida, estudar quais perturbações preservam sua classe de equivalência e como características geométricas do diagrama variam enquanto a classe topológica permanece constante.

A cadeia conceitual é:
\[
\text{perturbação} \longrightarrow \text{deformação geométrica}
\longrightarrow \text{evolução do diagrama}
\longrightarrow \text{classe topológica}.
\]

Questões a formalizar:
- quais normas e classes de regularidade definem uma perturbação pequena;
- quais hipóteses garantem que uma curva permanece embutida;
- como tratar eventos de projeção (nascimento/desaparecimento de pares de cruzamentos e tangências) sem confundi-los com mudanças topológicas;
- como representar corretamente fios abertos por arcos relativos ou tangles;
- que grandezas geométricas podem quantificar robustez sem serem chamadas de invariantes topológicos.

## Separação entre topologia e geometria

A transversalidade angular de um cruzamento projetado pode ser medida, por exemplo, por
\[
q(x;D)=\frac{|\det(u_x,v_x)|}{\|u_x\|\,\|v_x\|}.
\]
Essa quantidade depende do diagrama e da projeção. Em geral, não é invariante por isotopia nem pelos movimentos de Reidemeister. Ela pode ser estudada como medida geométrica de condicionamento/robustez de uma representação, não como classificação topológica.

A linha anterior sobre \(A(K,n)\) e otimização angular de diagramas permanece independente dentro deste repositório; esta nova linha não presume seus resultados.

## Hipóteses físicas que poderão motivar exemplos

Comprimento, diâmetro, rigidez à flexão e à torção, massa, energia, atrito, contato e condições de contorno podem parametrizar modelos de fios. Esses parâmetros não definem, por si, o tipo topológico. A investigação física deverá ser introduzida depois de estabelecido o espaço matemático de configurações e as regras de evolução.

## Estado atual e próximos passos

**Estado:** programa de pesquisa e definições de trabalho; não há teorema novo, limite máximo de emaranhamento ou alegação de originalidade estabelecidos.

1. Escolher formalmente a categoria para fios abertos: arcos em \(B^3\) com extremos fixos, ou tangles.
2. Definir o espaço de configurações e a equivalência permitida em cada condição de contorno.
3. Formular e provar um resultado de estabilidade sob hipóteses explícitas de regularidade e distância positiva de autointerseções.
4. Separar eventos singulares da curva espacial de eventos degenerados apenas na projeção.
5. Fazer auditoria bibliográfica específica antes de qualificar qualquer questão como inédita.
6. Só então conectar discretizações poligonais e modelos físicos.

## Regra de rigor

Toda afirmação será classificada como definição, exemplo, conjectura, evidência computacional, lema, proposição ou teorema. A preservação do tipo sob isotopia é um princípio padrão da teoria; qualquer extensão quantitativa de estabilidade deverá ser demonstrada com suas hipóteses. Nenhuma novidade é reivindicada neste registro.
