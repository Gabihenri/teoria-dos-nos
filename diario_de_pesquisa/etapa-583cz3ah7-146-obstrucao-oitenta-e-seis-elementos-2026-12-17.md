# Etapa 583-CZ.3-AH.7.146 — obstrução no nível dos conjuntos de oitenta e seis elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49978339267 concluída com sucesso em 17/12/2026; artefato `ah7146-86set-obstruction` (ID 17080758835), SHA-256 `c35a4aa1323c00e758d4c8845085e3cc6d578802f39816d4fd9789f3837d51b9`.

## 1. Estrutura extrema

Para um conjunto-alvo de 86 elementos, uma subfamília mínima de geradores não unitários possui no máximo 85 membros. Se houver exatamente 85 geradores, os 85 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 85 pares.

Com q=g2 e a=Σ(g2,...,g85), a contribuição excepcional da estrela é C(q,85), escolhendo 85 folhas. A estimativa:
\[
N_{86}\le g_{86}+\sum_{r=2}^{84}\binom ar+\binom q{85}.
\]

## 2. Déficit

\[
\boxed{D_{86}\ge\binom m{86}
-\sum_{r=2}^{84}(85-r)\binom mr.}
\]

## 3. Comparação com AH.7.145

\[
D_{86}-D_{85}=\binom m{86}-\binom m{85}
-\sum_{r=2}^{84}\binom mr.
\]

Em m=254:
\[
D_{86}-D_{85}=-3057857256884137202558987604017630558696862307819715782817833805111<0.
\]
A razão de comparação é
\[
\frac{\binom{254}{85}+\sum_{r=2}^{84}\binom{254}{r}}{\binom{254}{86}}
=\frac{158233243799206795642254145998338574529760275712688887801028719074}{158008219348777467715066053599779620187373281650740273790960440775}>1.
\]

Em m=255:
\[
D_{86}-D_{85}=31999794824643625159024615366534063002006550964571981106767198005349>0.
\]
A razão é
\[
\frac{\binom{255}{85}+\sum_{r=2}^{84}\binom{255}{r}}{\binom{255}{86}}
=\frac{8419471125827737107068492345070494716921304129536477942381827767296}{8503460088622077330582992647869796719551242583511732485969143247625}<1.
\]

Como C(m,r)/C(m,86) decresce com m para r<86, o primeiro limiar de melhoria é **m=255**.

Para m≥255:
\[
\boxed{\mu(G)\le\max\{2^m-D_{86},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 255 | 57896044358740230876633830286830007585136394843586985855052950464440691342353 |
| 256 | 115792088749480256577911285732684630536806852689180522674677882035648580711220 |
| 257 | 231584177601075612143521721347561082381251155501774422858711138957234423069956 |
| 258 | 463168355434912329837393339794068682193829102988874052632431628984984110927123 |
| 259 | 926336711335346870775486473786030399250311789948398519094881960110998751407163 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g86) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49978339267](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49978339267) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17080758835`, nome `ah7146-86set-obstruction`;
- SHA-256 `c35a4aa1323c00e758d4c8845085e3cc6d578802f39816d4fd9789f3837d51b9`.

A homologação confirma a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
