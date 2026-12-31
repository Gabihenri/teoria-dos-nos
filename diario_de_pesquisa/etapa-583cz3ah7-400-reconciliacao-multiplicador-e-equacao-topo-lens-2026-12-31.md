# Etapa 583-CZ.3-AH.7.400 — reconciliação do multiplicador e da equação de grau superior

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Correção da interpretação da etapa 399

A etapa 399 apontou uma incompatibilidade aparente entre o multiplicador 2 sugerido pelo mapa semilinear e os valores 3 ou 4 que satisfazem a congruência do capítulo 21. A comparação confundiu dois papéis distintos: o multiplicador da aplicação induzida em (H_1) e a unidade existencial (m) no critério quadrático de classificação.

No caso em exame, o inverso de 2 módulo 7 é 4, e
[
4^2=16\equiv2\pmod7.
]
Logo, a unidade (m=4) do critério quadrático pode corresponder ao inverso do multiplicador 2 do mapa induzido. A discrepância da etapa 399 não constitui, por si, uma contradição.

## 2. Verificação direta da equação de grau 3

Fixamos a convenção semilinear
[
\phi(t)=t^2,
]
com complexo fonte para (L(7,1)), cujo diferencial superior é (1-t), e complexo alvo para (L(7,2)), cujo diferencial superior é (1-t^4).

As componentes inferiores propostas são
[
F_0=1,\qquad F_1=1+t,\qquad F_2=2.
]
As equações de cadeia nos graus inferiores são
[
(1-t)F_1=\phi(1-t)=1-t^2,
]
e
[
NF_2=F_1N=2N.
]

No grau superior, a equação exigida é
[
(1-t^4)F_3=F_2\,\phi(1-t)=2(1-t^2).
]
O polinômio já registrado,
[
F_3=1+t-t^2-t^3+t^4+t^5-t^6,
]
satisfaz a identidade em (R=\mathbb Z[t]/(t^7-1)). Além disso,
[
\varepsilon(F_3)=1.
]
Portanto, a componente superior tem augmentation unitária, condição necessária para o grau global ser (\pm1) na convenção celular usada.

## 3. Condição geral observada

Para uma aplicação semilinear (t\mapsto t^m), com componente (F_1=1+t+\cdots+t^{m-1}) e (F_2=m), a equação superior entre os modelos considerados assume a forma
[
(1-t^4)F_3=m(1-t^m).
]
A avaliação formal da diferença de coeficientes ao longo do ciclo fornece a congruência necessária
[
4\,\varepsilon(F_3)\equiv m^2\pmod7.
]
Para (m=2), resulta (4\varepsilon(F_3)\equiv4\pmod7), compatível com (\varepsilon(F_3)=1). Isso explica a compatibilidade aritmética do mapa candidato com a condição de grau unitário.

A relação também mostra por que não se deve identificar automaticamente o parâmetro (m) da classificação com o multiplicador induzido na homologia: a convenção do critério e a identificação dos geradores podem envolver a unidade inversa.

## 4. Estado epistemológico corrigido

- A suposta incompatibilidade entre os multiplicadores 2 e 3/4 foi resolvida como confusão de papéis: (2^{-1}\equiv4\pmod7) e (4^2\equiv2\pmod7).
- As três equações de cadeia para o mapa semilinear candidato são compatíveis com (F_0=1,F_1=1+t,F_2=2,F_3) acima.
- A equação superior e a augmentation unitária de (F_3) são verificações algébricas explícitas.
- Isso ainda não substitui a construção de uma aplicação celular geométrica nem uma prova independente de que as convenções de módulos e o mapa induzido em (\pi_1) correspondem à equivalência pretendida.
- A exatidão do cone algébrico candidato permanece como demonstrada nas etapas 395–398; sua identificação com o cone geométrico continua pendente.
- A torção específica em (\operatorname{Wh}(C_7)) permanece em aberto.

## 5. Próximo passo

Derivar o mapa semilinear a partir de uma construção geométrica explícita (ou de uma referência que forneça a aplicação e suas convenções), verificando a ação em (\pi_1), o grau e a compatibilidade das bases celulares. Não repetir a prova de exatidão do cone.
