# Etapa 583-CZ.3-AH.7.141 — obstrução no nível dos conjuntos de oitenta e um elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49977181141 concluída com sucesso em 17/12/2026; artefato `ah7141-81set-obstruction` (ID 17081510667), SHA-256 `6e335e9b7d9037b3d791d5e17f89c84bf5bf0cacf0089f375be7d2f4dc30c857`.

## 1. Estrutura extrema

Para um conjunto-alvo de 81 elementos, uma subfamília mínima de geradores não unitários possui no máximo 80 membros. Se houver exatamente 80 geradores, os 80 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 80 pares.

Com q=g2 e a=Σ(g2,...,g80), a contribuição excepcional da estrela é C(q,80), escolhendo 80 folhas. A estimativa:
\[
N_{81}\le g_{81}+\sum_{r=2}^{79}\binom ar+\binom q{80}.
\]

## 2. Déficit

\[
\boxed{D_{81}\ge\binom m{81}
-\sum_{r=2}^{79}(80-r)\binom mr.}
\]

## 3. Comparação com AH.7.140

\[
D_{81}-D_{80}=\binom m{81}-\binom m{80}
-\sum_{r=2}^{79}\binom mr.
\]

Em m=239:
\[
D_{81}-D_{80}=-251512501146324460715397689410357767729515914646801356372345764<0.
\]
A razão de comparação é
\[
\frac{\binom{239}{80}+\sum_{r=2}^{79}\binom{239}{r}}{\binom{239}{81}}
=\frac{330574622764583970126281155571180663621835120662983927500936587}{330048445983943123974156892622623429798133204523555472780492349}>1.
\]

Em m=240:
\[
D_{81}-D_{80}=2473638340732347555166317728228605208758094053013180607803899607>0.
\]
A razão é
\[
\frac{\binom{240}{80}+\sum_{r=2}^{79}\binom{240}{r}}{\binom{240}{81}}
=\frac{75847901223452645823174358170491488358098479733353551669161059}{76644051317025979442474750101044628109871281166573114143510560}<1.
\]

Como C(m,r)/C(m,81) decresce com m para r<81, o primeiro limiar de melhoria é **m=240**.

Para m≥240:
\[
\boxed{\mu(G)\le\max\{2^m-D_{81},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 240 | 1766847044657384237877340643511103362998862478514345786377497691504920416 |
| 241 | 3533694091788406816487028842188524454226330165786785625768175990813759159 |
| 242 | 7067388191500753657463749271306797471959191493306885239869496517783927464 |
| 243 | 14134776401077262723127453613553540079623638786342284598131787636614227306 |
| 244 | 28269552838306036262654817368986970430657789172141597433049164475321180328 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g81) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49977181141](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49977181141) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17081510667`, nome `ah7141-81set-obstruction`;
- SHA-256 `6e335e9b7d9037b3d791d5e17f89c84bf5bf0cacf0089f375be7d2f4dc30c857`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
