# Etapa 583-CZ.3-AH.7.128 — obstrução no nível dos conjuntos de sessenta e oito elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49974420007 aprovada em 17/12/2026; artefato `ah7128-68set-obstruction` (ID 17079282626), SHA-256 `5d806ccaf9c846308f2961861bd4066ca38f7764f08fe8e878a7382951cb8f22`.

## 1. Estrutura extrema

Considere um conjunto-alvo de 68 elementos e uma subfamília mínima de geradores não unitários. Cada gerador possui ao menos um elemento privado, e os elementos privados são distintos; logo, a subfamília tem no máximo 68 membros. No caso relevante de 67 geradores, os 67 elementos privados deixam um único elemento comum. Cada gerador é, portanto, um par formado por esse elemento comum e um privado: uma estrela de 67 pares.

Escrevendo q=g2 e a=Σ(g2,...,g67), a contagem excepcional de conjuntos de 68 elementos formados por 67 pares da estrela é exatamente C(q,67). A estimativa estrutural de nível fica
\[
N_{68}\le g_{68}+\sum_{r=2}^{66}\binom ar+\binom q{67}.
\]
O termo da estrela não deve ser substituído por uma soma irrestrita de binomiais.

## 2. Déficit

A recorrência de obstrução fornece
\[
\boxed{D_{68}\ge\binom m{68}
-\sum_{r=2}^{66}(67-r)\binom mr.}
\]
Trata-se de limite inferior para o déficit e, consequentemente, de limite superior para a quantidade objeto. Não há afirmação de atingibilidade.

## 3. Comparação com AH.7.127

Subtraindo a expressão anterior:
\[
\boxed{D_{68}-D_{67}
=\binom m{68}-\binom m{67}
-\sum_{r=2}^{66}\binom mr.}
\]

Em m=200, a razão
\[
\frac{\binom{200}{67}+\sum_{r=2}^{66}\binom{200}{r}}{\binom{200}{68}}
=\frac{7160924067557375441105357890220968093591235419436747}{7145115936354670554412502694417929972719617052821075}>1,
\]
portanto a diferença é negativa:
\[
-6.291.636.218.676.544.903.756.367.929.609.172.106.904.109.913.037.456<0.
\]

Em m=201:
\[
\frac{\binom{201}{67}+\sum_{r=2}^{66}\binom{201}{r}}{\binom{201}{68}}
=\frac{8197191213787287997711296429299889589088065658364734}{8296730987843657430427778769530663946898480636798275}<1,
\]
e
\[
51.561.602.961.199.366.147.137.852.239.541.117.345.794.958.828.574.238>0.
\]

Cada razão \(\binom mr/\binom m{68}\), com r<68, decresce quando m cresce. Logo, o primeiro limiar é **m=201**.

Para m≥201:
\[
\boxed{\mu(G)\le\max\{2^m-D_{68},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 201 | 3.213.875.666.978.353.899.755.415.633.005.673.921.229.874.824.990.221.497.066.400 |
| 202 | 6.427.751.385.518.310.760.710.197.413.149.200.082.000.866.995.775.401.822.720.103 |
| 203 | 12.855.502.938.304.702.842.371.583.075.224.692.741.843.430.242.743.899.957.250.961 |
| 204 | 25.711.006.259.135.438.069.266.268.955.114.632.846.590.294.599.132.666.938.995.975 |
| 205 | 51.422.013.283.322.940.907.578.743.519.559.760.418.987.457.425.555.067.926.966.723 |

Os valores são limites superiores calculados pela expressão; não são máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g68) tem 67 coordenadas inteiras não negativas, com soma ≤m. Para m=6 e m=7, a enumeração exaustiva das composições viáveis contém, respectivamente, 462 e 1.716 vetores, totalizando 2.178. O certificado registrará os mínimos auditados e a expressão-alvo. Essa enumeração finita verifica a implementação nos casos pequenos; não substitui a demonstração estrutural para m geral.

## 6. Arquivos e CI

A etapa inclui analisador, sete testes, workflow dedicado e certificado JSON. A execução CI homologatória terminou com sucesso.

## 7. Escopo e ressalvas

O resultado é uma obstrução combinatória e um limite superior. CI verde confirma os testes, a enumeração paramétrica indicada e a geração do certificado; não demonstra atingibilidade, optimalidade ou novidade na literatura.


## 8. Homologação

A execução [49974420007](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49974420007) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17079282626`, nome `ah7128-68set-obstruction`;
- SHA-256 `5d806ccaf9c846308f2961861bd4066ca38f7764f08fe8e878a7382951cb8f22`.

A homologação confirma os testes e a auditoria finita descrita; não demonstra atingibilidade nem optimalidade do limite superior.
