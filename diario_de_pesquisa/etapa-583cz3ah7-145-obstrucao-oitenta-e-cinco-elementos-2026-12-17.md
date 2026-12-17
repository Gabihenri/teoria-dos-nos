# Etapa 583-CZ.3-AH.7.145 — obstrução no nível dos conjuntos de oitenta e cinco elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49978008828 concluída com sucesso em 17/12/2026; artefato `ah7145-85set-obstruction` (ID 17082001304), SHA-256 `3fb28b3c66d6523981a3ec1b9b8fd542ff97030ea25121cf89aa1771159faeed`.

## 1. Estrutura extrema

Para um conjunto-alvo de 85 elementos, uma subfamília mínima de geradores não unitários possui no máximo 84 membros. Se houver exatamente 84 geradores, os 84 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 84 pares.

Com q=g2 e a=Σ(g2,...,g84), a contribuição excepcional da estrela é C(q,84), escolhendo 84 folhas. A estimativa:
\[
N_{85}\le g_{85}+\sum_{r=2}^{83}\binom ar+\binom q{84}.
\]

## 2. Déficit

\[
\boxed{D_{85}\ge\binom m{85}
-\sum_{r=2}^{83}(84-r)\binom mr.}
\]

## 3. Comparação com AH.7.144

\[
D_{85}-D_{84}=\binom m{85}-\binom m{84}
-\sum_{r=2}^{83}\binom mr.
\]

Em m=251:
\[
D_{85}-D_{84}=-465764170303793776038806591486277038019167774330375585972944478200<0.
\]
A razão de comparação é
\[
\frac{\binom{251}{84}+\sum_{r=2}^{83}\binom{251}{r}}{\binom{251}{85}}
=\frac{1084794335931400109770265401008824915060819532141944441466349}{1083217287408358739277938844941042242028750577604998101687241}>1.
\]

Em m=252:
\[
D_{85}-D_{84}=4815474167089844297384986916731683334887391478019533410759320434699>0.
\]
A razão é
\[
\frac{\binom{252}{84}+\sum_{r=2}^{83}\binom{252}{r}}{\binom{252}{85}}
=\frac{1904114487966113271145312436089339678019417046865037336798718200951}{1923299644010295917748439874004605348676338925263521533654333023400}<1.
\]

Como C(m,r)/C(m,85) decresce com m para r<85, o primeiro limiar de melhoria é **m=252**.

Para m≥252:
\[
\boxed{\mu(G)\le\max\{2^m-D_{85},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 252 | 7237005538208071908454509375783240555982102847992442208714549778767234391528 |
| 253 | 14474011081231617983998863048951468028695889030872275895448632968293789238419 |
| 254 | 28948022177841186809874846542135509990559382142445061773616617340811428758080 |
| 255 | 57896044390740025701277455445854622951670457845593536819624931571207889347702 |
| 256 | 115792088851595355565610435614876451844444302812593900184033256921585842337488 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g85) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49978008828](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49978008828) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17082001304`, nome `ah7145-85set-obstruction`;
- SHA-256 `3fb28b3c66d6523981a3ec1b9b8fd542ff97030ea25121cf89aa1771159faeed`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
