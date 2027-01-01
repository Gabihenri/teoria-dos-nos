# AH.7.784-C15 — pré-imagens e colagem por produto amalgamado

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53131378709`; job `verify`, etapa `Verify preimage and amalgam lemma`, sucesso).

Seja \(\pi:E\twoheadrightarrow S_4\) qualquer extensão, com
núcleo K. Para dois Sylow 2 distintos P,Q, AH.782 dá
\(P\cap Q=V_4\) e \(\langle P,Q\rangle=S_4\). Logo
\[
\pi^{-1}(P)\cap\pi^{-1}(Q)=\pi^{-1}(V_4),
\qquad
\langle\pi^{-1}(P),\pi^{-1}(Q)\rangle=E.
\]
A segunda igualdade segue porque o subgrupo gerado contém K e
projeta sobre todo S4.

Se se escolhem seções locais \(s_P:P\to E\) e
\(s_Q:Q\to E\) que coincidem em V4, a propriedade universal
do produto amalgamado fornece um homomorfismo
\[
P*_{V_4}Q\longrightarrow E.
\]
Isso ainda não fornece uma seção S4→E. É necessário provar que
o núcleo da projeção natural
\(P*_{V_4}Q\twoheadrightarrow S_4\) é anulado pelo homomorfismo
induzido. Assim, a compatibilidade no V4 comum é necessária, mas
não suficiente: faltam as relações adicionais de S4.

Este é o obstáculo preciso para uma estratégia de colagem local.
O resultado vale para qualquer extensão sobre S4, inclusive a
integral com núcleo C0, mas não decide se as relações adicionais
podem ser satisfeitas nessa extensão específica.

O verificador confirma a estrutura P∩Q=V4 e geração de S4; as
identidades de pré-imagens seguem formalmente para qualquer
epimorfismo de grupos.

Verificador: `verificadores/ah7784_c15_preimage_amalgam_lemma.py`.
