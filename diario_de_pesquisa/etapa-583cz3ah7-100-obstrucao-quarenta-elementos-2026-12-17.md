# Etapa 583-CZ.3-AH.7.100 — obstrução no nível dos conjuntos de quarenta elementos

**Data:** 17/12/2026  
**Estado:** LIMITE ESTRUTURAL FORMULADO; IMPLEMENTAÇÃO E TESTES SUBMETIDOS À CI.

## 1. Lema estrutural

Seja A um conjunto de 40 elementos e considere uma subfamília mínima de geradores não unitários que gera A. Cada gerador selecionado possui um elemento privado; os privados são distintos. Portanto, há no máximo 39 geradores.

Se há exatamente 39 geradores, seus 39 elementos privados deixam um único elemento x. Cada gerador deve conter, além de seu privado, pelo menos um elemento; esse elemento só pode ser x. Assim, todos os geradores são pares {x,p_i}, formando uma estrela de 39 pares.

Com g_r geradores de tamanho r, q=g_2 e a=g_2+...+g_39:
\[
\boxed{N_{40}\le g_{40}+\sum_{r=2}^{38}\binom ar+\binom q{39}.}
\]

## 2. Déficit agregado

Somando os limites por nível:
\[
\boxed{D_{40}\ge\binom m{40}
-\sum_{r=2}^{38}(39-r)\binom mr.}
\]
Os coeficientes de \(\binom mr\), r=38,37,...,2, são 1,2,...,37.

## 3. Primeiro limiar de melhora sobre AH.7.99

\[
D_{40}-D_{39}=\binom m{40}-\sum_{r=2}^{39}\binom mr.
\]

Em m=116:
\[
\frac{\sum_{r=2}^{39}\binom{116}{r}}{\binom{116}{40}}
=\frac{22185422271884467061682510986135}{22056032153511627125459714675874}>1.
\]
Em m=117:
\[
\frac{\sum_{r=2}^{39}\binom{117}{r}}{\binom{117}{40}}
=\frac{5485527583830612213161727499651}{5585618532382814661642395275059}<1.
\]
Cada parcela \(\binom mr/\binom m{40}\), r<40, decresce com m. Logo, o primeiro limiar é m=117.

Diferenças exatas:
- m=116: −129.390.118.372.839.936.222.796.310.261;
- m=117: +600.545.691.313.214.690.884.006.652.448.

Para m≥117:
\[
\boxed{\mu(G)\le\max\{2^m-D_{40},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D40 | limite universal |
|---:|---:|---:|
| 117 | 5.046.214.616.540.757.512.689.056.109.227 | 166.148.453.258.497.943.355.463.193.478.933.845 |
| 118 | 9.491.883.541.768.300.334.494.105.561.677 | 332.297.507.062.687.199.925.617.270.964.524.467 |
| 119 | 16.923.349.772.851.276.723.890.598.541.123 | 664.597.074.542.685.085.175.179.639.541.631.165 |
| 120 | 29.084.089.864.136.022.289.016.797.401.825 | 1.329.198.911.695.051.736.881.530.948.312.942.751 |
| 121 | 48.642.960.365.138.982.208.885.475.447.293 | 2.658.407.348.609.466.606.825.405.235.085.241.859 |

Observação: os números acima são limites superiores; não afirmam atingibilidade. A tabela é gerada novamente pelo verificador durante a CI.

## 5. Auditoria paramétrica

Como um gerador não unitário em um universo de m elementos tem tamanho no máximo m, as coordenadas g_{m+1},...,g_{40} são necessariamente nulas. A auditoria enumera, portanto, todas as coordenadas viáveis g2,...,gm, preenchendo as demais com zero. Isso é uma redução exata do espaço, não uma amostragem.

O número de vetores viáveis para cada m é \(\binom{2m-1}{m-1}\):
- m=6: \(\binom{11}{5}=462\);
- m=7: \(\binom{13}{6}=1.716\);
- total: **2.178 vetores**.

A primeira implementação enumerava também coordenadas impossíveis (geradores de tamanho maior que m), produzindo 61.669.740 vetores redundantes e uma execução longa. A versão homologada remove essas coordenadas impossíveis e mantém a enumeração exaustiva de todos os parâmetros realizáveis.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_100_40set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_100_40set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-100.yml`
- Certificado: `artifacts/ah7100-40set-obstruction.json`

**Conclusão provisória:** a exceção de 39 geradores é uma estrela de 39 pares; o déficit melhora AH.7.99 pela primeira vez em m=117. Homologação depende do resultado da CI.


## 7. Homologação e histórico de validação

A primeira execução (49961555544) falhou por dois valores esperados incorretos no teste numérico; os demais cinco testes passaram. A execução seguinte (49965295953) detectou que o teste de contagem ainda esperava o total antigo, antes da redução exata das coordenadas inviáveis. Ambos os pontos foram corrigidos.

A execução homologatória **49965301675** terminou com sucesso:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- upload do certificado aprovado;
- artefato ID 17075439973, nome ah7100-40set-obstruction;
- SHA-256 c08214a06e5d29a902fda80151e0638e28fb9d2b1af7d8ed6278ba46ce9c5b1a.

A execução antiga 49962026254, que ainda enumera coordenadas inviáveis, não é usada como evidência de homologação. A homologação se apoia exclusivamente na execução limpa e bem-sucedida 49965301675.

**Conclusão:** AH.7.100 homologada. A CI valida o código, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite superior seja atingido.
