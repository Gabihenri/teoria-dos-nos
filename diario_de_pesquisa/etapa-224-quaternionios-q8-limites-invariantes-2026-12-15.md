# Etapa 224 — O grupo dos quatérnios Q₈ e limites dos invariantes cohomológicos — 15/12/2026

## 1. Pergunta

A Etapa 223 produziu um quociente diédrico (D_8) e dois módulos bidimensionais com cohomologias diferentes. Agora substituímos (D_8) pelo grupo dos quatérnios (Q_8), que também tem ordem oito, mas não é isomorfo a (D_8). Perguntamos se a contagem de classes na fatia (c=1) e as dimensões cohomológicas do módulo irredutível fiel detectam essa diferença.

A apresentação permanece
[
G=\langle a,b,c\mid [a,[c,b^{-1}]], [b,[a,c^{-1}]]\rangle.
]
Como antes, a fatia (c\mapsto1) anula automaticamente os dois relatores.

## 2. O quociente Q₈

Escreva
[
Q_8=\{\pm1,\pm i,\pm j,\pm k\},\qquad
i^2=j^2=k^2=ijk=-1.
]
Atribuímos
[
a\mapsto i,\qquad b\mapsto j,\qquad c\mapsto1.
]
Como (i,j) geram (Q_8), essa atribuição define um epimorfismo (G\twoheadrightarrow Q_8).

O grupo (Q_8) não é isomorfo ao grupo diedral de ordem oito: em (Q_8), os únicos elementos de ordem dois são (1) e (-1); em (D_8), há cinco elementos de ordem no máximo dois. Essa diferença estrutural não depende de escolhas de apresentação.

## 3. Enumeração de (H^1) na fatia (c=1)

Para a ação trivial de (G) em (Q_8), as classes de (H^1(G;Q_8)) são homomorfismos módulo conjugação simultânea. Na fatia (c=1), cada par ((x,y)\in Q_8^2) define um homomorfismo.

A enumeração completa dos 64 pares fornece:

| Quantidade | (Q_8) | (D_8) (Etapa 223) |
|---|---:|---:|
| Pares / homomorfismos | 64 | 64 |
| Classes por conjugação | 28 | 28 |
| Pares que geram o grupo | 24 | 24 |
| Classes de epimorfismos | 6 | 6 |

Portanto, esses números não distinguem os dois grupos. A coincidência é um resultado da enumeração finita realizada, não uma afirmação de que os conjuntos de homomorfismos ou as ações de conjugação sejam naturalmente identificados.

## 4. Representação complexa irredutível de dimensão dois

Considere
[
\rho(i)=
\begin{pmatrix} \,i&0\\0&-i\end{pmatrix},
\qquad
\rho(j)=
\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
\rho(k)=\rho(i)\rho(j),
\qquad \rho(c)=I.
]
As matrizes satisfazem
[
\rho(i)^2=\rho(j)^2=-I,\qquad
\rho(i)\rho(j)=-\rho(j)\rho(i).
]
Logo definem uma representação fiel de (Q_8). Ela é irredutível sobre (\mathbb C): os autoespaços de (\rho(i)) são as duas retas coordenadas, e (\rho(j)) permuta essas retas, de modo que nenhuma delas é invariante sob o grupo inteiro.

A avaliação dos relatores é identidade porque (c) atua trivialmente.

## 5. Comparação dos diferenciais de Fox

Aplicando a mesma convenção de módulos à resolução de Fox, o complexo para cada módulo de dimensão dois tem dimensões (2,6,4). Os cálculos exatos produzem:

| Quociente e módulo | (\operatorname{rank}\delta^0) | (\operatorname{rank}\delta^1) | ((\dim H^0,\dim H^1,\dim H^2)) |
|---|---:|---:|---:|
| (D_8), padrão fiel | 2 | 2 | (0, 2, 2) |
| (Q_8), irredutível fiel | 2 | 2 | (0, 2, 2) |
| (S_3), padrão irredutível | 2 | 2 | (0, 2, 2) |

As dimensões seguem diretamente de
[
\dim H^0=2-r_0,\quad
\dim H^1=6-r_0-r_1,\quad
\dim H^2=4-r_1.
]
No caso de (Q_8), as matrizes têm entradas em (\mathbb Q(i)). O posto calculado exatamente nesse corpo coincide com o posto complexo; não se usa aproximação numérica.

## 6. Conclusão: um limite de discriminação

Esta etapa estabelece uma constatação negativa útil:

- a contagem de classes de homomorfismos na fatia (c=1) coincide para (D_8) e (Q_8);
- o módulo fiel irredutível de dimensão dois produz as mesmas dimensões de cohomologia para (D_8), (Q_8) e (S_3);
- portanto, esses invariantes numéricos, isoladamente, não identificam o quociente finito.

Isso não prova que os sistemas locais sejam equivalentes, nem que os anéis de cohomologia, produtos cup, módulos de cohomologia ou variedades de representações coincidam. Esses dados mais finos podem distinguir os exemplos e constituem uma direção natural para a continuação.

## 7. Auditoria reproduzível

O script `scripts/borromean_q8_comparison.py`:
1. enumera os elementos e as leis de (D_8) e (Q_8);
2. enumera os 64 pares na fatia (c=1), suas órbitas e os pares geradores;
3. constrói a representação complexa fiel de (Q_8);
4. avalia os seis diferenciais de Fox sobre matrizes exatas;
5. verifica (\delta^1\delta^0=0) e calcula os postos sobre os racionais gaussianos;
6. compara com os módulos padrão de (D_8) e (S_3).

A execução esperada termina com as verificações PASS registradas no próprio script.

## 8. Classificação e limites

**Demonstrado por enumeração finita e cálculo matricial exato:** os números da tabela de classes na fatia (c=1), as relações da representação de (Q_8), os postos dos diferenciais e as dimensões cohomológicas listadas.

**Não estabelecido:** classificação de todos os epimorfismos (G\to Q_8) sem a restrição (c=1); equivalência de módulos entre os três quocientes; igualdade de produtos cup ou de anéis de cohomologia; classificação dos loci de salto em toda a variedade de representações.

Não há alegação de originalidade ou prioridade. Bibliografia permanece preliminar.

## 9. Referências e continuidade

- R. H. Fox, “Free differential calculus. I. Derivation in the free group ring”, *Annals of Mathematics* 57 (1953), 547–560.
- K. S. Brown, *Cohomology of Groups*, Graduate Texts in Mathematics 87, Springer, 1982.
- Etapas 219–223 deste diário: resolução de Fox, sistemas locais de posto um, representação regular de (S_3), quociente (D_8) e módulos bidimensionais.

**Próxima etapa sugerida:** investigar produtos cup e dados de cohomologia mais finos para os módulos (D_8), (Q_8) e (S_3), verificando se conseguem separar exemplos que as dimensões de (H^i) não distinguem.
