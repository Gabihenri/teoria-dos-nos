# Etapa 583-CZ.3-AH.7.122 — obstrução no nível dos conjuntos de sessenta e dois elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 62 elementos, uma subfamília mínima de geradores não unitários possui no máximo 61 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 61 geradores, os 61 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 61 pares.

Com q=g2 e a=g2+...+g61:
\[
\boxed{N_{62}\le g_{62}+\sum_{r=2}^{60}\binom ar+\binom q{61}.}
\]

## 2. Déficit

\[
\boxed{D_{62}\ge\binom m{62}
-\sum_{r=2}^{60}(61-r)\binom mr.}
\]

## 3. Comparação com AH.7.121

\[
\boxed{D_{62}-D_{61}
=\binom m{62}-\binom m{61}
-\sum_{r=2}^{60}\binom mr.}
\]

Em m=182, a razão
\[
\frac{\binom{182}{61}+\sum_{r=2}^{60}\binom{182}{r}}{\binom{182}{62}}
=\frac{24876774806834436157808775510113412734168856067}{24811587463850565699576131851829941138238643600}>1,
\]
e a diferença é
\[
-82.592.363.560.563.870.580.759.515.045.158.512.043.579.195.689<0.
\]

Em m=183, a razão
\[
\frac{\binom{183}{61}+\sum_{r=2}^{60}\binom{183}{r}}{\binom{183}{62}}
=\frac{167606788340832835599937320919990104365444251027}{169800456934942621418814094076066764529313758670}<1,
\]
e a diferença é
\[
614.227.206.350.740.029.285.496.483.701.464.845.883.462.140.040>0.
\]

Cada parcela \(\binom mr/\binom m{62}\), r<62, decresce com m. Logo, o primeiro limiar é m=183.

Para m≥183:
\[
\boxed{\mu(G)\le\max\{2^m-D_{62},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 183 | 12.259.959.288.792.933.672.470.670.790.872.055.714.280.678.319.137.858.175 |
| 184 | 24.519.919.191.813.073.695.681.370.867.240.595.130.026.202.521.737.867.187 |
| 185 | 49.039.840.391.492.493.564.710.570.752.489.671.454.763.966.781.020.556.727 |
| 186 | 98.079.685.381.692.458.983.530.091.257.463.193.663.535.870.348.489.193.579 |
| 187 | 196.159.379.960.799.861.675.278.082.019.894.088.835.087.614.269.874.536.367 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g62) possui 61 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g62 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7122-62set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49972319841** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17079191029`, nome `ah7122-62set-obstruction`;
- SHA-256 do ZIP do artefato: `4001fe08c43a21fdd70fab864fd7752e522c7f0edf9448b5455454ddd6a419f2`.

**Conclusão:** AH.7.122 homologada. A CI confirma implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
