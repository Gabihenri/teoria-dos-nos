# Etapa 583-CZ.3-AH.7.102 — obstrução no nível dos conjuntos de quarenta e dois elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Para um conjunto A de 42 elementos, uma subfamília mínima de geradores não unitários possui no máximo 41 membros: cada gerador tem um elemento privado e esses elementos são distintos.

Se existem exatamente 41 geradores, os 41 elementos privados deixam um único elemento x. Cada gerador é então um par {x,p_i}; os 41 geradores formam uma estrela.

Com q=g2 e a=g2+...+g41:
\[
\boxed{N_{42}\le g_{42}+\sum_{r=2}^{40}\binom ar+\binom q{41}.}
\]

## 2. Déficit

\[
\boxed{D_{42}\ge\binom m{42}
-\sum_{r=2}^{40}(41-r)\binom mr.}
\]
Os coeficientes de \(\binom mr\), r=40,39,...,2, são 1,2,...,39.

## 3. Primeiro limiar de melhora sobre AH.7.101

\[
D_{42}-D_{41}=\binom m{42}-\sum_{r=2}^{41}\binom mr.
\]

Em m=122:
\[
\frac{\sum_{r=2}^{41}\binom{122}{r}}{\binom{122}{42}}
=\frac{1471419698678651942983308196570}{1463560198251587483361449333121}>1.
\]
Em m=123:
\[
\frac{\sum_{r=2}^{41}\binom{123}{r}}{\binom{123}{42}}
=\frac{17025882103167566519527046000}{17325921973159722681471340243}<1.
\]
Cada parcela \(\binom mr/\binom m{42}\), r<42, decresce com m. Portanto, o primeiro limiar é m=123.

Diferenças exatas:
- m=122: −5.273.724.786.560.252.406.267.297.374.279;
- m=123: +25.824.731.650.094.873.014.707.349.789.253.

Para m≥123:
\[
\boxed{\mu(G)\le\max\{2^m-D_{42},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D42 | limite universal |
|---:|---:|---:|
| 123 | 216.222.716.248.970.348.656.959.192.355.443 | 10.633.607.743.563.078.012.881.799.523.050.401.165 |
| 124 | 406.620.700.847.845.824.299.211.034.916.836 | 21.267.241.311.857.806.120.636.613.753.450.596.380 |
| 125 | 725.219.757.172.286.524.741.765.425.712.520 | 42.534.570.645.360.135.646.397.084.163.545.313.912 |
| 126 | 1.247.226.644.143.071.796.646.253.701.002.695 | 85.069.344.503.590.472.794.047.005.604.241.050.169 |
| 127 | 2.088.027.547.883.141.087.617.953.101.165.661 | 170.139.095.432.921.348.590.599.685.762.782.940.067 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor é (g2,...,g42), com 41 coordenadas não negativas e soma ≤m. Em universo de m elementos, g_{m+1},...,g42 são necessariamente zero. Enumeramos somente g2,...,gm e completamos as demais coordenadas com zeros.

- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores viáveis.

A enumeração é exaustiva para os dois valores testados, não amostragem, e não substitui o argumento estrutural geral.

## 6. Arquivos

- \`diario_de_pesquisa/etapa-583cz3ah7-102-obstrucao-quarenta-e-dois-elementos-2026-12-17.md\`
- \`scripts/analyze_stage583cz3ah7_102_42set_obstruction.py\`
- \`scripts/tests/test_stage583cz3ah7_102_42set_obstruction.py\`
- \`.github/workflows/verify-stage583cz3ah7-102.yml\`
- Certificado: \`artifacts/ah7102-42set-obstruction.json\`

**Conclusão provisória:** a exceção de 41 geradores é uma estrela de 41 pares; o déficit melhora AH.7.101 pela primeira vez em m=123. Homologação depende da CI.


## 7. Homologação

A execução homologatória **49966460530** terminou com conclusão \`success\`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- etapas de auditoria e upload do certificado aprovadas;
- artefato ID \`17075827480\`, nome \`ah7102-42set-obstruction\`;
- SHA-256 \`20979bce46862a966fa178cca2fd9c4bbc1c6112feeefb70572e2ab19f448a2b\`.

**Conclusão:** AH.7.102 homologada. A CI valida implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
