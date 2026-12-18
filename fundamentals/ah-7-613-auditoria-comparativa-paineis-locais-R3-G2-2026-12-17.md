# AH.7.613 — auditoria visual comparativa dos painéis locais R3 de G2

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, HTML oficial, §5.6, prova de (G2), imagens 174–176.

## 1. Verificação da nomenclatura

A abertura direta dos três links numerados no HTML confirma os nomes:
- imagem 174: `exceptional_1.png`;
- imagem 175: `exceptional_2.png`;
- imagem 176: `exceptional_3.png`.

Assim, a ressalva da resposta conversacional imediatamente anterior — de que os nomes ainda não estavam comprovados — fica corrigida. Os nomes são confirmados pela URL de destino dos links oficiais. A sequência textual e gráfica é R3 entre os dois primeiros painéis e R1 entre o segundo e o terceiro.

## 2. Observação comparativa dos dois estados R3

### Painel 1 — exceptional_1.png

O círculo verde destaca uma região local. São visíveis quatro ramos identificados pelos algarismos 1, 2, 3 e 4, além de dois ramos da strand aproximadamente vertical, um superior e outro inferior. A leitura visual sugere seis interseções de ramos com a circunferência verde, que funcionam como seis candidatos a portos de um disco local.

A figura contém traços manuscritos e setas. Não é seguro inferir apenas pela espessura do traço qual ramo está por cima em cada cruzamento.

### Painel 2 — exceptional_2.png

O segundo painel mantém os quatro rótulos 1–4 e a strand vertical com dois ramos. A disposição local muda, como esperado de uma representação após R3. A correspondência nominal dos quatro ramos é sugerida pelos rótulos repetidos; a correspondência dos dois extremos da strand vertical é sugerida pela continuidade/orientação, mas ainda não foi formalizada como bijeção de portos.

### Painel 3 — exceptional_3.png

O terceiro desenho mostra a configuração após a remoção por R1. Ele é relevante para a sequência R3→R1, mas não deve ser usado como estado posterior imediato do R3: esse papel pertence ao painel 2.

## 3. Tabela de transcrição candidata

| Identificador candidato | Painel 1 | Painel 2 | Confiança |
|---|---|---|---|
| ramo 1 | rótulo 1, região inferior esquerda | rótulo 1, região inferior esquerda | alta para identidade do rótulo |
| ramo 2 | rótulo 2, região esquerda | rótulo 2, região esquerda | alta para identidade do rótulo |
| ramo 3 | rótulo 3, região superior direita | rótulo 3, região superior direita | alta para identidade do rótulo |
| ramo 4 | rótulo 4, região direita/inferior | rótulo 4, região direita/inferior | alta para identidade do rótulo |
| ramo vertical superior | entrada superior | entrada superior | sugestiva |
| ramo vertical inferior | entrada inferior | entrada inferior | sugestiva |

A confiança indicada é somente sobre a leitura visual dos rótulos e posições gerais; não certifica que a correspondência seja a bijeção topológica exigida pelo movimento relativo à fronteira.

## 4. O que ainda falta para um certificado de R3

A imagem sustenta uma configuração candidata de seis ramos/portos, mas o certificado formal exige mais:
1. especificar a fronteira do disco e os seis pontos de corte;
2. registrar a ordem cíclica dos portos em ambos os estados;
3. provar a bijeção entre portos antes/depois, preservando orientação;
4. decompor os três strands e identificar os três cruzamentos por pares;
5. registrar over/under de cada crossing antes e depois;
6. calcular os sinais com uma convenção explícita;
7. certificar que não há outros arcos ou crossings no disco.

O círculo verde é uma indicação visual da região de interesse. Não é, por si só, uma definição topológica suficiente de disco nem uma prova de que a fronteira corta exatamente os seis ramos em pontos especificados.

## 5. Resultado

**Confirmado:** os três nomes de arquivo, a sequência local R3→R1, os quatro rótulos repetidos 1–4 e a presença visual de dois ramos verticais adicionais nos dois painéis R3.

**Candidato, ainda não certificado:** correspondência dos seis ramos e interpretação dos seis encontros com o círculo verde como portos.

**Não demonstrado:** ordem cíclica formal, incidência dos três strands, over/under, sinais e ausência de arcos adicionais.

Portanto, a evidência visual local é mais rica do que uma leitura apenas textual, mas não basta para homologar G2. A conclusão permanece: G2 não homologada e não refutada.

## 6. Próxima etapa

A próxima etapa deve construir uma transcrição geométrica candidata com coordenadas normalizadas aproximadas dos seis pontos de corte em cada imagem, sem confundir coordenadas de pixels com dados topológicos. Em seguida, testar se alguma bijeção de portos e identificação de strands satisfaz simultaneamente a estrutura combinatória de R3 e a preservação da fronteira. Toda ambiguidade deve permanecer explicitamente marcada.
