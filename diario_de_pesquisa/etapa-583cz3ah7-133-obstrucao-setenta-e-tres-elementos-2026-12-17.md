# Etapa 583-CZ.3-AH.7.133 — obstrução no nível dos conjuntos de setenta e três elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49975413023 aprovada em 17/12/2026; artefato `ah7133-73set-obstruction` (ID 17078984861), SHA-256 `1adbd1ab11e871ed5bfd29de956255cd496957f338b8396edeb5206473cb992b`.

## 1. Estrutura extrema

Para um conjunto-alvo de 73 elementos, uma subfamília mínima de geradores não unitários possui no máximo 73 membros, pois cada gerador contém ao menos um elemento privado e os elementos privados são distintos. Se houver exatamente 72 geradores, os 72 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 72 pares.

Com q=g2 e a=Σ(g2,...,g72), a contribuição excepcional da estrela é exatamente C(q,72), escolhendo 72 folhas. A estimativa de nível:
\[
N_{73}\le g_{73}+\sum_{r=2}^{71}\binom ar+\binom q{72}.
\]

## 2. Déficit

\[
\boxed{D_{73}\ge\binom m{73}
-\sum_{r=2}^{71}(72-r)\binom mr.}
\]

## 3. Comparação com AH.7.132

\[
D_{73}-D_{72}=\binom m{73}-\binom m{72}
-\sum_{r=2}^{71}\binom mr.
\]

Em m=215:
\[
\frac{\binom{215}{72}+\sum_{r=2}^{71}\binom{215}{r}}{\binom{215}{73}}
=\frac{38577788219959199685671451192418256660402003252481233548550}{38503178364876122647339495558215514824392523320398344913650}>1,
\]
e
\[
D_{73}-D_{72}=-74609855083077038331955634202741836009479932082888634900<0.
\]

Em m=216:
\[
\frac{\binom{216}{72}+\sum_{r=2}^{71}\binom{216}{r}}{\binom{216}{73}}
=\frac{57500107764142476621302460596376844913946284809933941372165}{58158647040652045397379937346675183231250245015426870638800}<1,
\]
e
\[
D_{73}-D_{72}=658539276509568776077476750298338317303960205492929266635>0.
\]

Como C(m,r)/C(m,73) decresce com m para r<73, o primeiro limiar de melhoria é **m=216**.

Para m≥216:
\[
\boxed{\mu(G)\le\max\{2^m-D_{73},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 216 | 105312286296647620716371267782864769721482902717994001286329233776 |
| 217 | 210624573251834517942311311643206289741304122739948208065587749307 |
| 218 | 421249148628506575579483028182754098783106869410736896775740583508 |
| 219 | 842498302111114782647417414588816063955932958004098393171436557512 |
| 220 | 1684996613930432828271737545624247860691304354373445985582783880608 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g73) para m=6 e m=7: 462 e 1.716 vetores, totalizando 2.178. Ela é uma verificação finita da implementação e não substitui a demonstração estrutural geral.

## 6. Arquivos e CI

Inclui analisador Python, sete testes, workflow dedicado e certificado JSON. O estado de homologação será atualizado após a conclusão da CI.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.


## 8. Homologação

A execução [49975413023](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49975413023) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17078984861`, nome `ah7133-73set-obstruction`;
- SHA-256 `1adbd1ab11e871ed5bfd29de956255cd496957f338b8396edeb5206473cb992b`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.
