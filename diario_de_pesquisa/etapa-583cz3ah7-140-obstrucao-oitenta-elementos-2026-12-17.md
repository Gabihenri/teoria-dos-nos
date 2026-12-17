# Etapa 583-CZ.3-AH.7.140 — obstrução no nível dos conjuntos de oitenta elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49976959964 concluída com sucesso em 17/12/2026; artefato `ah7140-80set-obstruction` (ID 17081625090), SHA-256 `b7490d09b95d1ad432a04b1770c6b3b73dfff9309689658f2a150787c652cf41`.

## 1. Estrutura extrema

Para um conjunto-alvo de 80 elementos, uma subfamília mínima de geradores não unitários possui no máximo 79 membros. Se houver exatamente 79 geradores, os 79 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 79 pares.

Com q=g2 e a=Σ(g2,...,g79), a contribuição excepcional da estrela é C(q,79), escolhendo 79 folhas. A estimativa:
\[
N_{80}\le g_{80}+\sum_{r=2}^{78}\binom ar+\binom q{79}.
\]

## 2. Déficit

\[
\boxed{D_{80}\ge\binom m{80}
-\sum_{r=2}^{78}(79-r)\binom mr.}
\]

## 3. Comparação com AH.7.139

\[
D_{80}-D_{79}=\binom m{80}-\binom m{79}
-\sum_{r=2}^{78}\binom mr.
\]

Em m=236:
\[
D_{80}-D_{79}=-38372853525306169437621284550719582936738506232605536621763441<0.
\]
A razão de comparação é
\[
\frac{\binom{236}{79}+\sum_{r=2}^{78}\binom{236}{r}}{\binom{236}{80}}
=\frac{23552244492616649069041840911900311497462564623465406362109277179}{23513871639091342899604219627349591914525826117232800825487513738}>1.
\]

Em m=237:
\[
D_{80}-D_{79}=372563942103999308887895385561291889818099282768536713230756584>0.
\]
A razão é
\[
\frac{\binom{237}{79}+\sum_{r=2}^{78}\binom{237}{r}}{\binom{237}{80}}
=\frac{17561449170555160432200001516397230754908214020348769209118827937}{17747731141607160086643949209177876699817263661733037565734206229}<1.
\]

Como C(m,r)/C(m,80) decresce com m para r<80, o primeiro limiar de melhoria é **m=237**.

Para m≥237:
\[
\boxed{\mu(G)\le\max\{2^m-D_{80},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 237 | 220855880065842612698724802020783334971588435107110377389363382042228345 |
| 238 | 441711760504249167501448912929462055504468760032320037547263477315231523 |
| 239 | 883423522202935868365508091397852836794252355392414935865348167566278005 |
| 240 | 1766847047131022578609688198677421091227467687272439839390678299308820023 |
| 241 | 3533694099712346840976720429118273017732861327520099614101320526970149507 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g80) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49976959964](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49976959964) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17081625090`, nome `ah7140-80set-obstruction`;
- SHA-256 `b7490d09b95d1ad432a04b1770c6b3b73dfff9309689658f2a150787c652cf41`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
