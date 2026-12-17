# Caderno técnico — movimentos de Reidemeister e dados locais

## 1. Linguagem de diagramas

Um diagrama regular orientado de um enlace é uma projeção genérica de uma união finita de curvas fechadas, equipada em cada ponto duplo com a escolha do ramo superior. Para discutir sinais de cruzamento, fixa-se também a orientação do plano e orientações nas componentes.

Um movimento de Reidemeister é uma substituição dentro de um disco (D\) do plano, mantendo o diagrama idêntico fora de (D\). As extremidades dos arcos que atravessam a fronteira de (D\) permanecem fixas, e os dados de sobre/baixo são os exigidos pela realização espacial local.

## 2. Tipo I — criação ou remoção de uma volta

- Um único arco forma uma pequena alça com um cruzamento.
- A operação inversa remove essa alça.
- Em diagramas orientados, há duas possibilidades de sinal para o cruzamento criado: (+1\) ou (-1\), conforme a convenção de sinal adotada.
- Portanto, o número de cruzamentos muda em uma unidade e o writhe muda em (+1\) ou (-1\).

O movimento é permitido para enlaces não emoldurados. Em um diagrama com framing induzido pela projeção, R1 altera o framing; por isso não é permitido sem ajuste nas teorias de isotopia regular ou de enlaces emoldurados.

## 3. Tipo II — criação ou remoção de um par

- Dois arcos distintos tornam-se tangentes e passam a se cruzar em dois pontos transversais.
- A informação de sobre/baixo é coerente: localmente, um dos arcos passa por cima do outro nos dois cruzamentos.
- No caso orientado, os dois cruzamentos criados têm sinais opostos. Assim, o número de cruzamentos varia em duas unidades, mas a soma dos sinais (writhe) não muda.

A remoção é possível quando os dois cruzamentos formam o par local cancelável. Não basta observar dois cruzamentos quaisquer no diagrama: a configuração dos arcos e a informação de sobre/baixo precisam corresponder ao movimento local.

## 4. Tipo III — passagem de um arco por um cruzamento

- Três arcos participam; cada par se cruza uma vez na região local.
- Um dos arcos passa através do cruzamento formado pelos outros dois.
- Os três cruzamentos permanecem; apenas sua disposição relativa muda.
- Os dados de sobre/baixo acompanham os mesmos três ramos espaciais. Em particular, não se cria nem se elimina cruzamento e os sinais dos três cruzamentos orientados são preservados.

R3 é a relação local que garante que a ordem em que se efetuam cruzamentos de três ramos não altera o enlace espacial.

## 5. Tabela de controle

| Movimento | Arcos envolvidos | Variação de cruzamentos | Variação do writhe orientado |
|---|---:|---:|---:|
| R1 | 1 | ±1 | ±1 |
| R2 | 2 | ±2 | 0 |
| R3 | 3 | 0 | 0 |

A tabela assume a convenção usual de writhe em diagramas orientados. O sinal absoluto de cada cruzamento depende da convenção de orientação do plano; as relações de variação acima não dependem da escolha global entre as duas convenções.

## 6. Consequências para invariantes

- O número de cruzamentos de um diagrama não é invariante sob R1–R3.
- O writhe não é invariante de enlaces não emoldurados, pois R1 o altera.
- O writhe é preservado por R2 e R3, mas isso não basta para torná-lo um invariante de enlaces.
- Um candidato a invariante diagramático deve ser testado sob todos os movimentos permitidos, incluindo R1 no caso não emoldurado.

## 7. Lista de verificação para diagramas futuros

Para cada desenho de R1, R2 e R3:
1. marcar o disco local e manter as extremidades fixas;
2. identificar cada ramo e sua orientação;
3. registrar qual ramo está por cima em cada cruzamento;
4. conferir os sinais antes e depois, se o diagrama for orientado;
5. descrever a isotopia espacial dentro de uma bola que realiza o movimento.

## 8. Escopo e estatuto

Este documento fixa convenções e consequências elementares para a etapa de construção de diagramas. Não é uma prova independente do teorema de Reidemeister. A suficiência dos três movimentos para equivalência de enlaces permanece apoiada no teorema clássico e no esboço de genericidade registrado em `reidemeister-theorem-proof-framework.md`.
