# Etapa 223 — Quociente diédrico D₈, classes não abelianas e módulos de dimensão dois — 15/12/2026

## 1. Pergunta e escopo

A Etapa 222 tratou o quociente não abeliano (G\twoheadrightarrow S_3) e a representação regular de dimensão seis. Aqui testamos outro quociente finito e comparamos duas representações de dimensão dois, uma irredutível e outra redutível. Também contamos classes de homomorfismos no recorte em que o terceiro gerador é enviado à identidade.

Mantemos a apresentação
[
G=\langle a,b,c\mid [a,[c,b^{-1}]],\ [b,[a,c^{-1}]]\rangle.
]
A contagem e os cálculos abaixo são específicos ao recorte (c\mapsto 1); não são uma classificação de toda a variedade de representações de (G).

## 2. O quociente diédrico

Escreva
[
D_8=\langle r,s\mid r^4=s^2=1,\ srs=r^{-1}\rangle,
]
o grupo de simetrias do quadrado, de ordem oito. Atribua
[
a\mapsto r,\qquad b\mapsto s,\qquad c\mapsto 1.
]
Como (c=1), ambos os relatores de (G) são enviados à identidade. Como (r,s) geram (D_8), obtemos um epimorfismo (G\twoheadrightarrow D_8).

## 3. Classes no conjunto não abeliano (H^1)

Para a ação trivial de (G) em (D_8), (H^1(G;D_8)) é o conjunto pontuado dos homomorfismos (G\to D_8), módulo conjugação simultânea. Restringindo-nos à fatia (c\mapsto1), qualquer par ordenado ((x,y)\in D_8^2) define um homomorfismo, pois os relatores se anulam automaticamente.

A enumeração exata dos 64 pares, agrupados pelas órbitas da conjugação simultânea, dá:

- **28 classes** de homomorfismos na fatia (c\mapsto1);
- **24 pares geradores** (isto é, epimorfismos para (D_8));
- **6 classes de conjugação** de epimorfismos nessa fatia.

Representantes das seis classes geradoras, com a convenção (r^i s^j), são
[
(r^2s,r^3),\ (r^2s,r^3s),\ (r^3,r^2s),\
(r^3,r^3s),\ (r^3s,r^2s),\ (r^3s,r^3).
]
A enumeração é reproduzida no script. O resultado não afirma que existam apenas seis epimorfismos (G\twoheadrightarrow D_8) em geral: apenas seis classes no recorte (c\mapsto1).

## 4. Duas representações de dimensão dois

### 4.1 Representação irredutível padrão

Sobre (\mathbb C^2), tome
[
\rho_{\mathrm{std}}(a)=
\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
\rho_{\mathrm{std}}(b)=
\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
\rho_{\mathrm{std}}(c)=I.
]
As matrizes satisfazem (R^4=S^2=I) e (SRS=R^{-1}); geram uma cópia fiel de (D_8). A representação é irredutível sobre \(\mathbb C\).

### 4.2 Representação redutível (1\oplus\chi)

Considere
[
\rho_{\mathrm{split}}(a)=I,\quad
\rho_{\mathrm{split}}(b)=
\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
\rho_{\mathrm{split}}(c)=I.
]
Ela é a soma do caráter trivial com o caráter unidimensional que envia (b\mapsto-1) e (a,c\mapsto1). É uma representação de (G) que fatora por (D_8\to C_2); não é fiel.

## 5. Diferenciais de Fox e cohomologia

Aplicamos \(\operatorname{Hom}_{\mathbb ZG}(-,V)\) à resolução celular assférica de comprimento dois, usando as seis derivadas de Fox já registradas nas Etapas 220 e 222. Para um módulo (V\) de dimensão dois, o complexo tem dimensões
[
0\longrightarrow V\xrightarrow{\delta^0}V^3
\xrightarrow{\delta^1}V^2\longrightarrow0.
]
O script avalia as palavras de Fox nas matrizes sem permutar fatores e verifica exatamente \(\delta^1\delta^0=0\).

| Módulo | \(\operatorname{rank}\delta^0\) | \(\operatorname{rank}\delta^1\) | \(\dim H^0\) | \(\dim H^1\) | \(\dim H^2\) |
|---|---:|---:|---:|---:|---:|
| Padrão irredutível | 2 | 2 | 0 | 2 | 2 |
| Trivial \(\oplus\) caráter | 1 | 0 | 1 | 5 | 4 |

As dimensões seguem de
[
\dim H^0=2-r_0,\quad
\dim H^1=6-r_0-r_1,\quad
\dim H^2=4-r_1.
]
Logo, os dois módulos bidimensionais têm cohomologias distintas. A diferença não é apenas terminológica: os postos dos diferenciais e as dimensões de (H^i) mudam.

## 6. Interpretação e limites

1. O quociente (D_8) fornece um segundo exemplo finito não abeliano, independente do (S_3) da Etapa 222.
2. Na fatia (c=1), a cohomologia não abeliana com coeficientes triviais em (D_8) contém 28 classes, das quais seis são classes de epimorfismos.
3. A comparação dos dois módulos de dimensão dois distingue a representação irredutível fiel da soma redutível que fatora por (C_2): (\dim H^1=2) contra (5).
4. Não calculamos aqui a estrutura algébrica completa dos grupos (H^1(G;V)), os loci de salto de toda a variedade de representações, nem a cohomologia para todos os quocientes finitos.
5. Nenhuma afirmação de originalidade ou prioridade é feita.

## 7. Auditoria reproduzível

O script `scripts/borromean_d8_two_dimensional.py`:
- enumera (D_8) e verifica as leis de grupo;
- confirma que os relatores são identidade para (a=r,b=s,c=1);
- enumera as 64 atribuições ((a,b)), calcula órbitas de conjugação e identifica os pares geradores;
- constrói os dois módulos de dimensão dois;
- avalia os diferenciais de Fox sobre inteiros;
- verifica \(\delta^1\delta^0=0\), postos e dimensões cohomológicas.

Todos os cálculos matriciais usam aritmética exata sobre \(\mathbb Q\); como as matrizes têm entradas racionais, os postos coincidem sobre \(\mathbb C\).

## 8. Referências e continuidade

- R. H. Fox, “Free differential calculus. I. Derivation in the free group ring”, *Annals of Mathematics* 57 (1953), 547–560.
- K. S. Brown, *Cohomology of Groups*, Graduate Texts in Mathematics 87, Springer, 1982.
- Etapas 219–222 deste diário: resolução assférica de Fox, derivadas completas, caracteres de posto um e representação regular de (S_3).

Bibliografia preliminar e não exaustiva. A próxima etapa deve testar se a distinção observada persiste para outros quocientes finitos e famílias de módulos, sem extrapolar a partir destes exemplos.
