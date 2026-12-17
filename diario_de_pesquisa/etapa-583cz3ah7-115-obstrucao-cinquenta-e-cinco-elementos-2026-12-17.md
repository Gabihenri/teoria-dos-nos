# Etapa 583-CZ.3-AH.7.115 — obstrução no nível dos conjuntos de cinquenta e cinco elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 55 elementos, uma subfamília mínima de geradores não unitários possui no máximo 54 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 54 geradores, os 54 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 54 pares.

Com q=g2 e a=g2+...+g54:
\[
\boxed{N_{55}\le g_{55}+\sum_{r=2}^{53}\binom ar+\binom q{54}.}
\]

## 2. Déficit

\[
\boxed{D_{55}\ge\binom m{55}
-\sum_{r=2}^{53}(54-r)\binom mr.}
\]

## 3. Comparação com AH.7.114

\[
\boxed{D_{55}-D_{54}
=\binom m{55}-\binom m{54}
-\sum_{r=2}^{53}\binom mr.}
\]

Em m=161:
\[
\frac{\binom{161}{54}+\sum_{r=2}^{53}\binom{161}{r}}
{\binom{161}{55}}
=\frac{231538813436561554565379935816812257985819}{230782055868862324785839607749811625870880}>1.
\]
Diferença: −171.027.210.300.025.930.176.114.143.142.142.857.976.214.

Em m=162:
\[
\frac{\binom{162}{54}+\sum_{r=2}^{53}\binom{162}{r}}
{\binom{162}{55}}
=\frac{238061168327071488979737885950274358674187}{241487113934973489812774292461519427431040}<1.
\]
Diferença: +1.120.284.213.783.954.272.402.904.929.177.137.483.490.931.

Cada parcela \(\binom mr/\binom m{55}\), r<55, decresce com m. Logo, o primeiro limiar é m=162.

Para m≥162:
\[
\boxed{\mu(G)\le\max\{2^m-D_{55},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 162 | 5.845.997.313.854.255.471.414.509.820.701.402.402.909.399.438.960 |
| 163 | 11.691.995.747.992.724.726.783.292.044.307.733.982.956.282.377.275 |
| 164 | 23.383.995.198.892.511.405.481.261.649.558.541.781.610.731.188.246 |
| 165 | 46.767.998.896.999.134.809.255.179.517.731.277.617.608.536.103.617 |
| 166 | 93.536.014.792.426.493.615.095.671.472.690.943.343.991.219.652.844 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g55) possui 54 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g55 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7115-55set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49970325635** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17077712686`, nome `ah7115-55set-obstruction`;
- SHA-256 do ZIP do artefato: `d555fee51b10859debbe17fc35c215a69f8050cc9dad8ae625951710918fa88f`.

**Conclusão:** AH.7.115 homologada. A CI confirma a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
