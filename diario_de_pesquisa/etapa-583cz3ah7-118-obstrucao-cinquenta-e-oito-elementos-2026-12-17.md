# Etapa 583-CZ.3-AH.7.118 — obstrução no nível dos conjuntos de cinquenta e oito elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 58 elementos, uma subfamília mínima de geradores não unitários possui no máximo 57 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 57 geradores, os 57 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 57 pares.

Com q=g2 e a=g2+...+g57:
\[
\boxed{N_{58}\le g_{58}+\sum_{r=2}^{56}\binom ar+\binom q{57}.}
\]

## 2. Déficit

\[
\boxed{D_{58}\ge\binom m{58}
-\sum_{r=2}^{56}(57-r)\binom mr.}
\]

## 3. Comparação com AH.7.117

\[
\boxed{D_{58}-D_{57}
=\binom m{58}-\binom m{57}
-\sum_{r=2}^{56}\binom mr.}
\]

Em m=170, a razão
\[
\frac{\binom{170}{57}+\sum_{r=2}^{56}\binom{170}{r}}{\binom{170}{58}}
=\frac{109674302169604053795970930525489861994620787}{109349228600389143015540790300033065926586600}>1,
\]
portanto
\[
D_{58}-D_{57}=-46.485.520.397.732.241.601.510.052.240.321.837.728.888.741<0.
\]

Em m=171, a razão
\[
\frac{\binom{171}{57}+\sum_{r=2}^{56}\binom{171}{r}}{\binom{171}{58}}
=\frac{5835202644923974023024984995518378564484613613}{5915744882666627686192519790280328675006243650}<1,
\]
portanto
\[
D_{58}-D_{57}=322.168.950.970.614.652.670.139.179.047.800.442.086.520.148>0.
\]

Cada parcela \(\binom mr/\binom m{58}\), r<58, decresce com m. Logo, o primeiro limiar é m=171.

Para m≥171:
\[
\boxed{\mu(G)\le\max\{2^m-D_{58},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 171 | 2.993.152.703.579.026.505.743.375.251.329.969.925.910.599.301.337.231 |
| 172 | 5.986.305.729.327.003.982.101.403.172.799.118.899.621.640.689.204.015 |
| 173 | 11.972.612.518.131.901.671.511.247.559.035.879.423.288.283.095.755.415 |
| 174 | 23.945.227.465.672.106.339.228.992.197.918.332.385.503.040.137.583.943 |
| 175 | 47.890.459.790.160.818.670.870.978.555.529.811.848.859.028.167.304.479 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g58) possui 57 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g58 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7118-58set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49971188813** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17078996593`, nome `ah7118-58set-obstruction`;
- SHA-256 do ZIP do artefato: `47496606a6f24d236abc7eafb6bf55d063f03cf345fc1eb5798866d4293860f9`.

**Conclusão:** AH.7.118 homologada. A CI confirma a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
