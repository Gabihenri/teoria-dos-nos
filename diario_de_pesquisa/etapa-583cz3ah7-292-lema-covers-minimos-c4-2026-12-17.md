# Etapa 583-CZ.3-AH.7.292 — lema de covers mínimos e obstrução local de C4

**Data:** 17/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Questão

Investigar a conjectura:
\[
c_4(G)>0\Longrightarrow \mu(G)\le 2^{m-1}
\]
para uma família conectada de \(m\) geradores sobre um universo de \(m\) elementos, onde \(c_4>0\) equivale à existência de dois geradores distintos com pelo menos dois elementos em comum.

A AH.7.291 verificou a desigualdade em dimensão 6 por enumeração exaustiva, mas isso não fornece uma demonstração para todo \(m\).

## 2. Lema de obstrução local

Seja \(X\) um conjunto de cardinalidade \(r\), e seja \(\mathcal F=\{F_1,\ldots,F_t\}\) uma subfamília inclusion-minimal cuja união é \(X\). Suponha que todos os \(F_i\) tenham cardinalidade pelo menos 2.

A minimalidade implica que cada \(F_i\) possui um elemento privado:
\[
p_i\in F_i\setminus\bigcup_{j\ne i}F_j.
\]
Os \(p_i\) são distintos. Logo \(t\le r\).

Se \(t=r-1\), resta exatamente um elemento \(x\in X\setminus\{p_1,\ldots,p_{r-1}\}\). Como \(|F_i|\ge2\), cada \(F_i\) precisa conter, além de \(p_i\), algum elemento. Esse elemento não pode ser privado de outro gerador, pela definição de privacidade. Portanto, só pode ser \(x\), e
\[
\boxed{F_i=\{p_i,x\}\quad(1\le i\le r-1).}
\]
Assim, todo cover mínimo não-unitário com \(r-1\) geradores é uma estrela de pares. Em particular, quaisquer dois geradores desse cover intersectam exatamente em \(\{x\}\), e o subgrafo de incidência induzido não contém \(C_4\).

**Corolário local:** se uma subfamília minimal contém um par de geradores cuja interseção tem cardinalidade pelo menos 2, então seu tamanho é no máximo \(r-2\).

A hipótese de não-unitariedade é essencial. Com singletons, um cover minimal de \(r-1\) geradores pode conter um singleton e um conjunto maior; por isso, o lema não deve ser aplicado indiscriminadamente ao sistema inteiro quando há geradores unitários.

## 3. Auditoria computacional independente

Foi criado um verificador que percorre, para \(r=2,3,4,5\), todas as escolhas de \(r-1\) subconjuntos não-unitários distintos de \(X=[r]\), retendo apenas covers inclusion-minimais de \(X\).

Contagens observadas:
| \(r\) | Covers mínimos não-unitários com \(r-1\) geradores |
|---:|---:|
| 2 | 1 |
| 3 | 3 |
| 4 | 4 |
| 5 | 5 |

Em cada caso, todos os covers são exatamente as \(r\) estrelas possíveis, uma para cada escolha do centro \(x\). O verificador também confirma que as interseções de quaisquer dois geradores são o singleton formado pelo centro.

Arquivos:
- \`scripts/verify_stage583cz3ah7_292_minimal_cover_c4_lemma.py\`
- \`scripts/tests/test_stage583cz3ah7_292_minimal_cover_c4_lemma.py\`
- \`.github/workflows/verify-stage583cz3ah7-292.yml\`

O argumento acima é a prova do lema. A enumeração pequena é apenas uma auditoria independente da implementação e das contagens.

## 4. Por que o lema ainda não prova o limite global

O corolário só controla uma representação minimal específica de um conjunto \(X\). Uma família global contendo \(C_4\) pode gerar \(X\) por uma representação minimal que evita os dois geradores que formam o \(C_4\), ou pode admitir várias representações minimais diferentes.

Logo, não é válido concluir que todo conjunto gerado tem cover mínimo de tamanho no máximo \(r-2\). Para provar \(\mu\le2^{m-1}\), ainda é necessário controlar a união das classes de conjuntos gerados por covers alternativos, sem contar duas vezes e sem supor que o \(C_4\) esteja presente em toda representação.

Essa é a obstrução técnica central identificada nesta etapa.

## 5. Próximo subproblema

Fixar dois geradores \(A,B\) com \(|A\cap B|\ge2\) e estudar, para cada \(X\subseteq L\), o conjunto de covers minimais de \(X\) que usam \(A\) ou \(B\). Procurar uma involução ou emparelhamento de uniões distintas que gere pelo menos \(2^{m-1}\) colisões na aplicação
\[
S\subseteq[m]\longmapsto\bigcup_{i\in S}B_i.
\]

A tentativa deve tratar separadamente:
1. geradores unitários;
2. geradores repetidos ou contidos em outros;
3. covers minimais que usam ambos \(A,B\);
4. covers minimais alternativos que evitam \(A\) ou \(B\).

Até que essa contagem seja demonstrada, a desigualdade geral permanece **conjectura aberta**. Não há nesta etapa uma prova nova do limite global.

## 6. Estado

**Demonstrado:** lema local de estrela para covers minimais não-unitários com \(t=r-1\); corolário local de obstrução de \(C_4\).

**Verificado computacionalmente:** enumeração das instâncias \(r\le5\) e contagens \(1,3,4,5\).

**Em aberto:** limite global \(\mu(G)\le2^{m-1}\) sob \(C_4\), para todo \(m\); tratamento de covers alternativos; extensão para \(m\ge7\).

A CI desta etapa verifica o script e os testes, não prova a conjectura global.

## 7. Histórico de CI e homologação

As primeiras execuções expuseram dois defeitos no verificador, não no argumento:
- Execuções \`50014442361\`, \`50014486600\` e \`50014491908\`: erro de sintaxe introduzido na expressão do intervalo Python ao restringir a enumeração a geradores não-unitários; também foram corrigidas as expectativas de contagem dos casos \(r=4,5\).
- Execução \`50014540242\`: o caso de fronteira \(r=2\) foi tratado incorretamente pelo teste de privacidade (o único gerador é o próprio universo e todos os seus elementos são privados). O verificador passou a tratar \(r=2\) separadamente.

A execução final [\`50014659297\`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50014659297) foi concluída com sucesso:
- auditoria exaustiva para \(r=2,3,4,5\);
- contagens \(1,3,4,5\);
- testes unitários aprovados.

A homologação valida o verificador computacional do lema. A prova do lema está na Seção 2; a CI não valida nem demonstra a conjectura global \(C_4\Rightarrow\mu\le2^{m-1}\).
