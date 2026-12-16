# Etapa 583-BZ — decomposição triangular por deslocamento do sistema global de gauge

**Data:** 16/12/2026  
**Estado:** implementação publicada; homologação CI pendente.

## 1. Pergunta

O sistema global da etapa BY tem 791.676 incógnitas e 1.629.156 equações. A eliminação esparsa direta é grande. Procuramos uma estrutura algébrica que permita resolver o sistema por camadas sem separar artificialmente as variáveis comuns a X e Y.

## 2. Deslocamento da bifiltração

Para células S=(i,j) e T=(i',j'), com T≥S, define-se:
[
d(T,S)=(i'-i,j'-j),qquad |d|_1=(i'-i)+(j'-j).
]
Um bloco de gauge N[U,S] tem deslocamento d_N=d(U,S), não nulo. Um bloco não nulo de X ou Y tem deslocamento d_G não nulo e coordenadas não negativas, pois as ações respeitam os avanços da bifiltração.

Nos termos do comutador:
[
(GN)_{T,S}=sum_U G_{T,U}N_{U,S},qquad
(NG)_{T,S}=sum_U N_{T,U}G_{U,S}.
]
Cada contribuição não nula satisfaz:
[
d_{m out}=d_N+d_G,qquad |d_N|_1<|d_{m out}|_1.
]

## 3. Consequência

Ordenando as equações pelo grau total |d_out|, cada camada de equações depende apenas de variáveis N de graus estritamente menores. A mesma variável N continua compartilhada entre as equações de X e Y; portanto, a decomposição não transforma o problema em testes independentes por bloco.

O script reconstrói as matrizes na base certificada, enumera incidências reais não nulas e verifica a desigualdade estrita de grau em cada uma.

## 4. Limite

A triangularidade por deslocamento não resolve, por si só, a consistência do sistema. A etapa seguinte deve propagar espaços afins de soluções camada a camada, conservando as correlações entre variáveis já escolhidas e as duas ações.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583bz_triangular_gauge_f5.py.
- Workflow: .github/workflows/borromean-stage583bz-triangular-gauge-f5.yml.
- Entrada arquivada SHA-256: 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
