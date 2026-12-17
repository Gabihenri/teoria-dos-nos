# Etapa 583-CZ.3-AH.7.106 — obstrução no nível dos conjuntos de quarenta e seis elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 46 elementos, uma subfamília mínima de geradores não unitários possui no máximo 45 membros: cada gerador possui um elemento privado, e esses elementos são distintos.

Se existem exatamente 45 geradores, os 45 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 45 pares.

Com q=g2 e a=g2+...+g45:
\[
\boxed{N_{46}\le g_{46}+\sum_{r=2}^{44}\binom ar+\binom q{45}.}
\]

## 2. Déficit

\[
\boxed{D_{46}\ge\binom m{46}
-\sum_{r=2}^{44}(45-r)\binom mr.}
\]

## 3. Primeiro limiar de melhoria sobre AH.7.105

\[
D_{46}-D_{45}=\binom m{46}-\sum_{r=2}^{45}\binom mr.
\]

Em m=134:
\[
\frac{\sum_{r=2}^{45}\binom{134}{r}}{\binom{134}{46}}
=\frac{29276489602218347984030283378667811}{29143858719879860920269814139231600}>1.
\]
Em m=135:
\[
\frac{\sum_{r=2}^{45}\binom{135}{r}}{\binom{135}{46}}
=\frac{5436232651798303846664296335671653}{5525872088741265764377001276399250}<1.
\]
Cada parcela \(\binom mr/\binom m{46}\), r<46, decresce com m. Logo, o primeiro limiar é m=135.

Diferenças exatas:
- m=134: −8.886.269.116.678.633.271.951.439.042.226.137;
- m=135: +48.046.738.201.427.587.894.009.848.229.991.992.

Para m≥135:
\[
\boxed{\mu(G)\le\max\{2^m-D_{46},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D46 | limite universal |
|---:|---:|---:|
| 135 | 399.882.110.250.538.497.237.814.756.900.188.225 | 43.555.743.083.769.872.784.814.711.936.509.430.878.143 |
| 136 | 751.717.482.299.649.406.581.619.665.570.378.653 | 87.111.534.214.277.946.997.217.317.882.867.091.754.083 |
| 137 | 1.341.522.211.761.658.782.937.306.908.366.323.209 | 174.223.230.341.308.731.634.464.861.698.156.957.942.263 |
| 138 | 2.310.035.282.709.956.515.293.319.681.190.572.965 | 348.446.833.691.758.276.629.980.304.690.449.457.957.979 |
| 139 | 3.874.052.283.793.190.929.424.051.091.297.005.009 | 696.894.413.401.798.179.982.061.771.969.170.000.056.879 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g46) possui 45 coordenadas não negativas e soma ≤m. Para universo de m elementos, g_{m+1},...,g46 são necessariamente zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, testes, workflow e certificado \`artifacts/ah7106-46set-obstruction.json\` são associados a esta etapa. A homologação final será registrada após CI verde.


## 7. Homologação

A execução homologatória **49967715399** terminou com conclusão \`success\`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- auditoria e upload do certificado aprovados;
- artefato ID \`17076699201\`, nome \`ah7106-46set-obstruction\`;
- SHA-256 \`22560d22f16a28f779dd4fb7bf90bf4a2fffa7991c4a0b23d5b6a1aa59823695\`.

**Conclusão:** AH.7.106 homologada. A CI valida implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
