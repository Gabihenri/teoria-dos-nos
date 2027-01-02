# Auditoria editorial e bibliográfica — Capítulo 35

Data: 02/01/2027.

## Verificação do plano e da fonte

A matriz `docs/livro-volume-I/chapter-map-pt.md` reserva o Capítulo 35 para “Quadrados de Milnor e Mayer–Vietoris em K-teoria”. A inspeção da árvore `docs/pesquisa/` não encontrou documento numerado 35 com esse tema. O arquivo `fundamentos/35-lei-de-comparacao-transversal-e-twist.md` tem outro assunto e não foi usado como fonte. O Capítulo 28 e `docs/pesquisa/28-quadrado-milnor-c7.md` já contêm a construção específica do quadrado de (mathbb Z[C_7]), usados somente como exemplo interno.

## Auditoria matemática

- A definição do produto fibrado foi explicitada.
- A hipótese de sobrejetividade de pelo menos um dos mapas para o anel do canto inferior direito foi incluída como condição do quadrado de Milnor.
- A sequência de graus baixos foi enunciada como teorema estrutural externo de Milnor; a consequência de injetividade e imagem-núcleo quando (K_2(D)=0) foi demonstrada no texto.
- A aplicação ao quadrado (C_7) usa a propriedade cartesiana e a sobrejetividade já demonstradas no Capítulo 28.
- (K_2(mathbb F_7)=0) foi atribuído ao resultado de Quillen para corpos finitos; (K_1(mathbb F_7)=mathbb F_7^	imescong C_6) e (K_1(mathbb Z)cong{pm1}) foram explicitados.
- (K_1(O)) foi mantido sem substituição por (O^	imes), pois (SK_1(O)) exige justificativa própria.

## Auditoria bibliográfica

Metadados confirmados:
1. John Milnor, *Introduction to Algebraic K-Theory*, Annals of Mathematics Studies 72, Princeton University Press, 1971.
2. Daniel Quillen, “Higher algebraic K-theory: I”, *Algebraic K-Theory I: Higher K-Theories*, Lecture Notes in Mathematics 341, Springer, 1973, pp. 85–147, DOI 10.1007/BFb0067053.

Fontes de confirmação: catálogo Princeton University Press e registros bibliográficos de JSTOR/bibliotecas para Milnor; Springer e registros bibliográficos para Quillen. Não foram inventados números de teorema ou páginas específicas para as afirmações. A correspondência exata entre cada formulação do capítulo e páginas da edição impressa continua recomendada para revisão externa.

## Classificação

- **Demonstrado no capítulo:** consequência formal da exatidão; aplicação ao quadrado C7 condicionada aos resultados do Capítulo 28.
- **Teoremas externos:** sequência de Milnor para quadrados de Milnor; anulação de (K_2) de corpos finitos por Quillen.
- **Verificação computacional:** nenhuma nova certificação alegada.
- **Em aberto:** (SK_1(O)), identificação global de (K_1(O)) com unidades, índice de Bass em (Wh(C_7)), coordenadas de torção específicas e colagem original C15/(Wh(C_{15})).

## Arquivos e estado

Criados:
- `docs/pesquisa/35-quadrados-de-milnor-mayer-vietoris-k-teoria.md`
- `latex/volume-I/chapters/ch35-milnor-squares-mayer-vietoris.tex`

Adicionadas as entradas BibTeX de Milnor e Quillen. O capítulo foi incluído no mestre e as páginas públicas de índice/matriz foram atualizadas. O estado é **TRABALHO EDITORIAL**, sem aprovação de compilação, inspeção visual ou submissão.
