# Etapa 583-CZ.3-AH.7.109 — obstrução no nível dos conjuntos de quarenta e nove elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 49 elementos, uma subfamília mínima de geradores não unitários possui no máximo 48 membros: cada gerador possui um elemento privado, e esses elementos são distintos.

Se existem exatamente 48 geradores, os 48 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 48 pares.

Com q=g2 e a=g2+...+g48:
\[
\boxed{N_{49}\le g_{49}+\sum_{r=2}^{47}\binom ar+\binom q{48}.}
\]

## 2. Déficit

\[
\boxed{D_{49}\ge\binom m{49}
-\sum_{r=2}^{47}(48-r)\binom mr.}
\]

## 3. Comparação correta com AH.7.108

A diferença entre os déficits inclui também a contribuição do nível 48:
\[
\boxed{D_{49}-D_{48}
=\binom m{49}-\binom m{48}
-\sum_{r=2}^{47}\binom mr.}
\]

Em m=143:
\[
\frac{\binom{143}{48}+\sum_{r=2}^{47}\binom{143}{r}}
{\binom{143}{49}}
=\frac{679937720441619302539257987025181}{677192024558188249128872370599225}>1.
\]
Diferença: −2.362.726.221.610.090.080.705.030.646.863.657.120.

Em m=144:
\[
\frac{\binom{144}{48}+\sum_{r=2}^{47}\binom{144}{r}}
{\binom{144}{49}}
=\frac{869630258939709795443443667410299510983}{883307036421946841139098150927563094400}<1.
\]
Diferença: +13.676.777.482.237.045.695.654.483.517.263.583.417.

Cada parcela \(\binom mr/\binom m{49}\), r<49, decresce com m. Logo, o primeiro limiar é m=144.

Para m≥144:
\[
\boxed{\mu(G)\le\max\{2^m-D_{49},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D49 | limite universal |
|---:|---:|---:|
| 144 | 113.410.858.637.284.323.873.841.471.049.455.555.488 | 22.300.631.787.671.985.857.211.844.431.177.312.050.424.928 |
| 145 | 213.144.939.792.331.602.052.028.458.581.647.520.935 | 44.601.277.252.121.453.951.469.384.516.838.141.364.439.897 |
| 146 | 380.534.094.694.731.886.855.683.405.317.776.970.710 | 89.202.600.260.027.797.834.256.017.407.188.128.246.950.954 |
| 147 | 655.802.375.593.151.150.816.298.348.812.591.619.369 | 178.405.305.785.869.391.981.134.929.882.838.079.456.223.959 |
| 148 | 1.101.073.123.593.677.055.842.459.773.979.258.601.452 | 356.810.822.103.366.376.587.515.649.902.599.804.837.085.204 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g49) possui 48 coordenadas não negativas e soma ≤m. Para universo de m elementos, g_{m+1},...,g49 são necessariamente zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, testes, workflow e certificado \`artifacts/ah7109-49set-obstruction.json\` são associados a esta etapa. A homologação final será registrada após CI verde.


## 7. Homologação

A execução homologatória **49968679430** terminou com conclusão \`success\`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- auditoria e upload do certificado aprovados;
- artefato ID \`17076059060\`, nome \`ah7109-49set-obstruction\`;
- SHA-256 \`a04a23527bbed38b45c09c868626f2fb5869bbfcbd720f29e80904309790023b\`.

**Conclusão:** AH.7.109 homologada. A CI valida implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
