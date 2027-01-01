# AH.7.554-C15 — naturalidade das mudanças de seção sob a conjugação M2–M3

**Data:** 31/12/2026

## Objetivo

Auditar se a isomorfia do ansatz construída em AH.552–553 transporta naturalmente as mudanças de seção e os automorfismos internos estudados em AH.540–549.

## Lema estrutural

Seja \(F:N_3\to N_2\) um isomorfismo de grupos que satisfaz

\[
F\circ\varphi_3=\varphi_2\circ F,\qquad F(u_3)=u_2.
\]

Para uma mudança de seção determinada por \(x\in N_3\), os dados transformam-se por

\[
\varphi_3'=\operatorname{Inn}(x)\circ\varphi_3,
\qquad u_3'=x\varphi_3(x)u_3.
\]

Definindo \(x_2=F(x)\), segue diretamente da propriedade homomórfica e da conjugação de \(\varphi\) que

\[
F\circ\varphi_3'=\operatorname{Inn}(x_2)\circ\varphi_2\circ F,
\qquad F(u_3')=x_2\varphi_2(x_2)u_2.
\]

Logo, a mudança de seção é natural sob a isomorfia: aplicar a mudança antes ou depois de transportar os dados produz os mesmos dados identificados por \(F\). O mesmo vale para conjugação interna, pois \(F\operatorname{Inn}(x)F^{-1}=\operatorname{Inn}(F(x))\).

## Verificador

Arquivo: `verificadores/ah7554_c15_section_change_naturality.py`.

O programa usa o transporte corrigido de AH.553, verifica a identidade de intertwining nos geradores, a preservação do elemento quadrado e testa as fórmulas de mudança de seção em um conjunto simétrico finito de elementos de \(N_3\), para todas as tuplas M2 admitidas pela auditoria AH.531.

A prova universal é o lema algébrico acima, condicionada à isomorfia de grupos e às identidades de intertwining. A enumeração finita é apenas um teste de regressão e não substitui a prova.

## Estado

A CI desta etapa está pendente. A conclusão permanece condicional à validação de AH.553 e à execução bem-sucedida do verificador AH.554.

## Limites

Mesmo com aprovação, o resultado se refere ao ansatz de classe dois e aos dados nele codificados. Não estabelece completude da parametrização de todas as extensões centrais, nem determina a classe de Whitehead em C15.
