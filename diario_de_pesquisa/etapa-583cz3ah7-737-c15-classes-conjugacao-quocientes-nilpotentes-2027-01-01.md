# AH.7.737-C15 — classes de conjugação em \(Q_k\)

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53123859581`; job `verify` e etapa de verificação concluídos com sucesso).

Seja \(Q_k=\Gamma/(2^kD)\), \(D=(H-I)\Lambda\), \(k\ge1\).
A conjugação por translações deixa cada translação fixa, enquanto
\(g t_v g^{-1}=t_{Hv}\). Logo a classe de conjugação de uma translação
é
\[
\operatorname{Cl}(t_v)=\{t_v,t_{Hv}\}
\quad\text{em }Q_k,
\]
com cardinalidade 1 se \((H-I)v\in2^kD\), e 2 caso contrário.

Para um elemento com componente de holonomia \(x=t_vg\), temos
\[
t_w(t_vg)t_w^{-1}=t_{v+(I-H)w}g.
\]
Como \((I-H)\Lambda=D\), a órbita é exatamente
\[
\boxed{\operatorname{Cl}(t_vg)
=\{t_{v+d}g:d\in D/2^kD\}.}
\]
A ação de \(g\) não amplia essa órbita, pois \((H-I)v\in D\).
Como \(D\) é livre de posto 2,
\[
\boxed{|\operatorname{Cl}(t_vg)|=|D/2^kD|=2^{2k}.}
\]
Assim, as classes de elementos de holonomia têm tamanho finito que
cresce quadraticamente em \(2^k\); as classes de translações têm
tamanho no máximo 2.

O resultado vale separadamente para M1, M2 e M3, cujas matrizes
\(H-I\) têm imagem de posto 2. O verificador checa involutividade,
posto e as identidades de conjugação para \(k=1,\ldots,8\); a fórmula
geral decorre da estrutura livre de \(D\), não de extrapolação numérica.

## Limites

A análise refere-se aos quocientes dos modelos codificados. Não
identifica a colagem original C15, não resolve \(Wh(C_{15})\) e não
deve ser lida como classificação topológica da colagem.
