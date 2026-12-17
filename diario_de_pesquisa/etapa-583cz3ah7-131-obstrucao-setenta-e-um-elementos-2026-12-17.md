# Etapa 583-CZ.3-AH.7.131 — obstrução no nível dos conjuntos de setenta e um elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49975064018 aprovada em 17/12/2026; artefato `ah7131-71set-obstruction` (ID 17079263952), SHA-256 `dd2e5df6c4803be65820575ef6217c77f230d47eb8043ec374c3ef5f6cc987bf`.

## 1. Estrutura extrema

Considere um conjunto-alvo de 71 elementos e uma subfamília mínima de geradores não unitários. Cada gerador possui ao menos um elemento privado, e os elementos privados de geradores distintos são distintos. Assim, a família mínima tem no máximo 71 membros. No caso de 70 geradores, os 70 elementos privados deixam um único elemento comum. Cada gerador é, portanto, um par formado pelo elemento comum e por um privado: uma estrela de 70 pares.

Escrevendo q=g2 e a=Σ(g2,...,g70), a contribuição excepcional de 71-conjuntos gerados por 70 pares dessa estrela é exatamente C(q,70). A estimativa de nível é
\[
N_{71}\le g_{71}+\sum_{r=2}^{69}\binom ar+\binom q{70}.
\]

## 2. Déficit

A recorrência de obstrução fornece
\[
\boxed{D_{71}\ge\binom m{71}
-\sum_{r=2}^{69}(70-r)\binom mr.}
\]
O déficit é um limite inferior, produzindo um limite superior para a quantidade objeto. Não se afirma atingibilidade.

## 3. Comparação com AH.7.130

A diferença é
\[
\boxed{D_{71}-D_{70}
=\binom m{71}-\binom m{70}
-\sum_{r=2}^{69}\binom mr.}
\]

Em m=209:
\[
\frac{\binom{209}{70}+\sum_{r=2}^{69}\binom{209}{r}}{\binom{209}{71}}
=\frac{858258908186573497093749606942400846947363000686990891564}{856510680789008797827874733117323967446686489879485709480}>1,
\]
e
\[
D_{71}-D_{70}=-1748227397564699265874873825076879500676510807505182084<0.
\]

Em m=210:
\[
\frac{\binom{210}{70}+\sum_{r=2}^{69}\binom{210}{r}}{\binom{210}{71}}
=\frac{1279019554962933867239448091213362832824835779924748075617}{1294008942199221924775925855788762828516576711328719417200}<1,
\]
e
\[
D_{71}-D_{70}=14989387236288057536477764575399995691740931403971341583>0.
\]

Para cada r<71, a razão C(m,r)/C(m,71) decresce com m. Portanto, o primeiro limiar de melhoria é **m=210**.

Para m≥210:
\[
\boxed{\mu(G)\le\max\{2^m-D_{71},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 210 | 1.645.504.434.945.288.212.626.020.571.316.182.749.601.178.278.277.823.337.985.833.884 |
| 211 | 3.291.008.884.879.963.661.540.098.679.110.130.074.602.337.328.296.578.079.943.023.631 |
| 212 | 6.582.017.818.224.543.827.073.768.499.403.301.525.558.420.733.168.971.986.810.450.526 |
| 213 | 13.164.035.747.209.925.870.039.229.743.569.866.937.128.738.726.733.632.673.587.210.669 |
| 214 | 26.328.071.715.941.528.171.861.844.976.666.261.646.281.271.974.258.642.747.107.026.012 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g71) possui 70 coordenadas inteiras não negativas, com soma ≤m. A enumeração das composições viáveis para m=6 e m=7 deve conter, respectivamente, 462 e 1.716 vetores, totalizando 2.178. A auditoria verifica a implementação nos parâmetros pequenos, sem substituir a prova estrutural geral.

## 6. Arquivos e CI

A etapa inclui analisador, sete testes, workflow dedicado e certificado JSON. O estado será atualizado após a conclusão da CI.

## 7. Escopo e ressalvas

O resultado é uma obstrução combinatória e um limite superior. CI verde certifica testes, auditoria finita e geração do certificado; não prova atingibilidade, optimalidade ou novidade na literatura.


## 8. Homologação

A execução [49975064018](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49975064018) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17079263952`, nome `ah7131-71set-obstruction`;
- SHA-256 `dd2e5df6c4803be65820575ef6217c77f230d47eb8043ec374c3ef5f6cc987bf`.

A homologação confirma a implementação e a auditoria finita, não atingibilidade nem optimalidade do limite.
