# Etapa 583-CZ.3-AH.7.132 — obstrução no nível dos conjuntos de setenta e dois elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49975241952 aprovada em 17/12/2026; artefato `ah7132-72set-obstruction` (ID 17080012530), SHA-256 `4fa5a7de0b6a34f3d1fd9b07f2357296c9e02c5f2befc0cba08c3c56f84e6771`.

## 1. Estrutura extrema

Considere um conjunto-alvo de 72 elementos e uma subfamília mínima de geradores não unitários. Cada gerador possui ao menos um elemento privado, e os elementos privados de geradores distintos são distintos. Assim, a família mínima tem no máximo 72 membros. No caso de 71 geradores, os 71 elementos privados deixam um único elemento comum. Cada gerador é, portanto, um par formado pelo elemento comum e por um privado: uma estrela de 71 pares.

Escrevendo q=g2 e a=Σ(g2,...,g71), a contribuição excepcional de 72-conjuntos gerados por 71 pares dessa estrela é exatamente C(q,71). A estimativa de nível é
\[
N_{72}\le g_{72}+\sum_{r=2}^{70}\binom ar+\binom q{71}.
\]

## 2. Déficit

A recorrência de obstrução fornece
\[
\boxed{D_{72}\ge\binom m{72}
-\sum_{r=2}^{70}(71-r)\binom mr.}
\]
O déficit é um limite inferior, produzindo um limite superior para a quantidade objeto. Não se afirma atingibilidade.

## 3. Comparação com AH.7.131

A diferença é
\[
\boxed{D_{72}-D_{71}
=\binom m{72}-\binom m{71}
-\sum_{r=2}^{70}\binom mr.}
\]

Em m=212:
\[
\frac{\binom{212}{71}+\sum_{r=2}^{70}\binom{212}{r}}{\binom{212}{72}}
=\frac{3895626113700499460603684181878846220860585307280880947}{3887895347877480839746262491882337296563410753992184190}>1,
\]
e
\[
D_{72}-D_{71}=-11418341120598503006411836124843681186926815207405110089<0.
\]

Em m=213:
\[
\frac{\binom{213}{71}+\sum_{r=2}^{70}\binom{213}{r}}{\binom{213}{72}}
=\frac{857537923579551070859508067300957785368642890393080859069}{867472173289080389833343210077074606975989777742336977559}<1,
\]
e
\[
D_{72}-D_{71}=99342497095293189738351427761168216073468873492561184900>0.
\]

Para cada r<72, a razão C(m,r)/C(m,72) decresce com m. Portanto, o primeiro limiar de melhoria é **m=213**.

Para m≥213:
\[
\boxed{\mu(G)\le\max\{2^m-D_{72},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 213 | 13164035647867428774746040005218439175960522653264759181026025769 |
| 214 | 26328071395077354644785269748788306113089261379998391854613251135 |
| 215 | 52656143111018882816647114725454567759370533354257034601720291913 |
| 216 | 105312286955186897225940043860341520019821220021954206779258500411 |
| 217 | 210624575376672057637171716539547809041802746670788688710152819011 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g72) possui 71 coordenadas inteiras não negativas, com soma ≤m. A enumeração das composições viáveis para m=6 e m=7 deve conter, respectivamente, 462 e 1.716 vetores, totalizando 2.178. A auditoria verifica a implementação nos parâmetros pequenos, sem substituir a prova estrutural geral.

## 6. Arquivos e CI

A etapa inclui analisador, sete testes, workflow dedicado e certificado JSON. O estado será atualizado após a conclusão da CI.

## 7. Escopo e ressalvas

O resultado é uma obstrução combinatória e um limite superior. CI verde certifica testes, auditoria finita e geração do certificado; não prova atingibilidade, optimalidade ou novidade na literatura.


## 8. Homologação

A execução [49975241952](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49975241952) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17080012530`, nome `ah7132-72set-obstruction`;
- SHA-256 `4fa5a7de0b6a34f3d1fd9b07f2357296c9e02c5f2befc0cba08c3c56f84e6771`.

A homologação confirma a implementação e a auditoria finita, não atingibilidade nem optimalidade do limite.
