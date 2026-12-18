# AH.7.619 — inspeção da evidência primária para o R2 residual em G2

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, HTML oficial, §5.6, (G2), especialmente linhas 2160–2200.

## 1. Objetivo e método

Retomar a pendência AH.7.618: verificar se a fonte primária permite identificar os dois arcos, os dois crossings, o bigon e as posições correspondentes na sombra residual para a inserção R2.

Foi reaberto o HTML oficial da versão v1 e inspecionada diretamente a imagem `omega_4.png`, correspondente ao estado global após as duas remoções R1 na sequência L=3. A fonte textual e as imagens locais de R3 foram mantidas separadas da leitura do estágio R2.

## 2. O que a fonte afirma explicitamente

Na descrição geral de G2:
- os dois crossings extremos (z_L,z_R) são distintos para (L\geq3);
- em cada extremo, R3 seguido de R1 remove um crossing;
- o diagrama resultante é isotópico ao residual de comprimento (L-2), relativamente a (\partial\Delta_s);
- em seguida, os autores inserem um par R2 cancelável de sinais ((s,-s)) dentro do disco do twist residual;
- a palavra final, após reindexação, tem (L-1) sinais (s) e um sinal (-s).

Para (L=3), a prancha global é rotulada como duas aplicações R3, duas R1 e uma R2, com estado inicial (Z=(s,s,s)) e final (Z=(-s,s,s)). A fonte, portanto, afirma a existência da inserção R2 e identifica sua consequência combinatória.

## 3. Observação direta de `omega_4.png`

A imagem oficial `omega_4.png` mostra o estado global intermediário após as duas remoções R1. É possível observar:
- dois fios principais orientados atravessando a composição;
- regiões extremas assinaladas por círculos verdes;
- o trecho residual central entre essas regiões.

A imagem é útil para localizar o contexto do twist residual, mas não é uma transcrição combinatória. Os círculos verdes pertencem às operações extremas já discutidas; não definem automaticamente o disco de suporte da inserção R2.

A transição textual/diagramática seguinte é rotulada R2, mas os dados acessíveis nesta inspeção não permitem extrair com confiança:
- IDs dos dois arcos envolvidos;
- IDs dos dois crossings antes/depois da inserção;
- sequência de incidência e adjacência nos dois arcos;
- contorno do bigon e prova de interior vazio;
- over/under nos dois crossings;
- sinais recalculados a partir das orientações;
- quatro pontos de fronteira fixados;
- correspondência dos crossings a duas coordenadas nomeadas da sombra fixa.

Não se converteu o desenho em PD ou grafo planar porque isso exigiria escolhas não determinadas pela evidência observada.

## 4. Resultado da auditoria

| Questão | Resultado |
|---|---|
| A fonte afirma inserção de par R2? | Sim, explicitamente |
| Sinais do par declarados pelos autores? | Sim: ((s,-s)) |
| Localização geral no twist residual? | Sim |
| Dois arcos identificados independentemente? | unknown |
| Dois crossings transcritos independentemente? | unknown |
| Bigon vazio verificado? | unknown |
| Over/under recalculado? | unknown |
| Sinais recalculados independentemente? | unknown |
| Fronteira do disco R2 formalizada? | unknown |
| Correspondência com duas coordenadas da sombra fixa? | unknown |

A notação geral do artigo define uma sombra como grafo planar 4-valente e o cubo como (Q(S)=\{\pm1\}^{\operatorname{cross}(S)}). Portanto, identificar um estado do cubo exige uma correspondência com crossings da mesma sombra, não apenas uma contagem de sinais. Essa distinção reforça a necessidade de mapear as duas posições da inserção ao conjunto fixo de coordenadas.

## 5. Consequência lógica

A fonte primária fornece uma **afirmação matemática explícita** de que a operação é um R2 cancelável. Nossa inspeção independente confirma que essa é a operação pretendida e que a contabilidade (L-2\mapsto L) é consistente.

Mas a inspeção não reconstrói o certificado geométrico. Assim, não podemos promover os campos do template a valores conhecidos. Em particular, sinais opostos declarados não substituem a verificação de bigon, over/under e identidade dos dois arcos.

A exigência de que os dois crossings correspondam a coordenadas da sombra residual fixa é ainda mais forte: a descrição por palavra de sinais, sozinha, não fornece os IDs das coordenadas nem a prova de que todos os outros crossings da sombra permanecem fixos.

## 6. Veredito

**Confirmado:** a fonte afirma expressamente a inserção de um par R2 cancelável ((s,-s)) no disco do twist residual; para (L=3), a sequência global termina no estado rotulado ((-s,s,s)).

**Não confirmado independentemente:** a realização planar local do bigon e a identificação dos dois crossings com coordenadas específicas da sombra residual fixa.

**Classificação:** G2 permanece coerente no nível textual e de contagem, mas não homologada por reconstrução geométrica independente. Também não foi refutada.

## 7. Próximo passo

A próxima etapa deve concentrar-se na relação entre o residual `Z` como conjunto fixo de coordenadas da sombra e a operação R2: procurar na definição do twist e na convenção de emparelhamento R2 do artigo se a inserção pode ser descrita por um padrão de emparelhamento já fixado, sem depender de uma leitura pixel a pixel. Qualquer inferência sobre G2 deve continuar separada de um lema abstrato sobre twists anti-paralelos.
