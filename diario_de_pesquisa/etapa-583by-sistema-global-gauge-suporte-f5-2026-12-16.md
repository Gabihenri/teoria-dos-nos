# Etapa 583-BY — sistema global acoplado de gauge: auditoria de suporte sobre F5

**Data:** 16/12/2026  
**Estado:** homologada quanto à auditoria de suporte; o posto global permanece em aberto.

## 1. Formulação

Permitem-se todos os blocos estritamente crescentes N[U,S], com U≥S coordenada a coordenada e U≠S. Não há restrição aos arcos de cobertura imediata. Como a ordem parcial é finita, N é nilpotente e U=I+N é invertível.

Para G=X,Y, a linearização é:
[
G'=G+GN-NG.
]
Impõem-se simultaneamente todas as entradas dos blocos comparáveis proibidos de G' iguais a zero, inclusive posições atualmente nulas. Uma única matriz N é compartilhada por todas as equações de ambos os operadores.

## 2. Dimensão do sistema global

- Células do graduado: 25; dimensão total: 1.579.
- Pares estritamente comparáveis de células, que parametrizam os blocos de N: 200.
- Incógnitas escalares de N: **791.676**.
- Equações escalares proibidas para X: **814.303**.
- Equações escalares proibidas para Y: **814.853**.
- Total de equações escalares: **1.629.156**.

## 3. Auditoria de suporte

| Operador | Linhas com algum coeficiente | Linhas sem coeficientes | Termos independentes não nulos |
|---|---:|---:|---:|
| X | 513.348 | 300.955 | 310 |
| Y | 513.426 | 301.427 | 741 |
| **Total** | **1.026.774** | **602.382** | **1.051** |

Nenhuma das 1.051 entradas não nulas do termo independente cai em uma linha sem coeficientes. Portanto, não há uma obstrução imediata do tipo “0 = c≠0” para a família completa de gauges estritamente crescentes.

## 4. Interpretação e limite

A obstrução encontrada na etapa BX para gauges de cobertura imediata não se estende automaticamente à família mais ampla. A auditoria BY confirma que, ao permitir todos os blocos estritamente crescentes de N, cada termo independente não nulo recebe pelo menos algum coeficiente potencial.

Isso **não** prova que o sistema global seja consistente. Ainda falta calcular o posto exato da matriz esparsa acoplada e comparar com o posto da matriz aumentada. O sistema tem 1.629.156 equações e 791.676 incógnitas; a auditoria de suporte, por si só, não resolve as dependências lineares entre elas.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583by_global_gauge_support_f5.py.
- Workflow: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49707537884 — aprovado.
- Artefato: ID 16958192700; SHA-256 ef3554d99d62855f8c5498076f3f380d28bde7847647dd979cc1d453f9fb3373.
- Entrada arquivada SHA-256: 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
