# Auditoria bibliográfica — Apêndice A de Kawauchi (14/12/2026)

## Descoberta

A referência [10] citada no Teorema 2.2.9 de Cattabriga–Francaviglia é A. Kawauchi, *A Survey of Knot Theory*, Birkhäuser, 1996. Nas notas de Cattabriga–Francaviglia o sobrenome aparece como “Kavanuchi”, erro tipográfico. A identificação foi confirmada pela bibliografia do próprio livro e pelos metadados editoriais da Springer.

Dados conferidos: Akio Kawauchi; *A Survey of Knot Theory*; Birkhäuser Verlag, Basel, Boston, Berlin; 1996; xxi + 420 páginas; ISBN 3-7643-5124-1; DOI 10.1007/978-3-0348-9227-8.

## Conteúdo efetivamente lido

O Apêndice A, pp. 221–223, intitula-se “The equivalence of several notions of link equivalence”. Definições A.1 e A.2 tratam de tipo topológico e tipo combinatório via disk moves. O Teorema A.3 estabelece equivalência entre tipo topológico, tipo, tipo combinatório e isotopia ambiente para enlaces em S³. O Teorema A.4, para enlaces poligonais em posição regular, acrescenta a equivalência com R-isotopia dos diagramas por movimentos I, II e III e isotopia ambiente com suporte compacto.

A prova do Teorema A.3 usa aproximação PL de homeomorfismos (com referências a Bing 1954 e Moise 1952), vizinhanças regulares e decomposição finita em disk moves. A prova do Teorema A.4 triangula os discos dos disk moves em 2-símplices, inclina ligeiramente o plano de projeção e verifica que cada alteração local preserva a R-isotopia do diagrama. A fonte não desenha todos os subcasos: a expressão “easy to check” ainda exige reconstrução visual independente para uma exposição didática completa.

## Correções no repositório

O capítulo fundamentos/03-teorema-reidemeister-prova-PL.md foi reescrito para seguir diretamente Kawauchi, Appendix A, Theorems A.3 e A.4. A abordagem por Δ-moves foi mantida apenas como comparação bibliográfica, não como dependência central da prova. A bibliografia foi ampliada com a referência correta de Kawauchi e seu DOI.

## Conclusão e ressalvas

A referência que faltava foi localizada e seu argumento foi lido. A demonstração PL agora está apoiada em um resultado primário identificado, não apenas em uma remissão não verificada. Ainda não considero concluída a reconstrução autônoma dos casos locais de cada 2-simplexo: faltam figuras e verificação explícita de todas as variantes de sobre/baixo.

Não há alegação de originalidade. Trata-se da exposição de resultados clássicos de Kawauchi.

## Próxima etapa

Produzir diagramas esquemáticos dos movimentos locais induzidos por disk moves triangulados, conferindo as variantes de sobre/baixo. Depois, encerrar a auditoria do teorema e iniciar o estudo formal do número mínimo de cruzamentos.
