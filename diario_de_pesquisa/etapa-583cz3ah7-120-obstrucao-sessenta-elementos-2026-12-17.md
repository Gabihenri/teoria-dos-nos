# Etapa 583-CZ.3-AH.7.120 — obstrução no nível dos conjuntos de sessenta elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 60 elementos, uma subfamília mínima de geradores não unitários possui no máximo 59 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 59 geradores, os 59 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 59 pares.

Com q=g2 e a=g2+...+g59:
\[
\boxed{N_{60}\le g_{60}+\sum_{r=2}^{58}\binom ar+\binom q{59}.}
\]

## 2. Déficit

\[
\boxed{D_{60}\ge\binom m{60}
-\sum_{r=2}^{58}(59-r)\binom mr.}
\]

## 3. Comparação com AH.7.119

\[
\boxed{D_{60}-D_{59}
=\binom m{60}-\binom m{59}
-\sum_{r=2}^{58}\binom mr.}
\]

Em m=176, a razão
\[
\frac{\binom{176}{59}+\sum_{r=2}^{58}\binom{176}{r}}{\binom{176}{60}}
=\frac{702895653961123655587665640298463535796330346871}{700938637298704280812242467451564851471559064800}>1,
\]
e a diferença é
\[
-1957016662419374775423172846898684324771282071<0.
\]

Em m=177, a razão
\[
\frac{\binom{177}{59}+\sum_{r=2}^{58}\binom{177}{r}}{\binom{177}{60}}
=\frac{40243676787962090256008945359219781817241208843}{40784398028228355589666968027260676762151858800}<1,
\]
e a diferença é
\[
14058752246922898675108589369063268567676898882>0.
\]

Cada parcela \(\binom mr/\binom m{60}\), r<60, decresce com m. Logo, o primeiro limiar é m=177.

Para m≥177:
\[
\boxed{\mu(G)\le\max\{2^m-D_{60},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 177 | 191561827144253024551681628426590680929967228767287315 |
| 178 | 383123668347258296026261931961770730923203025211483601 |
| 179 | 766247382784806657659969440095655262833580402996238135 |
| 180 | 1532494871192024672474213999846371914150725581160287069 |
| 181 | 3064989953628872059256978239002866605268580712656185411 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g60) possui 59 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g60 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado \`artifacts/ah7120-60set-obstruction.json\` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49971776155** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17078662102`, nome `ah7120-60set-obstruction`;
- SHA-256 do ZIP do artefato: `e755fa53eb3e4e551a2fbc08e199edd37f1d5c140694fb681f8a338fe28649f0`.

**Conclusão:** AH.7.120 homologada. A CI confirma implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
