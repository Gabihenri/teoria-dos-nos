# Etapa 514 — grupos fundamentais: Hopf e unlink — 15/12/2026

## 1. Complemento do enlace de Hopf

O exterior do enlace de Hopf é (T^2\times I), que se retrai por deformação sobre (T^2). Logo,
[
\pi_1(S^3\setminus H)\cong\pi_1(T^2)
=\langle a,b\mid aba^{-1}b^{-1}=1\rangle
\cong\mathbb Z^2.
]
Os geradores podem ser tomados como meridianos das duas componentes. A relação comutadora expressa que eles comutam no grupo do complemento.

A estrutura celular padrão do toro tem uma célula em dimensão zero, duas em dimensão um e uma em dimensão dois. Após abelianização, as fronteiras celulares são nulas; portanto (H_1(T^2;\mathbb Z)\cong\mathbb Z^2), consistente com a abelianização do grupo.

## 2. Complemento do unlink de duas componentes

O complemento do unlink de duas componentes é um handlebody de gênero dois (equivalentemente, tem o tipo de homotopia de (S^1\vee S^1)). Assim,
[
\pi_1(S^3\setminus U_2)\cong F_2=\langle a,b\mid\ \rangle,
]
o grupo livre não abeliano em dois geradores. Sua abelianização também é (\mathbb Z^2), portanto apenas (H_1) não distingue esses complementos.

## 3. Testemunha não abeliana

O script atribui aos geradores de (F_2) duas permutações não comutativas de (S_3). Isso define um homomorfismo de (F_2) cuja imagem é não abeliana, provando que (F_2) não é abeliano. Em contraste, toda imagem de (\mathbb Z^2) é gerada por elementos comutantes.

A verificação computacional é uma testemunha finita da não comutatividade, não uma prova independente da identificação topológica do complemento do unlink como handlebody.

## 4. Comparação

| Invariante | Hopf | Unlink de 2 componentes |
|---|---|---|
| Grupo fundamental | (\mathbb Z^2) | (F_2) |
| Abelianização | (\mathbb Z^2) | (\mathbb Z^2) |
| Abeliano? | Sim | Não |
| Número de ligação | (+1) (orientado positivo) | (0) |

A comparação mostra por que a abelianização, embora recupere (H_1), perde informação não abeliana presente no grupo fundamental.

## 5. Verificador e limites

`scripts/hopf_group_stage514.py` verifica a relação comutadora, as matrizes de fronteira celulares do toro e uma representação não abeliana de (F_2) em (S_3). Não é um algoritmo geral para calcular grupos fundamentais a partir de diagramas arbitrários.

## Bibliografia preliminar

- D. Rolfsen, *Knots and Links*, capítulos sobre grupos de nós e enlaces.
- C. C. Adams, *The Knot Book*, complementos e grupos fundamentais.
- A. Hatcher, *Algebraic Topology*, para grupos fundamentais e complexos celulares.

Bibliografia preliminar; edição e paginação devem ser conferidas antes de citações formais. Nenhuma alegação de originalidade ou prioridade.

## Homologação

Aguardar CI. A Etapa 513 foi homologada em execução posterior, registrada separadamente no índice e diário.

## Auditoria e homologação

A primeira execução (`49607021265`) falhou porque o script importava SymPy, mas o workflow não instalava essa dependência. A auditoria do log identificou o problema de ambiente, não uma falha matemática. O verificador foi simplificado para Python padrão, sem dependência externa.

A execução seguinte, `49607089478`, terminou com **success**; job `verify` (`152765899387`) aprovado. Foram confirmadas a relação comutadora do grupo do Hopf, as fronteiras celulares nulas do toro e a testemunha não comutativa em (S_3) para (F_2). Etapa 514 homologada no escopo documentado.


## Correção da auditoria cruzada — Etapa 554

A revisão detectou que a versão anterior do verificador atribuía incorretamente \(\chi(T^2)=1\). O script foi corrigido para calcular \(1-2+1=0\), e para confirmar os postos de homologia \(H_0=1\), \(H_1=2\), \(H_2=1\). A CI da correção, execução `49622307028`, job `verify`, concluiu com sucesso. O grupo fundamental \(\mathbb Z^2\) e a identificação do exterior do Hopf como \(T^2\times I\) permanecem inalterados.
