# Etapa 583-CZ.3-AH.7.123 — obstrução no nível dos conjuntos de sessenta e três elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 63 elementos, uma subfamília mínima de geradores não unitários possui no máximo 62 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 62 geradores, os 62 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 62 pares.

Com q=g2 e a=g2+...+g62:
\[
\boxed{N_{63}\le g_{63}+\sum_{r=2}^{61}\binom ar+\binom q{62}.}
\]

## 2. Déficit

\[
\boxed{D_{63}\ge\binom m{63}
-\sum_{r=2}^{61}(62-r)\binom mr.}
\]

## 3. Comparação com AH.7.122

\[
\boxed{D_{63}-D_{62}
=\binom m{63}-\binom m{62}
-\sum_{r=2}^{61}\binom mr.}
\]

Em m=185, a razão
\[
\frac{\binom{185}{62}+\sum_{r=2}^{61}\binom{185}{r}}{\binom{185}{63}}
=\frac{21110196094588880898534026484414237298841617709879}{21056493821732046750806673086882741947460256266400}>1,
\]
e a diferença é
\[
-537.022.728.568.341.477.273.533.975.314.953.513.813.614.434.790<0.
\]

Em m=186, a razão
\[
\frac{\binom{186}{62}+\sum_{r=2}^{61}\binom{186}{r}}{\binom{186}{63}}
=\frac{20956905845527077266875610356055770367615402774251}{21227684828412795098374207014418373995813591683200}<1,
\]
e a diferença é
\[
4.061.684.743.285.767.472.478.949.875.439.054.422.972.833.634.235>0.
\]

Cada parcela \(\binom mr/\binom m{63}\), r<63, decresce com m. Logo, o primeiro limiar é m=186.

Para m≥186:
\[
\boxed{\mu(G)\le\max\{2^m-D_{63},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 186 | 98.079.681.320.007.715.697.762.618.778.513.318.224.481.447.375.655.559.344 |
| 187 | 196.159.366.701.700.174.681.292.710.035.976.511.888.017.317.724.144.764.083 |
| 188 | 392.318.746.662.500.036.356.570.792.055.870.600.723.104.931.994.019.311.670 |
| 189 | 784.637.523.684.725.636.617.105.247.495.037.689.239.933.622.128.344.931.993 |
| 190 | 1.569.275.108.088.902.401.042.137.821.756.668.354.067.314.760.537.302.469.884 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g63) possui 62 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g63 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7123-63set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49972585445** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17078482872`, nome `ah7123-63set-obstruction`;
- digest SHA-256 do artefato: `544c0491b709e2aa0118ef1704b1b45058a6740d69d732b6e1987a13753a4434`.

**Conclusão:** AH.7.123 homologada. A CI confirma implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
