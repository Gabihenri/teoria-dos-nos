# Etapa 583-CZ.3-AH.7.110 — obstrução no nível dos conjuntos de cinquenta elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 50 elementos, uma subfamília mínima de geradores não unitários possui no máximo 49 membros: cada gerador possui um elemento privado, e esses elementos são distintos.

Se existem exatamente 49 geradores, os 49 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 49 pares.

Com q=g2 e a=g2+...+g49:
\[
\boxed{N_{50}\le g_{50}+\sum_{r=2}^{48}\binom ar+\binom q{49}.}
\]

## 2. Déficit

\[
\boxed{D_{50}\ge\binom m{50}
-\sum_{r=2}^{48}(49-r)\binom mr.}
\]

## 3. Comparação correta com AH.7.109

\[
\boxed{D_{50}-D_{49}
=\binom m{50}-\binom m{49}
-\sum_{r=2}^{48}\binom mr.}
\]

Em m=146:
\[
\frac{\binom{146}{49}+\sum_{r=2}^{48}\binom{146}{r}}
{\binom{146}{50}}
=\frac{60536699001734911994656628321329373}{60301092411102773994900768307201812}>1.
\]
Diferença: −15.221.363.787.789.275.474.227.336.212.711.078.405.

Em m=147:
\[
\frac{\binom{147}{49}+\sum_{r=2}^{48}\binom{147}{r}}
{\binom{147}{50}}
=\frac{186078199065819666901634009030141629}{188960174805434420051705738821789665}<1.
\]
Diferença: +90.044.450.008.523.347.420.841.125.610.251.236.784.

Cada parcela \(\binom mr/\binom m{50}\), r<50, decresce com m. Logo, o primeiro limiar é m=147.

Para m≥147:
\[
\boxed{\mu(G)\le\max\{2^m-D_{50},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D50 | limite universal |
|---:|---:|---:|
| 147 | 745.846.825.601.674.498.237.139.474.422.842.856.153 | 178.405.215.741.419.383.457.787.509.041.712.469.204.987.175 |
| 148 | 1.401.649.201.194.825.649.053.437.823.235.434.468.613 | 356.810.521.527.288.775.438.922.438.924.550.548.661.218.043 |
| 149 | 2.502.722.324.788.502.704.895.897.597.214.693.063.109 | 713.621.343.630.655.152.026.438.088.827.150.353.498.310.203 |
| 150 | 4.314.231.371.736.086.602.366.527.085.264.106.797.801 | 1.427.243.378.474.588.144.971.683.602.922.409.872.275.948.823 |
| 151 | 7.246.036.187.790.335.589.882.517.952.197.654.945.873 | 2.854.488.139.375.731.971.780.982.056.381.038.075.110.547.375 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g50) possui 49 coordenadas não negativas e soma ≤m. Para universo de m elementos, g_{m+1},...,g50 são necessariamente zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7110-50set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49968998881** terminou com conclusão `success`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17077616430`, nome `ah7110-50set-obstruction`;
- SHA-256 do arquivo ZIP do artefato: `004be21995d5f8a8ed33b5652c137be203c445a8da9b2ec37c32829f47a59c08`.

**Conclusão:** AH.7.110 homologada. A CI confirma a implementação, os seis testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
