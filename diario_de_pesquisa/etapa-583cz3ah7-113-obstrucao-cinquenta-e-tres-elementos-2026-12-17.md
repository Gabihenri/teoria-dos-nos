# Etapa 583-CZ.3-AH.7.113 — obstrução no nível dos conjuntos de cinquenta e três elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 53 elementos, uma subfamília mínima de geradores não unitários possui no máximo 52 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 52 geradores, os 52 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 52 pares.

Com q=g2 e a=g2+...+g52:
\[
\boxed{N_{53}\le g_{53}+\sum_{r=2}^{51}\binom ar+\binom q{52}.}
\]

## 2. Déficit

\[
\boxed{D_{53}\ge\binom m{53}
-\sum_{r=2}^{51}(52-r)\binom mr.}
\]

## 3. Comparação com AH.7.112

\[
\boxed{D_{53}-D_{52}
=\binom m{53}-\binom m{52}
-\sum_{r=2}^{51}\binom mr.}
\]

Em m=155:
\[
\frac{\binom{155}{52}+\sum_{r=2}^{51}\binom{155}{r}}
{\binom{155}{53}}
=\frac{97442643371770195826505504755581085858389}{97101756908067170525910168803175575011950}>1.
\]
Diferença: −4.090.637.564.436.303.607.144.031.428.866.130.157.268.

Em m=156:
\[
\frac{\binom{156}{52}+\sum_{r=2}^{51}\binom{156}{r}}
{\binom{156}{53}}
=\frac{133772589261751459020644316950692142296007}{135753912570501675298359847647158085453600}<1.
\]
Diferença: +25.757.203.013.752.811.610.301.899.054.057.261.048.709.

Cada parcela \(\binom mr/\binom m{53}\), r<53, decresce com m. Logo, o primeiro limiar é m=156.

Para m≥156:
\[
\boxed{\mu(G)\le\max\{2^m-D_{53},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D53 | limite universal |
|---:|---:|---:|
| 156 | 212.713.153.350.687.787.571.489.634.301.038.768.194.056 | 91.343.639.620.028.081.699.942.730.555.133.387.689.727.589.880 |
| 157 | 399.669.103.687.622.763.532.677.369.548.020.275.331.603 | 182.687.304.997.259.177.152.697.071.412.165.829.436.716.236.269 |
| 158 | 713.885.323.205.114.485.020.160.979.076.136.507.194.694 | 365.374.695.447.402.524.436.436.188.018.091.678.777.475.941.050 |
| 159 | 1.231.491.825.363.337.406.162.026.704.683.174.666.250.541 | 730.749.587.173.626.095.764.436.254.331.436.826.653.300.020.947 |
| 160 | 2.070.426.008.632.891.688.567.462.902.428.152.636.231.396 | 1.461.499.566.904.894.285.312.000.265.253.380.591.503.296.311.580 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g53) possui 52 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g53 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7113-53set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49969792058** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17076983551`, nome `ah7113-53set-obstruction`;
- SHA-256 do ZIP do artefato: `a1d2b6f543c85bfb4be392ec108a40bf7fb29338c34d3c953af6ad91cf88b2b9`.

**Conclusão:** AH.7.113 homologada. A CI confirma a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
