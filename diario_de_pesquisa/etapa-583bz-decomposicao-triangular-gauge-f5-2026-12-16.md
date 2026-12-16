# Etapa 583-BZ — decomposição triangular por deslocamento do sistema global de gauge

**Data:** 16/12/2026  
**Estado:** homologada pela CI específica.

## 1. Estrutura algébrica

Para células S=(i,j) e T=(i',j'), define-se d(T,S)=(i'-i,j'-j), com grau |d|₁=(i'-i)+(j'-j). Cada bloco admissível N[U,S] tem deslocamento não nulo. Cada bloco não nulo de X ou Y também tem deslocamento não nulo e coordenadas não negativas, pela propriedade de suporte da bifiltração.

Nos termos do comutador:
[
(GN)_{T,S}=sum_U G_{T,U}N_{U,S},qquad
(NG)_{T,S}=sum_U N_{T,U}G_{U,S}.
]
Cada contribuição não nula satisfaz:
[
d_{m out}=d_N+d_G,qquad |d_N|_1<|d_{m out}|_1.
]

## 2. Contagens certificadas

- Base: dimensão 1.579, distribuída em 25 células.
- Variáveis globais de gauge: **791.676**.
- Blocos de saída proibidos: 205 para X e 205 para Y.
- Equações escalares: 814.303 para X e 814.853 para Y.
- Incidências reais entre blocos de operadores e blocos de gauge: **711** (340 para X e 371 para Y).
- Verificações de deslocamentos distintos: 411.

## 3. Consequência

Ordenando as equações pelo grau total |d_out|, cada camada depende somente de variáveis N de graus estritamente menores. A mesma variável N permanece compartilhada entre X e Y. Isso fornece uma ordem triangular para a matriz global de coeficientes, e não uma separação artificial em problemas independentes.

## 4. Limite

A triangularidade por deslocamento não resolve a consistência do sistema nem determina seu posto. A etapa seguinte deverá propagar espaços afins de soluções camada a camada, mantendo as correlações entre as variáveis compartilhadas pelas duas ações.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583bz_triangular_gauge_f5.py.
- Workflow: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49708004744 — aprovado.
- Artefato: ID 16958466257; SHA-256 6feb1035acbaa4fab4a951ae1fae304ef1ca3f50c13105a2295fe8299203dba3.
- Entrada arquivada SHA-256: 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
