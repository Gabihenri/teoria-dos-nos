# AH.7.773-C15 — cohomologia da ação natural de S3 em V4

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53129404788`; job `verify`, etapa `Verify cohomology hypotheses`, sucesso).

Considere o módulo natural \(V\cong\mathbb F_2^2\) para
\(S_3\cong GL(2,\mathbb F_2)\). Escreva
\(S_3=C_3\rtimes C_2\), com C3 normal.

A ação de um gerador de C3 não tem vetor fixo não nulo em V.
Como 3 é invertível em F2, a cohomologia de C3 com coeficientes
em V se anula em graus positivos:
\[
H^q(C_3,V)=0\quad(q>0),\qquad V^{C_3}=0.
\]
Pela sequência espectral de Lyndon–Hochschild–Serre para
\(1\to C_3\to S_3\to C_2\to1\), todos os termos da segunda
página são nulos. Portanto
\[
\boxed{H^n(S_3,V)=0\quad\text{para todo }n\ge0.}
\]
Em particular, H1 e H2 se anulam. A nulidade de H2 explica
cohomologicamente a cisão da extensão finita auxiliar
\(1\to V_4\to S_4\to S_3\to1\); H1=0 implica unicidade
da classe de conjugação dos complementos sob a ação de V4.

O verificador computacional confirma as hipóteses finitas usadas:
a imagem é S3, a componente natural tem dimensão dois, os dois
elementos de ordem três agem sem vetores fixos não nulos. A conclusão
cohomológica usa o argumento padrão de LHS e a invertibilidade de 3
em F2; não é apresentada como enumeração de todos os cociclos.

Escopo: módulo natural da extensão finita auxiliar. Nada aqui prova
cisão da extensão integral envolvendo C0 ou Gamma(2).

Verificador: `verificadores/ah7762_c15_residue_conjugation_action.py`.
