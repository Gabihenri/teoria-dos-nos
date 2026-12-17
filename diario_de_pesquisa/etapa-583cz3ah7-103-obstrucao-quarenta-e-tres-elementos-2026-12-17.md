# Etapa 583-CZ.3-AH.7.103 — obstrução no nível dos conjuntos de quarenta e três elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Para um conjunto A de 43 elementos, uma subfamília mínima de geradores não unitários possui no máximo 42 membros: cada gerador contém um elemento privado e os privados são distintos.

Se há exatamente 42 geradores, os 42 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; os 42 geradores formam uma estrela.

Com q=g2 e a=g2+...+g42:
\[
\boxed{N_{43}\le g_{43}+\sum_{r=2}^{41}\binom ar+\binom q{42}.}
\]

## 2. Déficit

\[
\boxed{D_{43}\ge\binom m{43}
-\sum_{r=2}^{41}(42-r)\binom mr.}
\]
Os coeficientes de \(\binom mr\), r=41,40,...,2, são 1,2,...,40.

## 3. Primeiro limiar de melhora sobre AH.7.102

\[
D_{43}-D_{42}=\binom m{43}-\sum_{r=2}^{42}\binom mr.
\]

Em m=125:
\[
\frac{\sum_{r=2}^{42}\binom{125}{r}}{\binom{125}{43}}
=\frac{59901658349738636619578985416573}{59595011517953314621802340416275}>1.
\]
Em m=126:
\[
\frac{\sum_{r=2}^{42}\binom{126}{r}}{\binom{126}{43}}
=\frac{652144479507074961054126267901729}{663443260754082683259582681260700}<1.
\]
Cada parcela \(\binom mr/\binom m{43}\), r<43, decresce com m. Portanto, o primeiro limiar é m=126.

Diferenças exatas:
- m=125: −33.731.151.496.385.419.755.430.950.032.780;
- m=126: +169.481.718.705.115.833.081.846.200.384.565.

Para m≥126:
\[
\boxed{\mu(G)\le\max\{2^m-D_{43},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D43 | limite universal |
|---:|---:|---:|
| 126 | 1.416.708.362.848.187.629.728.099.901.387.260 | 85.069.175.021.871.767.678.213.923.758.040.665.604 |
| 127 | 2.663.935.006.991.259.426.374.353.602.384.915 | 170.138.519.525.462.240.472.260.929.362.281.720.813 |
| 128 | 4.751.962.554.874.400.513.992.306.703.545.496 | 340.277.614.958.383.589.062.860.615.125.064.665.960 |
| 129 | 8.175.099.069.440.613.718.593.730.470.781.716 | 680.556.558.742.807.486.313.030.621.133.065.641.196 |
| 130 | 13.692.546.058.264.852.818.405.695.068.950.088 | 1.361.115.775.137.695.589.000.680.024.032.003.895.736 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor é (g2,...,g43), com 42 coordenadas não negativas e soma ≤m. Em universo de m elementos, g_{m+1},...,g43 são necessariamente zero. Enumeramos somente g2,...,gm e completamos as demais coordenadas com zeros.

- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores viáveis.

A enumeração é exaustiva para os dois valores testados, não amostragem, e não substitui o argumento estrutural geral.

## 6. Arquivos

- \`diario_de_pesquisa/etapa-583cz3ah7-103-obstrucao-quarenta-e-tres-elementos-2026-12-17.md\`
- \`scripts/analyze_stage583cz3ah7_103_43set_obstruction.py\`
- \`scripts/tests/test_stage583cz3ah7_103_43set_obstruction.py\`
- \`.github/workflows/verify-stage583cz3ah7-103.yml\`
- Certificado: \`artifacts/ah7103-43set-obstruction.json\`

**Conclusão provisória:** a exceção de 42 geradores é uma estrela de 42 pares; o déficit melhora AH.7.102 pela primeira vez em m=126. Homologação depende da CI.


## 7. Homologação

A execução homologatória **49966717624** terminou com conclusão \`success\`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- auditoria e upload do certificado aprovados;
- artefato ID \`17076915765\`, nome \`ah7103-43set-obstruction\`;
- SHA-256 \`8f14e2a50d377709c1e6057815dbd46798edfcd6cb214d0ef7cbac4e9571c97d\`.

**Conclusão:** AH.7.103 homologada. A CI valida implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
