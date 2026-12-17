# Etapa 583-CZ.3-AH.7.346 — compatibilidade dos tipos externos com as fibras completas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** AH.7.335, AH.7.341, AH.7.342, AH.7.344 e AH.7.345.

## 1. Pergunta

A sobreposição externa observada em AH.7.335 é forçada quando exigimos simultaneamente fibra inferior de cardinalidade 2, fibra superior de cardinalidade 9, unicidade universal da parte externa e sete rótulos distintos não vazios?

## 2. Experimento exato

Mantivemos fixos os dez geradores da testemunha AH.7.335, exceto pelas restrições de (B_5) e (B_6) ao resíduo (D=\{7,8,9\}). Preservamos as partes desses dois geradores fora de D. Substituímos as restrições residuais por todos os pares ordenados ((A,B)) que:
[
A\cup B=D,\qquad A\setminus B\ne\varnothing,\quad B\setminus A\ne\varnothing.
]
A AH.7.345 classifica exatamente 12 pares: seis sobrepostos e seis disjuntos do tipo 1+2.

Para cada mutação recalculamos por enumeração dos (2^{10}=1024) subconjuntos:
- fibra inferior de (Y=63);
- fibra superior de (Z=511);
- geradores externos admissíveis;
- todas as coberturas do resíduo por esses admissíveis;
- família de coberturas internas para J fixo;
- vértices essenciais e os sete rótulos.

## 3. Resultado

**As 12 mutações preservam todos os certificados combinatórios examinados.**

Em cada uma:
[
\Phi^{-1}(Y)=\{7,15\},\qquad
\Phi^{-1}(Z)=\{55,56,\ldots,63\}.
]
Os únicos geradores externos admissíveis continuam sendo (B_5,B_6), e a única cobertura externa do resíduo continua sendo ({B_5,B_6}). A família de coberturas internas permanece ({7,8,\ldots,15}), com os mesmos sete vértices essenciais e os mesmos sete rótulos não vazios distintos.

Há seis mutações do tipo sobreposto e seis do tipo partição disjunta 1+2. Portanto, **a sobreposição de (B_5) e (B_6) não é imposta pelas fibras completas, pela unicidade externa nem pela realização dos sete rótulos no modelo de conjuntos**.

## 4. Interpretação e limite

O resultado é uma análise de sensibilidade combinatória sobre um esqueleto fixo. Demonstra que as condições codificadas não distinguem os dois tipos externos. Não demonstra que todas as mutações sejam realizáveis por objetos geométricos ou diagramas de nós: restrições geométricas adicionais podem excluir algumas ou todas as mutações disjuntas.

A próxima investigação deve identificar quais axiomas geométricos/topológicos, ausentes do modelo de cobertura por conjuntos, poderiam acoplar a incidência externa à estrutura interna.

## 5. Verificação

O verificador enumera os 12 pares residuais admissíveis e, para cada um, recalcula as fibras completas, admissibilidade externa, cobertura residual, coberturas internas e rótulos. Quatro testes verificam a exaustividade, os dois tipos e o escopo da conclusão.

## 6. Arquivos

- `scripts/verify_stage583cz3ah7_346_external_type_compatibility.py`
- `scripts/tests/test_stage583cz3ah7_346_external_type_compatibility.py`
- `.github/workflows/verify-stage583cz3ah7-346.yml`

**Estado inicial:** CI pendente.
