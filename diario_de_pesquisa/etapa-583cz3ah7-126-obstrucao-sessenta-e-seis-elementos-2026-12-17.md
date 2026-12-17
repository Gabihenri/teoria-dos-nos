# Etapa 583-CZ.3-AH.7.126 — obstrução no nível dos conjuntos de sessenta e seis elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49973571283 aprovada em 17/12/2026; artefato `ah7126-66set-obstruction` (ID 17079311848), SHA-256 `6a75496b93a7226b7380de588cdbe4a0014a95c808920e3acede5ea18155a738`.

## 1. Estrutura geradora

Em um conjunto de 66 elementos, uma subfamília mínima de geradores não unitários possui no máximo 65 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 65 geradores, os 65 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 65 pares.

Com q=g2 e a=g2+...+g65:
\[
\boxed{N_{66}\le g_{66}+\sum_{r=2}^{64}\binom ar+\binom q{65}.}
\]

## 2. Déficit

\[
\boxed{D_{66}\ge\binom m{66}
-\sum_{r=2}^{64}(65-r)\binom mr.}
\]

## 3. Comparação com AH.7.125

\[
\boxed{D_{66}-D_{65}
=\binom m{66}-\binom m{65}-\sum_{r=2}^{64}\binom mr.}
\]

Em m=194, a razão
\[
\frac{\binom{194}{65}+\sum_{r=2}^{64}\binom{194}{r}}{\binom{194}{66}}
=\frac{3390273815337655558823155581395638417928054629942}{3382362436319456013130434024974092509602787818319}>1,
\]
e a diferença é
\[
-148.108.926.599.713.694.913.440.257.767.760.949.757.319.980.394.183<0.
\]

Em m=195, a razão
\[
\frac{\binom{195}{65}+\sum_{r=2}^{64}\binom{195}{r}}{\binom{195}{66}}
=\frac{7440130282684536966730856287939785134918589325616}{7532706686246684836627249217699270465642991865935}<1,
\]
e a diferença é
\[
1.176.368.360.064.212.982.773.464.958.453.780.097.514.983.079.833>0.
\]

Cada parcela \(\binom mr/\binom m{66}\), r<66, decresce com m. Logo, o primeiro limiar é m=195.

Para m≥195:
\[
\boxed{\mu(G)\le\max\{2^m-D_{66},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 195 | 50.216.804.256.013.217.129.296.146.012.044.576.424.357.109.329.913.550.456.053 |
| 196 | 100.433.609.688.394.794.322.805.274.797.554.111.302.494.316.174.810.180.757.924 |
| 197 | 200.867.223.202.112.522.037.676.887.742.383.613.501.850.824.409.209.561.817.160 |
| 198 | 401.734.455.156.500.291.774.270.852.655.912.332.850.491.649.036.094.150.033.357 |
| 199 | 803.468.927.817.551.078.946.375.859.654.114.877.394.563.298.507.538.352.852.243 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g66) possui 65 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g66 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7126-66set-obstruction.json` associados à etapa. Homologação registrada após CI verde; a execução valida seis testes, a auditoria paramétrica e a geração do certificado.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.
