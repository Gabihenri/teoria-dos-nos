# Etapa 583-CZ.3-AH.7.125 — obstrução no nível dos conjuntos de sessenta e cinco elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 65 elementos, uma subfamília mínima de geradores não unitários possui no máximo 64 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 64 geradores, os 64 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 64 pares.

Com q=g2 e a=g2+...+g64:
\[
\boxed{N_{65}\le g_{65}+\sum_{r=2}^{63}\binom ar+\binom q{64}.}
\]

## 2. Déficit

\[
\boxed{D_{65}\ge\binom m{65}
-\sum_{r=2}^{63}(63-r)\binom mr.}
\]

## 3. Comparação com AH.7.124

\[
\boxed{D_{65}-D_{64}
=\binom m{65}-\binom m{64}
-\sum_{r=2}^{63}\binom mr.}
\]

Em m=191, a razão
\[
\frac{\binom{191}{64}+\sum_{r=2}^{63}\binom{191}{r}}{\binom{191}{65}}
=\frac{1907584014487902463263597611866653686304240363815}{1903004560426210249836172506197667030171202006521}>1,
\]
e a diferença é
\[
-22.741.568.870.363.531.880.593.074.752.187.734.356.668.482.322.004<0.
\]

Em m=192, a razão
\[
\frac{\binom{192}{64}+\sum_{r=2}^{63}\binom{192}{r}}{\binom{192}{65}}
=\frac{24623640746870899068686790271111085730613837195837}{24933855027946565793129063388290692426810079833472}<1,
\]
e a diferença é
\[
177.752.783.056.357.033.105.422.496.143.914.636.920.447.031.364.855>0.
\]

Cada parcela \(\binom mr/\binom m{65}\), r<65, decresce com m. Logo, o primeiro limiar é m=192.

Para m≥192:
\[
\boxed{\mu(G)\le\max\{2^m-D_{65},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 192 | 6277100279926273060569749065250882276087356617681165880192 |
| 193 | 12554200737605329177496531235924260696089350155809363137143 |
| 194 | 25108402053952145264791225549302159328298079786296785024824 |
| 195 | 50216805432381577193509128785509534878137206844896630289586 |
| 196 | 100433613513717727714871612944829502199356508234399381046888 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g65) possui 64 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g65 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7125-65set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49973162938** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17079771843`, nome `ah7125-65set-obstruction`;
- digest SHA-256 do artefato: `db575334c1c9a12eab230787cddae1e9f2f847fc6d4106419bc34aae4f10315e`.

**Conclusão:** AH.7.125 homologada. A CI confirma implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
