# AH.7.625 — auditoria do primeiro R3 na extremidade esquerda de G2

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, §5.6 (G2), HTML oficial, imagens `exceptional_1.png`, `exceptional_2.png`, `exceptional_3.png`.

## 1. Escopo restrito

Esta etapa audita apenas o primeiro movimento R3, na extremidade esquerda. Não tenta certificar o R1 subsequente, o R3 direito nem o R2 residual.

A fonte afirma que o crossing extremo (z_L) desliza através da seed strand por um R3; em seguida, um R1 remove o crossing resultante. O movimento com sinais invertidos é declarado para (s=-). A sequência gráfica local liga os painéis 174 e 175 por R3, e os painéis 175 e 176 por R1.

## 2. Evidência visual diretamente observável

### 2.1 Painel inicial — exceptional_1.png

- Há um círculo verde indicando a região local de interesse.
- São visíveis os rótulos 1, 2, 3 e 4 junto a quatro ramos curvos.
- Há uma strand aproximadamente vertical, com trechos desenhados acima e abaixo da região central.
- Setas indicam orientações em alguns trechos.
- O desenho é manuscrito; os encontros de tinta não codificam de forma inequívoca a convenção over/under.

### 2.2 Painel após R3 — exceptional_2.png

- Os rótulos 1–4 reaparecem.
- A strand aproximadamente vertical continua representada.
- A disposição dos ramos muda em relação ao painel inicial, de acordo com a intenção de ilustrar um movimento local.
- Não há uma lista de crossings, identificadores persistentes, tabela de incidência ou indicação formal de quais traços passam por cima.

### 2.3 Painel após R1 — exceptional_3.png

Este painel representa o estado após a remoção R1. É registrado apenas como confirmação da sequência ilustrada R3→R1; não é usado para inferir dados ausentes do R3.

## 3. Teste dos requisitos formais de R3

Um certificado independente do R3 exige três strands identificadas (A,B,C), com um crossing entre cada par (AB,AC,BC), dentro de um disco com seis portos. Deve também preservar a identificação dos portos, a ordem cíclica, as orientações e os dados over/under, sem crossings adicionais no disco.

| Dado exigido | Resultado da inspeção |
|---|---|
| Três strands identificadas de ponta a ponta | unknown |
| Crossing AB identificado | unknown |
| Crossing AC identificado | unknown |
| Crossing BC identificado | unknown |
| Incidência dos ramos em cada crossing | unknown |
| Ordem cíclica dos seis portos | unknown |
| Bijeção dos portos antes/depois | unknown |
| Orientação de cada strand nos portos | parcialmente sugerida pelas setas; não certificada |
| Relação over/under nos três crossings | unknown |
| Sinais orientados dos crossings | unknown |
| Ausência de crossings adicionais no disco | unknown |
| Fronteira exata do disco e exterior fixo | unknown |

Os rótulos 1–4 permitem reconhecer alguns ramos desenhados, mas não substituem a identificação formal das três strands nem determinam a incidência dos crossings. Os dois trechos verticais são candidatos a partes de uma mesma strand, mas a correspondência topológica entre eles e os portos não está formalizada.

## 4. Por que não é possível preencher um certificado

O problema não é apenas a resolução da imagem. A representação não estabelece uma convenção inequívoca de cruzamento em todos os encontros: não há pontes, interrupções sistemáticas ou notação equivalente que permita determinar o ramo superior em cada crossing.

Além disso, o círculo verde é uma marcação visual da região de interesse, não uma especificação topológica de um disco cuja fronteira corta exatamente seis ramos em pontos identificados.

Portanto, não é legítimo inferir uma rotação cíclica, inventar três pares de strands ou atribuir sinais com base apenas no desenho.

## 5. Resultado

**Confirmado pela fonte:** a operação pretendida é um R3 esquerdo que desliza (z_L) através da seed strand, seguida de R1; o artigo afirma que o movimento é relativo à fronteira de (Delta_s).

**Confirmado visualmente:** os painéis inicial e final do R3 são distintos, contêm os rótulos repetidos 1–4 e mostram os ramos orientados esquematicamente.

**Não certificado independentemente:** o grafo local de três crossings, a correspondência dos seis portos, a ordem cíclica, os dados over/under, os sinais e a fronteira fixa.

**Veredito:** o primeiro R3 de G2 está descrito e ilustrado na fonte, mas a figura disponível não permite uma transcrição independente suficiente para o verificador. Não há refutação do movimento; há uma lacuna de certificação.

## 6. Consequência para os artefatos computacionais

Nenhum certificado R3 foi criado ou submetido aos verificadores. Os campos sem evidência permanecem desconhecidos. A fixture sintética de R3 desenvolvida em AH.7.601–AH.7.603 continua sendo apenas uma demonstração de que um R3 pode ser codificado e verificado quando os dados são fornecidos; ela não pode ser usada como substituta da figura G2.

## 7. Próximo passo

Investigar se o HTML/PDF ou os arquivos-fonte do artigo oferecem uma versão vetorial, TeX ou material suplementar com codificação mais explícita do primeiro R3. Se não houver representação mais rica, preparar um pedido técnico conciso aos autores solicitando a lista dos seis portos, a incidência dos três crossings, os dados over/under e a fronteira do disco local.
