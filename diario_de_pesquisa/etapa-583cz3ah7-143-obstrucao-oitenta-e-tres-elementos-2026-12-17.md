# Etapa 583-CZ.3-AH.7.143 — obstrução no nível dos conjuntos de oitenta e três elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49977593006 concluída com sucesso em 17/12/2026; artefato `ah7143-83set-obstruction` (ID 17080884772), SHA-256 `7f28e9e8a501e6123d033506c2908c0036556608caac6f030710da4442e53c47`.

## 1. Estrutura extrema

Para um conjunto-alvo de 83 elementos, uma subfamília mínima de geradores não unitários possui no máximo 82 membros. Se houver exatamente 82 geradores, os 82 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 82 pares.

Com q=g2 e a=Σ(g2,...,g82), a contribuição excepcional da estrela é C(q,82), escolhendo 82 folhas. A estimativa:
\[
N_{83}\le g_{83}+\sum_{r=2}^{81}\binom ar+\binom q{82}.
\]

## 2. Déficit

\[
\boxed{D_{83}\ge\binom m{83}
-\sum_{r=2}^{81}(82-r)\binom mr.}
\]

## 3. Comparação com AH.7.142

\[
D_{83}-D_{82}=\binom m{83}-\binom m{82}
-\sum_{r=2}^{81}\binom mr.
\]

Em m=245:
\[
D_{83}-D_{82}=-10816250601482995198184969669439974069854606364687165828246190580<0.
\]
A razão de comparação é
\[
\frac{\binom{245}{82}+\sum_{r=2}^{81}\binom{245}{r}}{\binom{245}{83}}
=\frac{711413790761539734234942109240552803489406940794050433954152239101}{710332165701391434715123612273608806082421480157581717371327620043}>1.
\]

Em m=246:
\[
D_{83}-D_{82}=109103480214468015992916615067305721691411305091039481356635401425>0.
\]
A razão é
\[
\frac{\binom{246}{82}+\sum_{r=2}^{81}\binom{246}{r}}{\binom{246}{83}}
=\frac{11348927268465369527196343151058737117070022626933575599700366621}{11465615482598490399916040065569224519948537391736826381899976676}<1.
\]

Como C(m,r)/C(m,83) decresce com m para r<83, o primeiro limiar de melhoria é **m=246**.

Para m≥246:
\[
\boxed{\mu(G)\le\max\{2^m-D_{83},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 246 | 113078211258884047771725433796379272118881095671961891415435198966539997924 |
| 247 | 226156422626871575757918883585675159305067913035335087921909879289715416953 |
| 248 | 452312845602686093362207805546470103150932939284613303846312534305829439100 |
| 249 | 904625692001111971659901747170918499438999076052527311884405201319736560658 |
| 250 | 1809251385593703513190775766497793585152264547071656032152370668055628466224 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g83) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49977593006](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49977593006) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17080884772`, nome `ah7143-83set-obstruction`;
- SHA-256 `7f28e9e8a501e6123d033506c2908c0036556608caac6f030710da4442e53c47`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
