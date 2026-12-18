# AH.7.618 — especificação formal do par R2 no diagrama residual G2

**Data:** 17/12/2026  
**Escopo:** formalizar as condições necessárias para auditar a inserção do par R2 após a redução (L\mapsto L-2), sem preencher dados geométricos não observados.

## 1. Critério local de Reidemeister II

Considere um disco (D\subset\mathbb R^2) cuja fronteira encontra o diagrama em quatro pontos, e dois arcos imersos (\alpha,\beta\) no interior. Uma inserção/remoção R2 exige, no mínimo:

1. **Dois arcos identificados:** ambos os crossings envolvem o mesmo par de arcos/strands (\alpha,\beta).
2. **Dois crossings transversais distintos:** (p,q\in\operatorname{int}(D)), sem tangência ou triplo crossing.
3. **Adjacência:** (p,q) são consecutivos ao longo de cada um dos dois arcos dentro do disco; não há outro crossing entre eles em qualquer arco.
4. **Bigon vazio:** os subarcos de (\alpha\) e (\beta\) entre (p) e (q) formam uma curva de Jordan simples, cujo interior não contém outros arcos, crossings ou componentes.
5. **Informação over/under coerente:** o mesmo arco permanece por cima nos dois crossings (equivalentemente, o outro permanece por baixo) na apresentação usual do movimento R2.
6. **Sinais orientados opostos:** para arcos orientados e uma convenção fixa de sinal, (\operatorname{sgn}(p)=-\operatorname{sgn}(q)).
7. **Fronteira fixa:** a isotopia local mantém fixos os quatro pontos de entrada/saída em (\partial D), e o diagrama exterior a (D) não muda.

Essas condições são uma especificação de auditoria, não uma afirmação de que a figura G2 já as satisfaz.

## 2. Requisito adicional para o cubo de variação

A equivalência por R2 no plano não basta para identificar o resultado com um vértice específico do cubo (Q_Z). É preciso também:
- identificar os dois crossings inseridos com duas posições distintas da sombra residual fixa;
- mostrar que os demais crossings e a ordem dos segmentos da sombra permanecem inalterados;
- registrar a correspondência entre as posições da sombra e os crossings (p,q);
- demonstrar que a isotopia local se estende por identidade ao exterior do disco de plantio.

Sem essa identificação, conclui-se no máximo que dois diagramas são relacionados por uma operação R2 local, não que o segundo seja o vértice (Z_s^{ne}) reivindicado no argumento.

## 3. Aplicação ao caso G2

O texto da fonte afirma que um par R2 cancelável de sinais ((s,-s)) é inserido no disco do twist residual. Isso confirma a intenção da construção e a contabilidade (L-2+2=L).

Entretanto, a evidência reunida até AH.7.617 não determina:
- quais são os dois arcos (\alpha,\beta);
- quais crossings são (p,q);
- se os dois crossings são consecutivos em ambos os arcos;
- qual arco passa por cima nos dois crossings;
- o bigon e seu interior vazio;
- os quatro pontos fixos de fronteira;
- quais duas posições da sombra residual são ocupadas.

Logo, não é possível preencher os dados geométricos do par R2 sem inventar informação.

## 4. Template fail-closed

Foi criado `fundamentals/g2-residual-r2-transcription-template.json`. O arquivo separa:
- identificação dos dois strands;
- dados dos dois crossings e sinais;
- ordem dos crossings em cada strand;
- bigon e condição de interior vazio;
- preservação da fronteira e do exterior;
- identificação com posições da sombra residual;
- evidência da correspondência entre figura e grafo.

Todos os campos geométricos não observados permanecem `null`. O template é um instrumento de coleta, não um certificado e ainda não foi submetido a um verificador.

## 5. Conclusão

O critério de R2 foi formalizado de modo a separar três níveis:
1. **R2 diagramático:** dois crossings do mesmo par de arcos, bigon vazio, over/under coerente e sinais opostos;
2. **isotopia relativa à fronteira:** quatro pontos de fronteira e exterior preservados;
3. **identificação no cubo:** os dois crossings correspondem a duas posições específicas da sombra residual fixa.

A afirmação textual dos autores cobre a intenção de um par cancelável, mas não fornece, na transcrição independente disponível, os dados para verificar os níveis 1–3.

**Veredito:** a inserção R2 em G2 é combinatoriamente coerente na contagem de sinais, mas não foi independentemente certificada geometricamente nem identificada com coordenadas específicas do cubo. G2 permanece não homologada e não refutada.

## 6. Próxima etapa

Auditar a descrição e as figuras do disco residual no artigo, buscando uma identificação visual inequívoca dos dois arcos e das duas posições da sombra. Se a fonte não fornecer esses dados, manter o template bloqueado e incorporar as perguntas correspondentes ao pedido técnico aos autores.
