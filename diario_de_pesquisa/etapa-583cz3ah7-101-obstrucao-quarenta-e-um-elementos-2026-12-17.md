# Etapa 583-CZ.3-AH.7.101 — obstrução no nível dos conjuntos de quarenta e um elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Lema estrutural

Seja A um conjunto de 41 elementos e considere uma subfamília mínima de geradores não unitários que gera A. Cada gerador selecionado possui um elemento privado; os privados são distintos. Portanto, há no máximo 40 geradores.

Se há exatamente 40 geradores, os 40 elementos privados deixam um único elemento x. Cada gerador precisa conter, além de seu privado, ao menos um elemento; esse elemento só pode ser x. Assim, todos os geradores são pares {x,p_i}, formando uma estrela de 40 pares.

Com g_r geradores de tamanho r, q=g_2 e a=g_2+...+g_40:
\[
\boxed{N_{41}\le g_{41}+\sum_{r=2}^{39}\binom ar+\binom q{40}.}
\]

## 2. Déficit agregado

\[
\boxed{D_{41}\ge\binom m{41}
-\sum_{r=2}^{39}(40-r)\binom mr.}
\]
Os coeficientes de \(\binom mr\), r=39,38,...,2, são 1,2,...,38.

## 3. Primeiro limiar de melhora sobre AH.7.100

\[
D_{41}-D_{40}=\binom m{41}-\sum_{r=2}^{40}\binom mr.
\]

Em m=119:
\[
\frac{\sum_{r=2}^{40}\binom{119}{r}}{\binom{119}{41}}
=\frac{179152366398370084526808530485}{178152936304892775324429117591}>1.
\]
Em m=120:
\[
\frac{\sum_{r=2}^{40}\binom{120}{r}}{\binom{120}{41}}
=\frac{896279498476723547521963895645}{912349214494496093524020363504}<1.
\]
Cada parcela \(\binom mr/\binom m{41}\), r<41, decresce com m. Logo, o primeiro limiar é m=120.

Diferenças exatas:
- m=119: −825.529.257.212.257.401.165.395.050.444;
- m=120: +3.937.080.424.354.273.770.503.834.625.455.

Para m≥120:
\[
\boxed{\mu(G)\le\max\{2^m-D_{41},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D41 | limite universal |
|---:|---:|---:|
| 120 | 33.021.170.288.490.296.046.615.802.027.280 | 1.329.194.974.614.627.382.607.760.444.478.317.296 |
| 121 | 62.105.260.152.626.318.322.727.769.424.545 | 2.658.393.886.309.679.119.489.291.392.791.264.607 |
| 122 | 110.748.220.517.765.300.531.613.244.867.240 | 5.316.801.234.919.145.726.314.696.627.876.511.064 |
| 123 | 190.397.984.598.875.475.642.251.842.566.190 | 10.633.633.568.294.728.107.754.814.230.400.190.418 |
| 124 | 318.599.056.324.440.700.442.554.390.800.520 | 21.267.329.333.502.329.525.760.470.410.094.712.696 |

A tabela é recalculada pelo verificador na CI. Os números são limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor é (g2,...,g41), com 40 coordenadas não negativas e soma ≤m. Em um universo de m elementos, g_{m+1},...,g_{41} são necessariamente nulos. Logo, basta enumerar as coordenadas viáveis g2,...,gm e preencher as demais com zero.

O número de vetores viáveis é \(\binom{2m-1}{m-1}\):
- m=6: 462;
- m=7: 1.716;
- total: 2.178 vetores.

A enumeração é exaustiva no espaço inteiro de parâmetros realizáveis para esses dois valores de m. Não é amostragem e não substitui o argumento estrutural geral.

## 6. Arquivos

- \`diario_de_pesquisa/etapa-583cz3ah7-101-obstrucao-quarenta-e-um-elementos-2026-12-17.md\`
- \`scripts/analyze_stage583cz3ah7_101_41set_obstruction.py\`
- \`scripts/tests/test_stage583cz3ah7_101_41set_obstruction.py\`
- \`.github/workflows/verify-stage583cz3ah7-101.yml\`
- Certificado: \`artifacts/ah7101-41set-obstruction.json\`

**Conclusão provisória:** a exceção de 40 geradores é uma estrela de 40 pares; o déficit melhora AH.7.100 pela primeira vez em m=120. Homologação depende da CI.


## 7. Homologação

A execução homologatória **49966183450** terminou com conclusão \`success\`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- etapa de auditoria e upload do certificado aprovados;
- artefato ID \`17075583372\`, nome \`ah7101-41set-obstruction\`;
- SHA-256 \`40a67c16958652e07569f61cddcea27558204e23c3091516420514a59ed36bd8\`.

A execução inicial \`49966010495\` falhou apenas no teste de regressão de dois valores da tabela universal. Os valores foram recalculados pela função exata, corrigidos no teste e no diário. A homologação se apoia exclusivamente na execução limpa \`49966183450\`.

**Conclusão:** AH.7.101 homologada. A CI valida a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite superior seja atingido.
