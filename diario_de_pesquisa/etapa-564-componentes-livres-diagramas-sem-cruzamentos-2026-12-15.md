# Etapa 564 — componentes circulares livres e diagramas sem cruzamentos — 15/12/2026

## Objetivo

Generalizar a camada de contagem de componentes da Etapa 563 para diagramas que não têm vértices de cruzamento. O ponto lógico é que o conjunto vazio de darts não determina o número de componentes: nó trivial, unlink de duas componentes e enlace vazio têm zero cruzamentos, mas números de componentes diferentes.

## 1. Modelo de dados

Introduzimos registros explícitos de componente:
- `free_circle`: componente circular que não encontra cruzamentos;
- `crossing_cycle`: componente descrita por ciclos orientados do núcleo de cruzamentos.

O registro de componente é separado do mapa 4-valente. Assim, uma coleção de círculos livres pode ter zero darts, zero vértices e zero arestas no núcleo de cruzamentos, mas ainda assim ter uma ou mais componentes.

A matriz de ligação é uma matriz inteira simétrica, com diagonal nula. Para os exemplos sem cruzamentos considerados aqui, todos os termos são zero. Essa matriz é dado orientado adicional; não é derivada do número de componentes.

## 2. Casos-base

**Nó trivial (unknot):**
[
c(D)=0,qquad #pi_0(L)=1,qquad Lambda=(0).
]

**Unlink de duas componentes:**
[
c(D)=0,qquad #pi_0(L)=2,qquad
Lambda=egin{pmatrix}0&0\0&0end{pmatrix}.
]

**Enlace vazio (controle):**
[
c(D)=0,qquad #pi_0(L)=0,qquad Lambda	ext{ é }0\times0.
]

Portanto, a condição “sem cruzamentos” não pode ser usada como sinônimo de nó trivial. O número de componentes é dado explicitamente pelos registros.

## 3. Comparação com o Hopf

O núcleo combinatório da Etapa 563 continua representando o Hopf positivo: dois vértices de cruzamento, quatro arestas, quatro ciclos orientados que se emparelham em duas componentes não orientadas. Sua matriz de ligação, na convenção positiva anterior, é
[
Lambda_H=egin{pmatrix}0&1\1&0end{pmatrix}.
]
Hopf e unlink de duas componentes têm o mesmo número de componentes, mas suas matrizes de ligação diferem. Esse contraste confirma que a contagem de componentes não classifica enlaces.

## 4. Verificações

O script `scripts/link_components_stage564.py` verifica:
1. um círculo livre representa exatamente uma componente;
2. dois círculos livres representam duas componentes;
3. o enlace vazio é distinto dos dois exemplos;
4. matrizes dos diagramas sem cruzamentos são simétricas, diagonais nulas e nulas neste conjunto de exemplos;
5. o núcleo do Hopf mantém quatro ciclos orientados emparelhados em duas componentes;
6. Hopf e unlink têm duas componentes, mas dados de ligação distintos.

O certificado JSON repete os dados declarados e a CI confere os campos centrais. O verificador não tenta deduzir isotopia a partir da matriz de ligação.

## 5. Limites

- A matriz de ligação não é um invariante completo de enlaces.
- O registro `free_circle` resolve a ausência de cruzamentos na camada de componentes, mas ainda não modela a posição relativa de círculos em um diagrama geral.
- O modelo não é parser de imagens e não decide equivalência por movimentos de Reidemeister.
- A identificação dos exemplos como unknot, unlink e Hopf usa as especificações matemáticas e resultados anteriores, não apenas a contagem de componentes.

## Conclusão

A representação agora distingue explicitamente zero cruzamentos de zero componentes. O nó trivial e o unlink são objetos combinatórios diferentes mesmo quando o núcleo 4-valente é vazio. A camada de componentes também acomoda o Hopf já certificado, e mostra por que número de componentes e número de ligação devem ser mantidos como dados separados.

## Próxima etapa

Etapa 565: integrar os registros de componentes com dados de orientação, sinais de cruzamento e ciclos de Gauss assinados, verificando a consistência entre a descrição por tranças do Hopf e sua codificação por meias-arestas.

## Homologação

CI aprovada: execução `49628509915`, job `verify` concluído com `success`. Foram aprovados os casos de uma componente livre, duas componentes livres, enlace vazio e núcleo do Hopf, além da validação do certificado JSON.
