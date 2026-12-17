# Etapa 583-CZ.3-AH.7.114 — obstrução no nível dos conjuntos de cinquenta e quatro elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 54 elementos, uma subfamília mínima de geradores não unitários possui no máximo 53 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 53 geradores, os 53 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 53 pares.

Com q=g2 e a=g2+...+g53:
\[
\boxed{N_{54}\le g_{54}+\sum_{r=2}^{52}\binom ar+\binom q{53}.}
\]

## 2. Déficit

\[
\boxed{D_{54}\ge\binom m{54}
-\sum_{r=2}^{52}(53-r)\binom mr.}
\]

## 3. Comparação com AH.7.113

\[
\boxed{D_{54}-D_{53}
=\binom m{54}-\binom m{53}
-\sum_{r=2}^{52}\binom mr.}
\]

Em m=158:
\[
\frac{\binom{158}{53}+\sum_{r=2}^{52}\binom{158}{r}}
{\binom{158}{54}}
=\frac{630622094190762238901922801756560847711}{628490335974544793047962257625731877100}>1.
\]
Diferença: −26.440.197.155.744.980.926.672.628.854.671.722.488.233.

Em m=159:
\[
\frac{\binom{159}{53}+\sum_{r=2}^{52}\binom{159}{r}}
{\binom{159}{54}}
=\frac{344086991034206503363056759095746691032}{349110019068370308608283975013599128795}<1.
\]
Diferença: +169.838.623.891.146.582.951.622.624.614.426.625.642.556.

Cada parcela \(\binom mr/\binom m{54}\), r<54, decresce com m. Logo, o primeiro limiar é m=159.

Para m≥159:
\[
\boxed{\mu(G)\le\max\{2^m-D_{54},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D54 | limite universal |
|---:|---:|---:|
| 159 | 1.401.330.449.254.483.989.113.649.329.297.601.291.893.097 | 730.749.417.335.002.204.617.853.302.708.812.212.226.674.378.391 |
| 160 | 2.632.822.274.617.821.395.275.676.033.980.775.958.135.529 | 1.461.499.004.508.628.300.382.289.557.040.249.038.879.974.407.447 |
| 161 | 4.703.248.283.250.713.079.843.138.936.408.928.594.358.765 | 2.922.998.571.413.522.585.694.289.822.293.629.630.383.270.727.187 |
| 162 | 8.115.185.142.417.445.957.107.258.800.498.576.847.242.013 | 5.845.998.434.138.469.255.368.782.223.606.331.580.046.882.929.891 |
| 163 | 13.647.747.436.666.931.509.056.479.456.358.593.011.541.313 | 11.691.999.450.899.786.678.697.969.605.250.807.798.654.448.802.495 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g54) possui 53 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g54 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7114-54set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49970050089** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17077639428`, nome `ah7114-54set-obstruction`;
- SHA-256 do ZIP do artefato: `852e0c252ed4a1ba97468400e74035d9526de8daa367053e3592cac54a88f177`.

**Conclusão:** AH.7.114 homologada. A CI confirma a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
