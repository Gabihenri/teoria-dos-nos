# Etapa 583-CZ.3-AH.7.136 — obstrução no nível dos conjuntos de setenta e seis elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49975928256 aprovada em 17/12/2026; artefato `ah7136-76set-obstruction` (ID 17079174354), SHA-256 `4598831c05ea8f4c0b0017d396c28a14738fb2c548fd8706d49b3444c526fc7b`.

## 1. Estrutura extrema

Para um conjunto-alvo de 76 elementos, uma subfamília mínima de geradores não unitários possui no máximo 75 membros, pois cada gerador contém ao menos um elemento privado e os elementos privados são distintos. Se houver exatamente 75 geradores, os 75 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 75 pares.

Com q=g2 e a=Σ(g2,...,g75), a contribuição excepcional da estrela é exatamente C(q,75), escolhendo 75 folhas. A estimativa:
\[
N_{76}\le g_{76}+\sum_{r=2}^{74}\binom ar+\binom q{75}.
\]

## 2. Déficit

\[
\boxed{D_{76}\ge\binom m{76}
-\sum_{r=2}^{74}(75-r)\binom mr.}
\]

## 3. Comparação com AH.7.135

\[
D_{76}-D_{75}=\binom m{76}-\binom m{75}
-\sum_{r=2}^{74}\binom mr.
\]

Em m=224:
\[
\frac{\binom{224}{75}+\sum_{r=2}^{74}\binom{224}{r}}{\binom{224}{76}}
=\frac{11633386721259639708351347497117379677847163443835576954923038}{11612519916027150060345287082172238263838884235920118372525544}>1,
\]
e
\[
D_{76}-D_{75}=-20866805232489648006060414945141414008279207915458582397494<0.
\]

Em m=225:
\[
\frac{\binom{225}{75}+\sum_{r=2}^{74}\binom{225}{r}}{\binom{225}{76}}
=\frac{17343608921592679385922548563059657959373822176732033129229244}{17535684436953750091125433513347339660159388946859239153142600}<1,
\]
e
\[
D_{76}-D_{75}=192075515361070705202884950287681700785566770127206023913356>0.
\]

Como C(m,r)/C(m,76) decresce com m para r<76, o primeiro limiar de melhoria é **m=225**.

Para m≥225:
\[
\boxed{\mu(G)\le\max\{2^m-D_{76},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 225 | 53919891769290887152610429719508140461668238224140551302813540652782 |
| 226 | 107839783730657289666291564641901231211018177233847872732833105235345 |
| 227 | 215679568079274735880774540904578143175364284840954471678201447022243 |
| 228 | 431359137569439528025770647681804688652814839399553190571327144111525 |
| 229 | 862718277960659168579984427108906181909802218234394875572502788340403 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g76) para m=6 e m=7: 462 e 1.716 vetores, totalizando 2.178. Ela verifica a implementação em parâmetros pequenos, sem substituir a prova estrutural geral.

## 6. Arquivos e CI

Inclui analisador Python, sete testes, workflow dedicado e certificado JSON. A homologação será registrada após a conclusão da CI.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.


## 8. Homologação

A execução [49975928256](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49975928256) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17079174354`, nome `ah7136-76set-obstruction`;
- SHA-256 `4598831c05ea8f4c0b0017d396c28a14738fb2c548fd8706d49b3444c526fc7b`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.
