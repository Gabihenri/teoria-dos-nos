# Etapa 583-CZ.3-AH.7.112 — obstrução no nível dos conjuntos de cinquenta e dois elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 52 elementos, uma subfamília mínima de geradores não unitários possui no máximo 51 membros: cada gerador possui um elemento privado, e esses elementos são distintos.

Se existem exatamente 51 geradores, os 51 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 51 pares.

Com q=g2 e a=g2+...+g51:
\[
\boxed{N_{52}\le g_{52}+\sum_{r=2}^{50}\binom ar+\binom q{51}.}
\]

## 2. Déficit

\[
\boxed{D_{52}\ge\binom m{52}
-\sum_{r=2}^{50}(51-r)\binom mr.}
\]

## 3. Comparação com AH.7.111

\[
\boxed{D_{52}-D_{51}
=\binom m{52}-\binom m{51}
-\sum_{r=2}^{50}\binom mr.}
\]

Em m=152:
\[
\frac{\binom{152}{51}+\sum_{r=2}^{50}\binom{152}{r}}
{\binom{152}{52}}
=\frac{77191559696908610873378156287454125731}{76911927055788177695437798539498642376}>1.
\]
Diferença: −633.367.932.137.781.148.034.910.299.119.169.799.075.

Em m=153:
\[
\frac{\binom{153}{51}+\sum_{r=2}^{50}\binom{153}{r}}
{\binom{153}{52}}
=\frac{129993898710375570118455663040676911122151}{131947741393802544749829167796388896149460}<1.
\]
Diferença: +3.907.685.366.853.949.262.747.009.511.423.970.054.618.

Cada parcela \(\binom mr/\binom m{52}\), r<52, decresce com m. Logo, o primeiro limiar é m=153.

Para m≥153:
\[
\boxed{\mu(G)\le\max\{2^m-D_{52},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D52 | limite universal |
|---:|---:|---:|
| 153 | 32.301.764.539.026.838.549.780.425.255.077.659.768.329 | 11.417.949.239.883.140.021.627.737.975.170.706.013.402.204.663 |
| 154 | 60.695.843.711.199.727.836.813.840.998.731.349.474.543 | 22.835.902.387.451.646.897.204.738.697.350.923.450.774.471.441 |
| 155 | 108.401.895.457.562.045.589.316.832.864.952.449.179.537 | 45.671.817.764.695.258.631.819.561.705.550.979.411.798.712.431 |
| 156 | 186.955.950.336.934.975.961.187.735.246.981.507.145.347 | 91.343.665.377.231.095.452.754.340.857.032.441.746.988.638.589 |
| 157 | 314.216.219.517.491.721.487.483.609.528.116.231.870.941 | 182.687.390.450.143.347.283.739.116.605.925.849.340.759.696.931 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g52) possui 51 coordenadas não negativas e soma ≤m. Para universo de m elementos, g_{m+1},...,g52 são necessariamente zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7112-52set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49969500038** terminou com conclusão `success`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17076893584`, nome `ah7112-52set-obstruction`;
- SHA-256 do ZIP do artefato: `bad9ca21b36364ef9fe0d5e821cdb0d376ce10bc77e51247b1cec2d078200fb3`.

**Conclusão:** AH.7.112 homologada. A CI confirma a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
