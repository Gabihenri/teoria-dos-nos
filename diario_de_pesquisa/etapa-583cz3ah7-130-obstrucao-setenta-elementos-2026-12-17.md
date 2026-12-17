# Etapa 583-CZ.3-AH.7.130 — obstrução no nível dos conjuntos de setenta elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49974862794 aprovada em 17/12/2026; artefato `ah7130-70set-obstruction` (ID 17080137823), SHA-256 `22554e8e5f3a4ca79ccbfac2f6431da734c9aa5ff9aae04f8647e51c9c2d8c4a`.

## 1. Estrutura extrema

Considere um conjunto-alvo de 70 elementos e uma subfamília mínima de geradores não unitários. Cada gerador possui ao menos um elemento privado, e elementos privados de geradores distintos são distintos. Assim, a família mínima tem no máximo 70 membros. No caso de 69 geradores, os 69 elementos privados deixam um único elemento comum. Cada gerador é, portanto, um par formado pelo elemento comum e por um privado: uma estrela de 69 pares.

Escrevendo q=g2 e a=Σ(g2,...,g69), a contribuição excepcional de 70-conjuntos gerados por 69 pares dessa estrela é exatamente C(q,69). A estimativa de nível é
\[
N_{70}\le g_{70}+\sum_{r=2}^{68}\binom ar+\binom q{69}.
\]

## 2. Déficit

A recorrência de obstrução fornece
\[
\boxed{D_{70}\ge\binom m{70}
-\sum_{r=2}^{68}(69-r)\binom mr.}
\]
O déficit é um limite inferior, produzindo um limite superior para a quantidade objeto. Não se afirma atingibilidade.

## 3. Comparação com AH.7.129

A diferença é
\[
\boxed{D_{70}-D_{69}
=\binom m{70}-\binom m{69}
-\sum_{r=2}^{68}\binom mr.}
\]

Em m=206:
\[
\frac{\binom{206}{69}+\sum_{r=2}^{68}\binom{206}{r}}{\binom{206}{70}}
=\frac{128032467007195393558761780085719571847654563872328246456}{127764682125424619317748397881122105130565566909853967245}>1,
\]
e
\[
D_{70}-D_{69}=-267784881770774241013382204597466717088996962474279211<0.
\]

Em m=207:
\[
\frac{\binom{207}{69}+\sum_{r=2}^{68}\binom{207}{r}}{\binom{207}{70}}
=\frac{190783709570743171407725108699332958592100443922103371168}{193045906569072235027546849353228290233774250732407089195}<1,
\]
e
\[
D_{70}-D_{69}=2262196998329063619821740653895331641673806810303718027>0.
\]

Para cada r<70, a razão C(m,r)/C(m,70) decresce com m. Portanto, o primeiro limiar de melhoria é **m=207**.

Para m≥207:
\[
\boxed{\mu(G)\le\max\{2^m-D_{70},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 207 | 205.688.051.187.993.913.085.948.517.896.296.695.897.638.504.063.407.072.193.282.141 |
| 208 | 411.376.104.638.184.824.500.960.655.614.334.045.690.608.649.800.620.954.690.296.178 |
| 209 | 822.752.216.598.530.407.530.660.652.720.654.462.262.145.658.800.656.265.240.318.794 |
| 210 | 1.645.504.449.934.675.448.914.078.107.793.947.325.001.166.510.018.754.741.957.175.467 |
| 211 | 3.291.008.933.344.580.165.533.669.820.293.171.450.956.083.404.872.393.906.867.412.547 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g70) possui 69 coordenadas inteiras não negativas, com soma ≤m. A enumeração das composições viáveis para m=6 e m=7 deve conter, respectivamente, 462 e 1.716 vetores, totalizando 2.178. A auditoria verifica a implementação nos parâmetros pequenos, sem substituir a prova estrutural geral.

## 6. Arquivos e CI

A etapa inclui analisador, sete testes, workflow dedicado e certificado JSON. A execução homologatória terminou com sucesso.

## 7. Escopo e ressalvas

O resultado é uma obstrução combinatória e um limite superior. CI verde certifica testes, auditoria finita e geração do certificado; não prova atingibilidade, optimalidade ou novidade na literatura.


## 8. Homologação

A execução [49974862794](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49974862794) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17080137823`, nome `ah7130-70set-obstruction`;
- SHA-256 `22554e8e5f3a4ca79ccbfac2f6431da734c9aa5ff9aae04f8647e51c9c2d8c4a`.

A homologação confirma a implementação e a auditoria finita, não atingibilidade nem optimalidade do limite.
