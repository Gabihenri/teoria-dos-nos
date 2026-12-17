# Etapa 583-CZ.3-AH.7.139 — obstrução no nível dos conjuntos de setenta e nove elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49976769544 concluída com sucesso em 17/12/2026; artefato `ah7139-79set-obstruction` (ID 17080203584), SHA-256 `09b930e0b711280a9e3c8e763fd57af4b75b21059846d6e6c8587a6ab2f086ee`.

## 1. Estrutura extrema

Para um conjunto-alvo de 79 elementos, uma subfamília mínima de geradores não unitários possui no máximo 78 membros. Se houver exatamente 78 geradores, os 78 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 78 pares.

Com q=g2 e a=Σ(g2,...,g78), a contribuição excepcional da estrela é C(q,78), escolhendo 78 folhas. A estimativa:
\[
N_{79}\le g_{79}+\sum_{r=2}^{77}\binom ar+\binom q{78}.
\]

## 2. Déficit

\[
\boxed{D_{79}\ge\binom m{79}
-\sum_{r=2}^{77}(78-r)\binom mr.}
\]

## 3. Comparação com AH.7.138

\[
D_{79}-D_{78}=\binom m{79}-\binom m{78}
-\sum_{r=2}^{77}\binom mr.
\]

Em m=233:
\[
D_{79}-D_{78}=-5856554023835437736662821929611206067350419396873780827516814<0.
\]

Em m=234:
\[
D_{79}-D_{78}=56123521275347784172124683230138112681817952745330118331947787>0.
\]

Como C(m,r)/C(m,79) decresce com m para r<79, o primeiro limiar de melhoria é **m=234**.

Para m≥234:
\[
\boxed{\mu(G)\le\max\{2^m-D_{79},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 234 | 27606984930351041290574879989407991300130362635348833264495192348849344 |
| 235 | 55213969916825603856497544150940665830398837952515619274320503029664259 |
| 236 | 110427940013734879586709316291581025210434426085185935578378922710223366 |
| 237 | 220855880438406554802724110908678720532880324925209660157900095272984929 |
| 238 | 441711761698686700864059178468390781289783595360094898318084690251028156 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g79) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49976769544](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49976769544) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17080203584`, nome `ah7139-79set-obstruction`;
- SHA-256 `09b930e0b711280a9e3c8e763fd57af4b75b21059846d6e6c8587a6ab2f086ee`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
