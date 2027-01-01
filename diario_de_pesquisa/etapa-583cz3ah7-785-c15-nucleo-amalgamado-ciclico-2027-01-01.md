# AH.7.785-C15 — núcleo cíclico do produto amalgamado

**Data:** 2027-01-01  
**Estado:** homologada por CI corrigida (run `53131677995`; job `verify`, etapa `Verify cyclic amalgam kernel`, sucesso). A primeira execução continha uma cardinalidade incorreta para a união de dois fatores; corrigida de 16 para 12.

Escolha dois Sylow distintos A,B de S4. Temos
\(A\cong B\cong D_8\), \(C=A\cap B=V_4\), e
\(\langle A,B\rangle=S_4\). Logo a aplicação natural
\[
A*_{C}B\twoheadrightarrow S_4
\]
é sobrejetiva e tem índice 24 no núcleo N.

Pela teoria de Bass–Serre, todo subgrupo finito de um produto
amalgamado de grupos finitos é conjugado a um subgrupo de um
dos fatores. Como a aplicação é injetiva em A e B, N intersecta
trivialmente todos os conjugados dos fatores. Portanto N é
livre de torção; como subgrupo de um grupo que age em árvore
com estabilizadores finitos, N é livre.

A característica de Euler do amalgamado é
\[
\chi=\frac1{|A|}+\frac1{|B|}-\frac1{|C|}
=\frac18+\frac18-\frac14=0.
\]
A característica multiplica pelo índice finito:
\(\chi(N)=24\chi=0\). Como N é livre de posto finito,
\(1-\operatorname{rank}(N)=0\), logo
\[
\boxed{N\cong\mathbb Z.}
\]

Consequência para a colagem: se seções locais A→E e B→E
coincidem em C, elas induzem um homomorfismo
\(A*_C B\to E\). Ele desce a uma seção S4→E se e somente se
o gerador do núcleo cíclico N é enviado à identidade. Assim, a
obstrução global reduz-se a uma única relação adicional, mas
a imagem desse gerador na extensão integral ainda precisa ser
calculada.

O verificador confirma os tamanhos, a geração de S4 e os dados
numéricos da prova. A conclusão de liberdade usa o teorema de
Bass–Serre, explicitado acima; não é inferida apenas pela CI.

Escopo: estrutura do amalgamado universal de dois Sylow. Não
determina o valor da obstrução no grupo E integral.

Verificador: `verificadores/ah7785_c15_amalgam_kernel_infinite_cyclic.py`.
