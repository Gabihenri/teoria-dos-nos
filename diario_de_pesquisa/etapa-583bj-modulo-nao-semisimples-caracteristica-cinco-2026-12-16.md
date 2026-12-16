# Etapa 583-BJ — módulo não semissimples em característica cinco

**Data:** 16/12/2026  
**Grupo:** \\(H=S_5\\times S_5\\), ordem \\(14.400\\).  
**Corpo:** \\(\\mathbb F_5\\).  
**Módulo:** \\(V=P\\otimes P\\), com \\(P=\\mathbb F_5^5\\) a representação natural de permutação de \\(S_5\\).  
**Estado:** certificado estrutural local; CI acionada pelo commit desta etapa.

## 1. Motivação

A Etapa 583-BI mostrou que o radical de Jacobson de \\(\\mathbb F_2[H]\\) aniquila a representação de 25 pontos usada naquela etapa: o módulo se decompõe como soma direta de módulos simples. A recomendação foi mudar o módulo, não apenas a base.

Nesta etapa, mudamos a característica para 5, que divide \\(|S_5|\\), e mantemos a ação fiel de H nos 25 pares ordenados:
\\[
(\\sigma,\\tau)(a,b)=(\\sigma(a),\\tau(b)).
\\]

## 2. O módulo natural de S5

Seja \\(P=\\mathbb F_5^5\\), com base e1,...,e5, e seja
\\[
U=\\{(x_1,\\ldots,x_5):x_1+\\cdots+x_5=0\\}.
\\]
Como 5=0 em \\(\\mathbb F_5\\), o vetor constante 1 pertence a U. Temos a cadeia
\\[
0\\subset T=\\langle1\\rangle\\subset U\\subset P
\\]
com dimensões 0,1,4,5.

O quociente U/T tem dimensão três e é simples. De fato, se um submódulo não nulo contém a classe de v em U\T, existem i,j com vi diferente de vj. A diferença entre v e sua imagem pela transposição (ij) é múltiplo não nulo de ei-ej. As órbitas desses vetores geram U, logo suas classes geram U/T.

## 3. A extensão não se cinde

Considere a sequência 0 → T → U → U/T → 0. Se cindisse, haveria projeção S5-equivariante φ:U→T cuja restrição a T fosse identidade. Assim φ seria funcional invariante não nulo.

Mas U é gerado pelos vetores ei-ej. A transposição (ij) envia cada um ao oposto. Como 2 é invertível em F5, invariância implica φ(ei-ej)=0 para todos i,j; portanto φ=0, contradição. A extensão não se cinde.

## 4. Álgebra de endomorfismos do módulo de 25 pontos

O comutante de S5 na representação natural P é span{I,J}, onde J é a matriz 5×5 de uns. Sua dimensão é dois: uma matriz que comuta com todas as permutações tem uma entrada comum na diagonal e outra comum fora da diagonal. Em F5, J²=5J=0.

Para H=S5×S5 e V=P⊗P,
End_H(V) ≅ End_S5(P)⊗End_S5(P).
Definindo N1=J⊗I e N2=I⊗J, a base é I,N1,N2,N1N2, com N1²=N2²=0 e N1N2=N2N1. O ideal (N1,N2) é nilpotente de cubo zero e é o único ideal maximal. Logo o anel de endomorfismos é local, e V é indecomponível.

Além disso, U⊗P é submódulo próprio não nulo de V, com dimensão 20. Assim V não é simples. Sendo indecomponível e não simples, V não é semissimples.

## 5. Consequência para o radical de Jacobson

Seja A=F5[H]. Se J(A)V=0, então V seria módulo sobre A/J(A), que é semissimples; todo módulo finito-dimensional sobre essa álgebra é semissimples. Contradição. Portanto J(F5[H])V é não nulo.

Este é o ganho estrutural da etapa: ao contrário do módulo da Etapa BI, a representação de 25 pontos em característica cinco necessariamente detecta ação não trivial do radical de Jacobson.

## 6. Verificação computacional

O verificador scripts/borromean_stage583bj_f5_nonsemisimple_module.py calcula o comutante por meio das quatro transposições adjacentes, confirma as dimensões 2 e 4 dos comutantes, verifica a independência dos quatro endomorfismos e as relações nilpotentes, e confirma as dimensões de U e U⊗P. O workflow .github/workflows/borromean-stage583bj-f5-nonsemisimple-module.yml executa o verificador e publica um certificado JSON.

## 7. Limites e próxima ação

Esta etapa não reaudita ainda os 612 candidatos no novo módulo. Demonstra que existe uma estrutura não semissimples adequada para uma nova tentativa de obstrução. A próxima etapa deverá avaliar os derivados de Fox nesse módulo, verificar controles positivos e negativos e comparar posto e capacidade de separação com as Etapas 583-BH e 583-BI.

A pertinência ao submódulo de Fox continuará sendo apenas condição necessária para pertencer ao fecho normal; pertinência não será tratada como prova de igualdade no grupo.

O estudo permanece em andamento. Não se faz alegação de originalidade ou prioridade. A bibliografia continua preliminar e requer auditoria específica antes de qualquer afirmação de novidade.
