# AH.7.894 — relatório da run 27 (2027-01-02)

## Execução e integridade

- Workflow run: `53310094461`, run 27; job `165095074937`; conclusão: success.
- Commit testado: `dc7fc72f0debded852221c82cd13755bb33abe9b`.
- A implementação adiciona cache de conversão para `Poly(QQ)`, cache de isolamento exato por polinômio/precisão e memoização de determinantes de orientação.
- O teste `CACHE_EQUIVALENCE` passou: relatório do candidato legado zero idêntico com cache ligado/desligado, 810 eventos e 108 falhas.
- Nenhuma redução do conjunto de pares ou relaxamento do critério de incidência foi introduzido.

## Desempenho medido

O perfil de run 26 registrou 39,144 s para o candidato conhecido; a instrumentação e as fases de classificação/sinal eram dominantes. Na run 27, a mesma família de candidatos mostra tempos menores em vários casos, mas as execuções completas não são um benchmark controlado por diferenças de cache aquecido, ordem e carga.

No controle normal dirigido:
- run 26: 9,779 s;
- run 27: 7,885 s;
- diferença observada: 1,894 s (aprox. 19,4% menor na run 27).
Esta é uma comparação observacional de uma execução por versão, não uma estimativa estatística nem prova de ganho generalizável.

## Controle normal dirigido — classificação exata

`DIRECTED normal-D scale=1`:
- tempo: 7,885 s;
- polinômios auditados: 2.252;
- sem raízes isoladas: 1.487;
- eventos benignos: 705;
- eventos totais: 815;
- falhas rejeitantes: 110.

Decomposição das 110 rejeições:
- contato vértice–interior de segmento: 64;
- contato segmento–segmento: 26;
- degeneração de arestas consecutivas: 20.

Os 705 alinhamentos de retas suporte fora dos segmentos são eventos benignos e não entram na contagem de rejeições.

Primeiro evento rejeitante:
- par: B/C;
- segmentos: [4,6];
- determinante: 2;
- intervalo isolador racional: [6689/1863525, 6909/1924816];
- sinais dos quatro determinantes: (-1,-1,0,1);
- pontos certificados no interior estrito de AB: C e D;
- classificação: `vertex-interior-segment-contact`.

## Busca ampliada

A run 27 executou candidatos de graus 1, 2 e 3, modos independente e esparso, com escalas variadas, além dos controles legados. Todos os candidatos reportados permaneceram reprovados; o evento recorrente de primeira rejeição é contato B/C, segmentos [4,6], determinante 2. Não houve candidato aprovado.

A run termina com um relatório completo de eventos para o controle normal dirigido. O log inclui também classificações de degenerações consecutivas, contatos vértice–interior e segmento–segmento. Não se interpreta o resultado como inexistência de um caminho admissível, nem como minimalidade.

## Estado epistemológico

- **Verificado computacionalmente:** equivalência cache ligado/desligado no candidato legado zero; classificação exata dos eventos enumerados pelo verificador; decomposição do controle normal dirigido.
- **Reprovado nesta busca limitada:** os candidatos e escalas efetivamente testados.
- **Em aberto:** existência de controle racional admissível fora da família testada; construção geométrica global pretendida; homologação AH.854.
- `Wh(C15)` permanece em aberto e não é resolvido por este experimento.
