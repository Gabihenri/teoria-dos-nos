# Etapa 583-CZ.3-AH.7.430 — geradores de Sinnott e compatibilidade simultânea em C15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo e distinção de grupos

A etapa AH.7.429 determinou, pelo teorema de Sinnott, que o grupo de unidades circulares do subcampo real máximo coincide com o grupo completo de unidades, pois o número de classes é 1. Faltava escrever os geradores provenientes de todos os divisores (r>1) do condutor 15 e, sobretudo, impor a colagem em (mathbb F_{25}) antes de projetar em (mathbb F_{81}).

Escrevemos (t) para a imagem de (zeta_{15}). Os divisores relevantes são (r=3,5,15).

## 2. Contribuições dos condutores próprios

Para (r=3), o subcampo real máximo de (mathbb Q(zeta_3)) é (mathbb Q); a contribuição à unidade real é apenas torsão/racional e não fornece posto livre.

Para (r=5), o subcampo real é (mathbb Q(zeta_5+zeta_5^{-1})=mathbb Q(sqrt5)). Uma unidade fundamental é
\[
u_5=1+zeta_5+zeta_5^{-1}
=1+t^3+t^{-3}.
\]
Ela tem norma (-1) em (mathbb Q(sqrt5)), logo gera, junto com (-1), o grupo de unidades desse subcampo.

Para (r=15), as unidades reais ciclotômicas podem ser representadas por
\[
\eta_a=\frac{(1-t^a)(1-t^{-a})}{(1-t)(1-t^{-1})},
\qquad a\in(\mathbb Z/15)^\times/\{\pm1\}.
\]
Há quatro classes, representadas por (a=1,2,4,7), e (eta_1=1). Assim, os três elementos não triviais são (eta_2,eta_4,eta_7).

Pela definição de Sinnott, o grupo circular é gerado pelas normas das unidades ciclotômicas provenientes de todos os divisores do condutor, intersectado com o grupo de unidades. Para (15), as contribuições não triviais de posto livre vêm do condutor 5 (unidade (u_5)) e do condutor 15 (as (eta_a)); o condutor 3 não acrescenta posto. Com o resultado ([E(K^+):C(K^+)]=1) da etapa AH.7.429, esse conjunto gera o grupo completo (E(K^+)). Não afirmamos que os três (eta_a), isoladamente, o gerem.

## 3. Reduções em D = F25

Na colagem interna, (t\mapsto s), onde (s^2+s+1=0). Então
\[
\bar u_5=1+s^3+s^{-3}=1+1+1=3\in\mathbb F_5^\times\subset\mathbb F_{25}^\times.
\]
E, como nas etapas AH.7.427–428,
\[
\bar\eta_2=\bar\eta_4=\bar\eta_7=1.
\]

A imagem de (mu_6=\mathcal O_3^\times) em (mathbb F_{25}^\times) é
\[
H_6=\{\pm1,\pm s,\pm s^2\},
\]
grupo de ordem 6. O elemento (3\in\mathbb F_5^\times) tem ordem 4 e não pertence a (H_6), mas (3^2=4=-1) pertence. Portanto, para um produto (u_5^n\eta_2^{a_2}\eta_4^{a_4}\eta_7^{a_7}) ser compatível com alguma unidade de (mathcal O_3), é necessário e suficiente, quanto a essa componente, que (n) seja par; as (eta_a) não alteram a redução em D.

## 4. Reduções em F81 e efeito da compatibilidade

Na componente externa, (t\mapsto x), com (Phi_5(x)=0), e (y=1+x) tem ordem 40. Os cálculos em
\[
\mathbb F_3[x]/(x^4+x^3+x^2+x+1)
\]
dão
\[
\bar u_5=1+x^3+x^{-3}=1+x^3+x^2=y^{15},
\]
e, conforme a etapa AH.7.428,
\[
\bar\eta_2=\bar\eta_7=y^{35},\qquad
\bar\eta_4=y^{25}.
\]
Logo todas as reduções das unidades reais circulares de (K^+) pertencem a (langle yangle), de ordem 40.

A condição interna força (n) par. Assim, a contribuição de (u_5) compatível com (mu_6) é gerada na componente F81 por
\[
\bar u_5^2=y^{30},
\]
de ordem 4. As (eta_a) geram (langle y^{35},y^{25}angle=langle y^5angle), de ordem 8. Juntas, as contribuições ainda estão em (langle yangle), e geram exatamente
\[
\langle y^{30},y^{35},y^{25}\rangle
=\langle y^5\rangle,
\]
de ordem 8. O gerador (-1) da componente (mathcal O_3) pode ser escolhido para corresponder a (3^2=-1) em D; sua primeira coordenada em (mathbb F_3^\times) é (-1). A imagem simultânea do subgrupo circular compatível é, portanto, gerada por ((-1,y^{30})) e ((1,y^5)), e tem ordem (2\cdot8=16).

## 5. Limite exato do resultado

O cálculo acima descreve a imagem em (K_1(C_0)=\mathbb F_3^\times\times\mathbb F_{81}^\times) das unidades reais circulares compatíveis, isto é, da parte (E(K^+)) junto à componente (mathcal O_3). O anel (mathcal O_{15}) é o corpo ciclotômico total, cujas unidades têm também raízes da unidade (mu_{30}); a extensão da análise a todas as unidades de (mathcal O_{15}^\times) exige tratar explicitamente a parte não real e sua compatibilidade em D. Portanto, não identificamos ainda esta imagem com a imagem total de (K_1(B)).

A etapa AH.7.424 já fornece um subgrupo de ordem 80 da imagem global (K_1(A)\oplus K_1(B)\to K_1(C_0)). O subgrupo de ordem 16 calculado aqui é compatível com e está contido no subgrupo previamente conhecido; não reduz mais o limite para a fronteira. A ordem da imagem da fronteira continua sendo 1 ou 2, e a classe de (F_3^{(4)}) em (\operatorname{Wh}(C_{15})) permanece indeterminada.

## 6. Classificação

**Demonstrado:** lista explícita das contribuições circulares de condutores 5 e 15; reduções exatas em F25 e F81; condição de compatibilidade (n\equiv0\pmod2) para a potência de (u_5); imagem do subgrupo circular real compatível de ordem 16.

**Ainda aberto:** imagem das raízes da unidade (mu_{30}) e das unidades totais não reais; imagem completa de (K_1(B)); decisão da fronteira; classe final em (\operatorname{Wh}(C_{15})).

Nenhum script do repositório foi executado ou alterado nesta etapa. Nenhuma CI remota foi declarada.

## Referências

- R. Washington, *Introduction to Cyclotomic Fields*, seção sobre unidades circulares.
- W. Sinnott, teorema de índice para unidades circulares; a definição por normas sobre divisores do condutor é reproduzida em https://www.avcr.cz/export/sites/avcr.cz/cs/veda-a-vyzkum/.content/dsc/dsc-teze/kucera_teze_dsc.pdf.
- R. Sharifi, *Iwasawa Theory*, Teorema 4.3.4 (fórmula de índice para o subcampo real máximo): https://math.ucla.edu/~sharifi/notes/iwasawa-ch04.html.


## Nota de auditoria posterior — 31/12/2026

As reduções de \(\eta_2,\eta_4,\eta_7\) usadas nesta etapa devem ser substituídas pelas identidades auditadas:
\[
\eta_2=\eta_7=y^{10},\qquad \eta_4=1.
\]
Logo \(\langle\eta_2,\eta_4,\eta_7\rangle\) tem imagem de ordem 4, não 8. Com \(u_5^2\mapsto y^{30}\), a imagem das unidades reais compatíveis descritas aqui tem ordem 8, não 16. A compatibilidade que força o expoente de \(u_5\) a ser par permanece válida. Esta nota não altera a inclusão inferior de ordem 80 produzida pela unidade separada \(1+t\), nem prova a inclusão superior da imagem total. Ver auditoria AH.7.431.
