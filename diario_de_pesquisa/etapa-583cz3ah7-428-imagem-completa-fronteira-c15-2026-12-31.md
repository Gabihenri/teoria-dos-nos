# Etapa 583-CZ.3-AH.7.428 — imagem completa da colagem externa em C15 e ordem da fronteira

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo e correção de escopo

A etapa AH.7.427 calculou a redução de \(\mu_{30}\), mas a questão pendente era maior: determinar a imagem de todo \(K_1(A)\oplus K_1(B)\) em
\[
K_1(C_0)=\mathbb F_3^\times\times\mathbb F_{81}^\times,
\qquad |K_1(C_0)|=160.
\]
Nesta etapa controlamos as unidades dos dois blocos, impondo a compatibilidade no quadrado de Milnor. A conclusão é que a imagem de \(\Delta\) tem exatamente ordem 80 e, portanto, a fronteira externa tem ordem 2.

Uma precisão em relação à etapa anterior: para um produto geral de geradores circulares, a redução de \(1-\zeta_{15}\) não precisa ter expoente múltiplo de 4 isoladamente, pois razões provenientes do divisor 5 também contribuem no resíduo \(\mathbb F_5^\times\). A condição correta força o expoente a ser **par**, que é exatamente o necessário para a conclusão no fator \(\mathbb F_{81}\).

## 2. Por que as unidades circulares dão todas as unidades de \(\mathcal O_{15}\)

Seja \(E_{15}=\mathcal O_{15}^\times\), com \(\mathcal O_{15}=\mathbb Z[\zeta_{15}]\), e seja \(C_{15}^{\mathrm{circ}}\) o grupo de unidades circulares. A descrição padrão de Kučera gera esse grupo por raízes da unidade, unidades \(1-\zeta_{15}^a\) quando são unidades e razões
\[
\frac{1-\zeta_{15}^a}{1-\zeta_{15}^b}
\quad\text{com}\quad
\gcd(a,15)=\gcd(b,15).
\]
Para \(15\), os geradores podem ser organizados em:
- raízes de unidade \(\mu_{30}\);
- \(\lambda=1-\zeta_{15}\), cuja norma é \(\Phi_{15}(1)=1\), portanto é unidade;
- \(u_a=(1-\zeta_{15}^a)/(1-\zeta_{15})\), para \(a\) coprimo com 15;
- razões da classe \(\gcd(a,15)=3\), vindas do subcampo de condutor 5;
- razões da classe \(\gcd(a,15)=5\), vindas do subcampo de condutor 3.

O campo real \(K^+=\mathbb Q(\zeta_{15}+\zeta_{15}^{-1})\) tem grau 4 e discriminante 225. O limite de Minkowski é
\[
\frac{4!}{4^4}\sqrt{225}=\frac{45}{32}<2,
\]
logo todo ideal de classe contém um ideal integral de norma 1 e \(h^+=1\). Pelo teorema do índice de Sinnott para unidades circulares do campo ciclotômico de condutor 15,
\[
[E_{15}:C_{15}^{\mathrm{circ}}]
=2^c h^+,
\qquad c=2^{2-2}+1-2=0.
\]
Consequentemente,
\[
\boxed{E_{15}=C_{15}^{\mathrm{circ}}.}
\]
Assim, controlar os geradores circulares acima controla o grupo completo de unidades, não apenas um subgrupo de índice desconhecido.

## 3. Resíduo no bloco \(B\): compatibilidade força a imagem em \(\langle y\rangle\)

Usamos
\[
D=\mathbb F_{25}=\mathbb F_5[s]/(s^2+s+1),
\qquad
C_0=\mathbb F_3\times\mathbb F_{81},
\]
com \(s\) de ordem 3, \(x\) de ordem 5 e \(y=1+x\) de ordem 40. Ponha
\[
g=1-s\in\mathbb F_{25}^\times,
\qquad \lambda_0=1-x\in\mathbb F_{81}^\times.
\]
Os cálculos exatos dão
\[
\operatorname{ord}(g)=24,\quad
\mathbb F_5^\times=\langle g^6\rangle,\quad
\overline{\mu_6}=\langle g^4\rangle,
\]
e
\[
\operatorname{ord}(\lambda_0)=80,\quad
\langle y\rangle\text{ é o único subgrupo de ordem }40
\text{ de }\mathbb F_{81}^\times.
\]

Considere um produto de geradores circulares. Escrevendo apenas os expoentes relevantes no resíduo \(D\), sua redução tem a forma
\[
g^{e+6m+4n},
\]
onde:
- \(e\) é o expoente de \(\lambda\);
- \(g^{6m}\) reúne as razões do divisor 5, cujas reduções estão em \(\mathbb F_5^\times\);
- \(g^{4n}\) reúne raízes de unidade, razões do divisor 3 e as unidades \(u_a\), cujas reduções estão em \(\langle g^4\rangle=\overline{\mu_6}\).

Para que uma unidade de \(\mathcal O_{15}\) possa ser colada a uma unidade de \(\mathcal O_3\), sua redução em \(D\) deve pertencer a \(\overline{\mu_6}\). Portanto
\[
e+6m+4n\equiv0\pmod4
\quad\Longrightarrow\quad
e\equiv2m\pmod4
\quad\Longrightarrow\quad
\boxed{e\text{ é par}.}
\]

No fator \(\mathbb F_{81}\):
- \(\lambda\) reduz a \(\lambda_0=1-x\), de ordem 80;
- cada \(u_a\) reduz a \((1-x^a)/(1-x)\), que pertence a \(\langle y\rangle\);
- cada razão com \(\gcd(a,15)=3\) reduz a uma razão \((1-x^a)/(1-x^b)\), também em \(\langle y\rangle\), pois ambas as parcelas são \(\lambda_0\) vezes um elemento de \(\langle y\rangle\);
- razões com \(\gcd(a,15)=5\) reduzem a raízes de unidade \(\pm1\);
- \(\mu_{30}\) reduz em \(\langle y\rangle\), pois \(x=y^{32}\).

Como \(e\) é par e \(\lambda_0\) tem ordem 80, \(\lambda_0^e\) pertence ao único subgrupo de ordem 40, \(\langle y\rangle\). Logo toda unidade de \(\mathcal O_{15}\) compatível com uma unidade de \(\mathcal O_3\) tem redução em \(\mathbb F_{81}\) pertencente a \(\langle y\rangle\). Pela descrição estrutural da etapa AH.7.426, isso controla a imagem de \(K_1(B)\) no quadrado externo.

## 4. Resíduo no bloco \(A\)

A colagem interna do bloco \(A\) é
\[
A=\mathbb Z\times_{\mathbb F_5}\mathbb Z[\zeta_5].
\]
As unidades de \(\mathbb Z[\zeta_5]\) são geradas por \(\mu_{10}\) e pela unidade fundamental real
\[
\varphi=1+\zeta_5+\zeta_5^{-1}.
\]
Na redução para \(\mathbb F_5\), \(\zeta_5\mapsto1\) e \(\varphi\mapsto3\), elemento de ordem 4. Para que a componente inteira \(\pm1\) seja compatível, o expoente de \(\varphi\) precisa ser par. No fator \(\mathbb F_{81}\), o verificador obtém
\[
x=y^{32},\qquad \varphi=1+x+x^{-1}=y^5.
\]
Assim, as unidades compatíveis de \(A\) também têm segunda coordenada em \(\langle y\rangle\) e primeira coordenada em \(\mathbb F_3^\times\). Como o alvo é produto de corpos, o determinante de qualquer classe de \(K_1(A)\) é a redução de uma unidade de \(A\); portanto nenhuma classe de \(K_1(A)\) acrescenta uma coordenada fora desse subgrupo.

Concluímos
\[
\operatorname{im}\Delta
\subseteq \mathbb F_3^\times\times\langle y\rangle.
\]

## 5. A inclusão inversa: unidades explícitas em \(B\)

A unidade \(1+t\in B\) e a unidade \(-1\) têm reduções
\[
1+t\longmapsto(2,y),\qquad
-1\longmapsto(2,-1).
\]
Como \(y^{20}=-1\),
\[
(2,y)(2,-1)=(1,-y)=(1,y^{21}).
\]
E \(\gcd(21,40)=1\), logo \((1,y^{21})\) gera \(\{1\}\times\langle y\rangle\). Multiplicando por \((2,-1)\), obtemos também \((2,1)\). Portanto
\[
\mathbb F_3^\times\times\langle y\rangle
\subseteq\operatorname{im}\Delta.
\]
Com a inclusão da seção anterior,
\[
\boxed{
\operatorname{im}\Delta
=\mathbb F_3^\times\times\langle y\rangle,
\qquad |\operatorname{im}\Delta|=2\cdot40=80.
}
\]

## 6. Ordem exata da fronteira externa

Pela exatidão de Mayer–Vietoris no quadrado externo,
\[
\ker\partial=\operatorname{im}\Delta.
\]
Como \(|K_1(C_0)|=160\), segue
\[
\boxed{
|\operatorname{im}\partial|
=\frac{160}{80}=2,
\qquad
\operatorname{im}\partial\cong C_2.
}
\]
A dicotomia 1 ou 2 das etapas AH.7.424–427 está resolvida: a fronteira não é trivial.

## 7. Classificação e limites

**Demonstrado nesta etapa:**
1. a unidade circular gera todo \(\mathcal O_{15}^\times\), pelo índice de Sinnott e \(h^+=1\);
2. a compatibilidade em \(\mathbb F_{25}\) força o expoente de \(1-\zeta_{15}\) a ser par;
3. a imagem de \(K_1(B)\) e de \(K_1(A)\) no quadrado externo está contida em \(\mathbb F_3^\times\times\langle y\rangle\);
4. unidades explícitas de \(B\) geram esse subgrupo inteiro;
5. a imagem da fronteira externa tem ordem exatamente 2.

**Ainda em aberto:** identificar o elemento não nulo da fronteira em \(K_0(R)\), calcular as colagens internas dos blocos \(A\) e \(B\), e determinar a classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\). A ordem da fronteira externa, isoladamente, não determina a classe de Whitehead da unidade residual.

## 8. Verificador

Arquivo: `verificadores/ah7428_c15_residue_image.py`.

O script executa aritmética exata em \(\mathbb F_{81}\) e \(\mathbb F_{25}\), verificando ordens, potências e as identidades
\[
y^{32}=x,\qquad (1-x)^4=y^{34},\qquad
\frac{1-x^a}{1-x}\in\langle y\rangle\quad(a=1,2,3,4),
\]
bem como \(\operatorname{ord}(1-s)=24\), \(\mathbb F_5^\times=\langle(1-s)^6\rangle\) e \(\overline{\mu_6}=\langle(1-s)^4\rangle\).

**Execução local:** script executado com sucesso; todas as asserções passaram. **CI remota:** não executada nesta etapa.

## 9. Referências

- R. Sharifi, *Iwasawa Theory*, Teorema 4.3.4 (Sinnott), para o índice das unidades reais circulares: https://math.ucla.edu/~sharifi/notes/iwasawa-ch04.html.
- R. Kučera, *Circular units in a cyclotomic field*, para a descrição por geradores e o índice \(2^c h^+\): https://www.avcr.cz/export/sites/avcr.cz/cs/veda-a-vyzkum/.content/dsc/dsc-teze/kucera_teze_dsc.pdf.
- H. Bass, *Algebraic K-Theory*, capítulo XII, §8.3, para a sequência de Mayer–Vietoris dos quadrados de Milnor.
