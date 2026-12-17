# Etapa 583-CZ.3-AH.7.302 — localização dos pares C4 e limites da compensação pela fibra total

**Data:** 17/12/2026  
**Branch:** main

## 1. Objetivo

A AH.7.301 provou que uma fibra dupla com C4 inteiramente dentro do cover mínimo força pelo menos seis representantes na fibra da união total. Nesta etapa, examinamos os outros posicionamentos de C4, distinguindo:

1. C4 entre o índice redundante i e um gerador de S;
2. C4 entre i e um índice externo;
3. C4 entre um gerador de S e um índice externo;
4. C4 entre dois índices externos.

Cada fibra dupla é contada no máximo uma vez por categoria, mesmo que possua vários pares C4 da mesma categoria. As categorias podem se sobrepor quando uma fibra dupla tem pares C4 em posições diferentes.

## 2. Censo exato de multiconjuntos 5×5

Foram examinados os 324.632 multiconjuntos de cinco geradores não vazios no universo de cinco elementos. O filtro selecionou 246.239 famílias conectadas, cobridoras e com C4.

| Categoria de localização | Famílias com a categoria | Incidências fibra-categoria |
|---|---:|---:|
| i com S (redundant_cover) | 87.450 | 134.920 |
| i com externo (redundant_external) | 55.760 | 81.180 |
| S com externo (cover_external) | 151.545 | 276.360 |
| externo com externo (external) | 157.395 | 280.810 |

As contagens não devem ser somadas como se fossem partições de famílias: uma família pode conter fibras duplas de várias categorias.

### 2.1 Tamanho da fibra total

O menor tamanho observado para a fibra da união total, entre famílias que possuem cada categoria, foi:

| Categoria | Menor tamanho da fibra total |
|---|---:|
| i com S | 6 |
| i com externo | 6 |
| S com externo | 4 |
| externo com externo | 4 |

Nas duas categorias que envolvem diretamente o índice redundante, o censo 5×5 sugere uma estrutura mais forte: a fibra total tem ao menos seis representantes. Isso é evidência finita; não foi demonstrado aqui para dimensão arbitrária.

## 3. Limite da estratégia de usar somente a fibra total

Defina D_C como o número de fibras duplas distintas de uma dada categoria C, e
\[
P_U=(n_U-1)(n_U-3),\qquad n_U=|\Phi^{-1}(U)|.
\]

A menor diferença P_U−D_C observada no censo foi:

| Categoria | Mínimo observado de P_U−D_C |
|---|---:|
| C4 interno ao cover mínimo | 14 |
| redundante com S | 12 |
| redundante com externo | 12 |
| S com externo | **−1** |
| externo com externo | 0 |

A compensação pela fibra total, isoladamente, falha para a categoria S-externo: encontramos uma família em que quatro fibras duplas dessa categoria são compensadas por uma contribuição P_U=3, produzindo P_U−D_C=−1.

Para a categoria externo-externo, a folga mínima é zero: a fibra total apenas empata com o número de fibras duplas da categoria.

## 4. Testemunha explícita: a energia está distribuída em outras fibras

Considere a família de máscaras
\[
(B_1,\ldots,B_5)=(1,3,5,9,19),
\]
isto é,
\[
\{1\},\quad\{1,2\},\quad\{1,3\},\quad\{1,4\},\quad\{1,2,5\}.
\]

Ela é conectada, cobradora e tem um único par C4:
\[
B_2\cap B_5=\{1,2\}.
\]

A fibra total tem apenas quatro representantes:
\[
\Phi^{-1}(U)=\{28,29,30,31\}
\]
(máscaras binárias dos subconjuntos de índices). Logo P_U=3.

As sete fibras duplas são:

| União Y (máscara) | Representantes | Cover mínimo S | Categoria |
|---:|---|---|---|
| 3 | 2, 3 | {1} | S-externo |
| 5 | 4, 5 | {2} | externo-externo |
| 7 | 6, 7 | {1,2} | S-externo |
| 9 | 8, 9 | {3} | externo-externo |
| 11 | 10, 11 | {1,3} | S-externo |
| 13 | 12, 13 | {2,3} | externo-externo |
| 15 | 14, 15 | {1,2,3} | S-externo |

Os índices de S e os representantes estão em codificação zero-based/binária no verificador; a tabela de S acima usa índices matemáticos 1,…,5.

O perfil de multiplicidades das fibras é:
- duas fibras singleton;
- sete fibras duplas;
- quatro fibras de multiplicidade quatro.

Assim,
\[
D=7,\qquad P=4(4-1)(4-3)=12,
\]
e
\[
\boxed{P-D=5>0.}
\]

O exemplo não refuta a desigualdade auxiliar global. Ele refuta somente a tentativa de atribuir toda a compensação à fibra da união total: três outras fibras de multiplicidade quatro carregam o restante da energia.

## 5. Resultado adicional do censo: a desigualdade global continua positiva

Para cada uma das quatro categorias, restringimos às famílias que contêm pelo menos uma fibra dupla dessa categoria e calculamos o mínimo global P−D. Os mínimos encontrados foram:

| Categoria presente | Mínimo global P−D |
|---|---:|
| C4 interno ao cover mínimo | 40 |
| redundante com S | 27 |
| redundante com externo | 38 |
| S com externo | 5 |
| externo com externo | 5 |

Esses números são mínimos sobre subfamílias selecionadas, não limites universais. Em particular, não provam P≥D fora do universo finito enumerado.

## 6. Artefatos e reprodutibilidade

- scripts/verify_stage583cz3ah7_302_c4_location_census.py
- scripts/tests/test_stage583cz3ah7_302_c4_location_census.py
- .github/workflows/verify-stage583cz3ah7-302.yml

O script enumera os multiconjuntos, constrói todas as fibras, identifica as fibras duplas, classifica as posições dos pares C4 e mede tanto a contribuição da fibra total quanto a energia global P−D.

## 7. Estado científico e próxima pergunta

**Computacionalmente exato em 5×5:** as frequências de cada categoria, os tamanhos mínimos das fibras totais e as folgas mínimas P_U−D_C e P−D listadas acima.

**Não demonstrado em dimensão arbitrária:** os limites de tamanho seis para as categorias que envolvem o índice redundante; a desigualdade global P≥D.

**Conclusão metodológica:** não devemos tentar provar P≥D cobrando cada fibra dupla somente da fibra da união total. A energia pode estar distribuída por várias fibras grandes, como mostra a testemunha (1,3,5,9,19).

Próximo passo AH.7.303: procurar uma decomposição local da energia P em blocos associados às fibras duplas, com controle de sobreposição entre blocos. A prioridade será compreender se as fibras múltiplas de tamanho quatro da testemunha podem ser associadas a grupos de fibras duplas sem dupla contagem.

## 8. CI, correção e homologação

A primeira execução falhou porque as asserções de totais por categoria não incluíam a categoria interna já auditada na AH.7.301. O código de enumeração havia contado corretamente as fibras internas, mas o dicionário esperado estava incompleto. Corrigimos as asserções do verificador e dos testes para incluir explicitamente 11.085 famílias e 12.150 incidências da categoria interna.

A execução final [50019838144](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50019838144) concluiu com sucesso: censo exato e testes unitários aprovados. A execução [50019831932](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50019831932) passou pelo censo, mas sua etapa de testes usou a versão intermediária do teste; não é considerada homologação final.
