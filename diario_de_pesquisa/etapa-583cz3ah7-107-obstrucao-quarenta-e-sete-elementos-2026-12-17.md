# Etapa 583-CZ.3-AH.7.107 — obstrução no nível dos conjuntos de quarenta e sete elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 47 elementos, uma subfamília mínima de geradores não unitários possui no máximo 46 membros: cada gerador possui um elemento privado, e esses elementos são distintos.

Se existem exatamente 46 geradores, os 46 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 46 pares.

Com q=g2 e a=g2+...+g46:
\[
\boxed{N_{47}\le g_{47}+\sum_{r=2}^{45}\binom ar+\binom q{46}.}
\]

## 2. Déficit

\[
\boxed{D_{47}\ge\binom m{47}
-\sum_{r=2}^{45}(46-r)\binom mr.}
\]

## 3. Primeiro limiar de melhoria sobre AH.7.106

\[
D_{47}-D_{46}=\binom m{47}-\sum_{r=2}^{46}\binom mr.
\]

Em m=137:
\[
\frac{\sum_{r=2}^{46}\binom{137}{r}}{\binom{137}{47}}
=\frac{15940762636278382293044198689291729}{15871314884983581921198813437525600}>1.
\]
Em m=138:
\[
\frac{\sum_{r=2}^{46}\binom{138}{r}}{\binom{138}{47}}
=\frac{12918683317932690671554644934389959}{13128320404362043786965651874396800}<1.
\]
Cada parcela \(\binom mr/\binom m{47}\), r<47, decresce com m. Logo, o primeiro limiar é m=138.

Diferenças exatas:
- m=137: −57.086.051.564.325.905.656.906.676.951.758.038;
- m=138: +315.923.089.249.035.144.924.387.458.590.309.387.

Para m≥138:
\[
\boxed{\mu(G)\le\max\{2^m-D_{47},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D47 | limite universal |
|---:|---:|---:|
| 138 | 2.625.958.371.958.991.660.217.707.139.780.882.352 | 348.446.517.768.669.027.594.835.380.302.990.867.648.592 |
| 139 | 4.935.993.654.668.948.175.511.026.820.971.449.245 | 696.893.351.460.427.304.224.815.684.993.440.325.612.643 |
| 140 | 8.810.045.938.462.139.104.935.077.912.268.448.138 | 1.393.787.764.862.225.484.206.877.456.962.610.325.675.638 |
| 141 | 15.174.793.910.761.481.529.969.806.983.808.207.383 | 2.787.577.975.022.417.131.210.434.814.274.061.380.040.169 |
| 142 | 25.458.991.889.197.369.700.138.916.286.159.043.236 | 5.575.160.840.640.766.588.014.229.429.245.804.217.451.868 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g47) possui 46 coordenadas não negativas e soma ≤m. Para universo de m elementos, g_{m+1},...,g47 são necessariamente zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, testes, workflow e certificado \`artifacts/ah7107-47set-obstruction.json\` são associados a esta etapa. A homologação final será registrada após CI verde.


## 7. Homologação

A execução homologatória **49967998897** terminou com conclusão \`success\`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- auditoria e upload do certificado aprovados;
- artefato ID \`17077327202\`, nome \`ah7107-47set-obstruction\`;
- SHA-256 \`d893852a9371ad038bcd53020d4466628c773387cf0791cc40e57cdaf292455a\`.

**Conclusão:** AH.7.107 homologada. A CI valida implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
