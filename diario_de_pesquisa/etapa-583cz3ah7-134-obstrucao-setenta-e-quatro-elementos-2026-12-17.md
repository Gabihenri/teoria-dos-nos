# Etapa 583-CZ.3-AH.7.134 — obstrução no nível dos conjuntos de setenta e quatro elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49975611000 aprovada em 17/12/2026; artefato `ah7134-74set-obstruction` (ID 17080451695), SHA-256 `338be5349238d2b92e6e5e91f547fe307678e3b2265cd5eef50ccb4e4ad4a39e`.

## 1. Estrutura extrema

Para um conjunto-alvo de 74 elementos, uma subfamília mínima de geradores não unitários possui no máximo 74 membros, pois cada gerador contém ao menos um elemento privado e os elementos privados são distintos. Se houver exatamente 73 geradores, os 73 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 73 pares.

Com q=g2 e a=Σ(g2,...,g73), a contribuição excepcional da estrela é exatamente C(q,73), escolhendo 73 folhas. A estimativa:
\[
N_{74}\le g_{74}+\sum_{r=2}^{72}\binom ar+\binom q{73}.
\]

## 2. Déficit

\[
\boxed{D_{74}\ge\binom m{74}
-\sum_{r=2}^{72}(73-r)\binom mr.}
\]

## 3. Comparação com AH.7.133

\[
D_{74}-D_{73}=\binom m{74}-\binom m{73}
-\sum_{r=2}^{72}\binom mr.
\]

Em m=218:
\[
\frac{\binom{218}{73}+\sum_{r=2}^{72}\binom{218}{r}}{\binom{218}{74}}
=\frac{2373173165904202456491092816967826241071089923968989426976}{2368698650116646743849745946739586103825319663728909708825}>1,
\]
e
\[
D_{74}-D_{73}=-487722220843572677906808854878174959788958366168689278459<0.
\]

Em m=219:
\[
\frac{\binom{219}{73}+\sum_{r=2}^{72}\binom{219}{r}}{\binom{219}{74}}
=\frac{2243178964876945983589686733264558363665372588000208232}{2268580693921438072740009893669644924836529448567254395}<1,
\]
e
\[
D_{74}-D_{73}=4366379410644878680316499011511544259393666233451266096559>0.
\]

Como C(m,r)/C(m,74) decresce com m para r<74, o primeiro limiar de melhoria é **m=219**.

Para m≥219:
\[
\boxed{\mu(G)\le\max\{2^m-D_{74},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 219 | 842498297744735372002538734272317052444388698610432159720170460953 |
| 220 | 1684996599855850154649956148861133116400321656614530552891607034014 |
| 221 | 3369993213786282982921693694485380977091626010987976538474390930242 |
| 222 | 6739986459719014467893226672118167220584730068424900447343046534493 |
| 223 | 13479972983730925939886131910531144973972416229747695635474622401163 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g74) para m=6 e m=7: 462 e 1.716 vetores, totalizando 2.178. Ela verifica a implementação em parâmetros pequenos, sem substituir a prova estrutural geral.

## 6. Arquivos e CI

Inclui analisador Python, sete testes, workflow dedicado e certificado JSON. A homologação será registrada após a conclusão da CI.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.


## 8. Homologação

A execução [49975611000](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49975611000) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17080451695`, nome `ah7134-74set-obstruction`;
- SHA-256 `338be5349238d2b92e6e5e91f547fe307678e3b2265cd5eef50ccb4e4ad4a39e`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.
