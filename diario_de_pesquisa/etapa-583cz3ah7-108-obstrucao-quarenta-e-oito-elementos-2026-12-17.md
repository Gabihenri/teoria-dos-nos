# Etapa 583-CZ.3-AH.7.108 — obstrução no nível dos conjuntos de quarenta e oito elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 48 elementos, uma subfamília mínima de geradores não unitários possui no máximo 47 membros: cada gerador possui um elemento privado, e esses elementos são distintos.

Se existem exatamente 47 geradores, os 47 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 47 pares.

Com q=g2 e a=g2+...+g47:
\[
\boxed{N_{48}\le g_{48}+\sum_{r=2}^{46}\binom ar+\binom q{47}.}
\]

## 2. Déficit

\[
\boxed{D_{48}\ge\binom m{48}
-\sum_{r=2}^{46}(47-r)\binom mr.}
\]

## 3. Primeiro limiar de melhoria sobre AH.7.107

\[
D_{48}-D_{47}=\binom m{48}-\sum_{r=2}^{47}\binom mr.
\]

Em m=140:
\[
\frac{\sum_{r=2}^{47}\binom{140}{r}}{\binom{140}{48}}
=\frac{29993478886261122262244233623026293}{29867721692894927516541723089849000}>1.
\]
Em m=141:
\[
\frac{\sum_{r=2}^{47}\binom{141}{r}}{\binom{141}{48}}
=\frac{9293128451458066106091871607004020191}{9441572217081414264462923078031460500}<1.
\]
Cada parcela \(\binom mr/\binom m{48}\), r<48, decresce com m. Logo, o primeiro limiar é m=141.

Diferenças exatas:
- m=140: −367.085.247.435.922.462.705.628.246.344.518.267;
- m=141: +2.078.212.718.726.874.217.194.720.594.384.164.326.

Para m≥141:
\[
\boxed{\mu(G)\le\max\{2^m-D_{48},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D48 | limite universal |
|---:|---:|---:|
| 141 | 17.253.006.629.488.355.747.164.527.578.192.371.709 | 2.787.575.896.809.698.404.336.217.619.553.466.995.875.843 |
| 142 | 32.427.800.540.249.837.277.134.334.562.000.572.747 | 5.575.153.871.832.115.535.546.652.433.827.528.375.922.357 |
| 143 | 57.886.792.429.447.206.977.273.250.848.159.609.593 | 11.150.314.712.472.882.123.560.881.863.073.332.593.380.615 |
| 144 | 99.734.081.155.047.278.178.186.987.532.191.972.071 | 22.300.645.464.449.468.094.257.540.085.660.829.314.008.345 |
| 145 | 167.389.154.902.400.284.803.654.946.736.129.456.445 | 44.601.323.007.906.343.882.786.632.890.349.986.882.504.387 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g48) possui 47 coordenadas não negativas e soma ≤m. Para universo de m elementos, g_{m+1},...,g48 são necessariamente zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, testes, workflow e certificado \`artifacts/ah7108-48set-obstruction.json\` são associados a esta etapa. A homologação final será registrada após CI verde.


## 7. Homologação

A execução homologatória **49968340846** terminou com conclusão \`success\`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- auditoria e upload do certificado aprovados;
- artefato ID \`17077216496\`, nome \`ah7108-48set-obstruction\`;
- SHA-256 \`23d8f0df53865d84588dc9bec2739b0172eec4bd519660159275e082cf9644d1\`.

**Conclusão:** AH.7.108 homologada. A CI valida implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
