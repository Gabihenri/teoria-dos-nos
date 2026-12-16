# Etapa 583-BQ — interseções das imagens monomiais sobre F5

**Data:** 16/12/2026  
**Base:** Etapa 583-BP, commit documental f43ee8317cdbfcd3bdc175ef3888c875353cc44b.  
**Estado:** homologada pela CI 49701393210, concluída com sucesso no commit de cálculo 692b0e4ef0cc6f28615f8426913d13cf19a4caee.

## 1. Questão

Estudar a rede de subespaços \(x^iQ\) e \(y^jQ\), para \(x=a-1\), \(y=b-1\), na restrição do quociente Fox \(Q\) ao grupo \(P=C_5\times C_5\), sobre \(\mathbb F_5\).

## 2. Método

Todas as imagens são construídas nas mesmas coordenadas do quociente, de dimensão 1.579. Para cada par \(0\leq i,j\leq5\), calculamos os postos de \(x^i\), \(y^j\) e da família concatenada de colunas, que representa \(x^iQ+y^jQ\).

A dimensão da interseção é obtida pela identidade exata
\[
\dim(U\cap V)=\dim U+\dim V-\dim(U+V).
\]
Os postos são calculados por eliminação esparsa sobre \(\mathbb F_5\), sem aproximações numéricas.

## 3. Verificações

O script reconstrói o submódulo de Fox e o quociente a partir da entrada arquivada, verifica as dimensões já homologadas das imagens de \(x^iQ\) e \(y^jQ\), as condições de fronteira \(x^5Q=y^5Q=0\), e a monotonicidade das duas cadeias e da grade de interseções.

## 4. Resultados

As tabelas de dimensões das interseções \(x^iQ\cap y^jQ\) e das somas \(x^iQ+y^jQ\) serão registradas após a CI gerar o certificado. Não antecipamos valores.

## 5. Limites

O resultado é a grade de interseções de duas famílias de subespaços do módulo. Não implica decomposição direta bigraduada, não classifica indecomponíveis, não determina o radical de Jacobson da álgebra de \(S_5\times S_5\) e não decide pertencimento ao fecho normal. Bibliografia preliminar; sem alegações de originalidade ou prioridade.
