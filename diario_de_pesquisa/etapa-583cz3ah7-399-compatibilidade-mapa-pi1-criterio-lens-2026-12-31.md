# Etapa 583-CZ.3-AH.7.399 — compatibilidade entre o mapa semilinear e o critério homotópico lens

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Questão

As etapas 395–398 analisaram um cone algébrico associado a um mapa semilinear com automorfismo
[
\phi(t)=t^2,
]
e componentes
[
F_0=1,\quad F_1=1+t,\quad F_2=2,\quad
F_3=1+t-t^2-t^3+t^4+t^5-t^6.
]
As identidades de cadeia foram verificadas para os complexos cíclicos escritos nas etapas anteriores, e a etapa 398 deu uma prova de exatidão integral do cone algébrico candidato.

Entretanto, a identificação desse mapa com uma equivalência homotópica geométrica entre (L(7,1)) e (L(7,2)) exige compatibilidade com a ação induzida em (\pi_1) e com o critério de classificação.

## 2. Ação induzida em homologia

A aplicação semilinear usa (t\mapsto t^2). Na componente de grau 1, o coeficiente é (F_1=1+t), cuja augmentação é
[
\varepsilon(F_1)=2.
]
Após passar ao complexo com coeficientes triviais, a componente de grau 1 atua por multiplicação por 2. Na identificação usual de (H_1(L(7,q);\mathbb Z)\cong\mathbb Z/7\mathbb Z), isso sugere multiplicador 2 para o mapa induzido em (H_1).

## 3. Comparação com o critério homotópico

O capítulo 21 registra o critério
[
q q'\equiv\pm m^2\pmod7.
]
Para (q=1) e (q'=2), temos
[
2\equiv 3^2\equiv4^2\pmod7,
]
e não (2^2\equiv2\pmod7). Assim, os multiplicadores que satisfazem a congruência são (m=3,4), enquanto o mapa de cadeias candidato parece induzir multiplicador 2.

Isso produz uma **incompatibilidade aparente** entre a interpretação geométrica pretendida e a ação induzida pelo mapa candidato.

## 4. Cautela lógica

A discrepância não prova, sem fixar todas as convenções, que o mapa algébrico é inválido. É necessário verificar:
- se o multiplicador (m) no critério de classificação coincide com o multiplicador escolhido na identificação dos geradores de (H_1);
- se o parâmetro (q) do complexo celular e o parâmetro da ação geométrica estão na mesma convenção;
- se o mapa semilinear foi definido como mapa de módulos à esquerda ou à direita e se o automorfismo foi aplicado na direção correta;
- se a identificação dos geradores fundamentais nos dois espaços introduz inversão ou outra unidade.

Portanto, não se deve declarar equivalência geométrica nem calcular a torção Whitehead a partir desse mapa antes de resolver a convenção.

## 5. Próxima tarefa

Reconciliar explicitamente a ação geométrica de (C_7) em (S^3\subset\mathbb C^2), a identificação dos geradores de (\pi_1), o critério quadrático de classificação e o mapa de cadeias. Se necessário, reconstruir o mapa com multiplicador compatível (m=3) ou (m=4), recalculando (F_i) e o cone desde o início.

## 6. Estado

- Exatidão do cone algébrico candidato: demonstrada nas convenções formais das etapas 395–398.
- Correspondência do mapa com uma equivalência geométrica entre (L(7,1)) e (L(7,2)): não estabelecida.
- Compatibilidade do multiplicador induzido: discrepância aparente identificada; convenções ainda precisam ser reconciliadas.
- Torção específica em (\operatorname{Wh}(C_7)): permanece em aberto.

Nenhuma CI foi executada. Esta etapa registra uma verificação crítica, não uma homologação geométrica.
