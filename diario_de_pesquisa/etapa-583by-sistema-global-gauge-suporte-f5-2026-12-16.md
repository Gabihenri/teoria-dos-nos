# Etapa 583-BY — sistema global acoplado de gauge: auditoria de suporte sobre F5

**Data:** 16/12/2026  
**Estado:** implementação publicada; aguardando CI.

## 1. Formulação

A etapa substitui os testes locais por uma única família de incógnitas. Para cada par de células S≤U, S≠U, permite-se um bloco N[U,S] arbitrário. Assim, U=I+N é estritamente crescente na ordem parcial da bifiltração e nilpotente.

Para G=X,Y, a linearização é:
[
G'=G+GN-NG.
]
Impõem-se simultaneamente todas as entradas dos blocos proibidos de G' iguais a zero, inclusive as posições atualmente nulas. A mesma entrada de N aparece em todas as equações em que sua contribuição ocorre; não são introduzidas cópias locais independentes.

## 2. Escala do sistema

O programa reconstrói a base vetorial de dimensão 1.579 e as matrizes exatas X,Y a partir da entrada arquivada. Em seguida, enumera todos os blocos estritamente crescentes admissíveis de N e todos os blocos comparáveis proibidos de X e Y.

Esta primeira execução é uma auditoria de suporte do sistema global: conta incógnitas escalares, equações escalares, linhas que recebem algum coeficiente e linhas sem coeficientes. Também verifica se alguma linha sem coeficientes tem termo independente não nulo, o que provaria imediatamente a inconsistência.

## 3. Limite lógico

Se existir uma linha sem coeficientes cujo termo independente seja não nulo, o sistema global é inconsistente para toda mudança de base na família definida. Se não existir, isso não prova consistência: ainda é necessário calcular o posto e a compatibilidade do sistema esparso acoplado completo. Esta etapa não confunde ausência de obstrução trivial com existência de solução.

## 4. Reprodutibilidade

- Script: scripts/borromean_stage583by_global_gauge_support_f5.py.
- Workflow: .github/workflows/borromean-stage583by-global-gauge-support-f5.yml.
- Entrada arquivada SHA-256: 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
