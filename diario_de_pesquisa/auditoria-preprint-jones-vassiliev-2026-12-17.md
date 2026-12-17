# Diário — descoberta bibliográfica e nova prioridade na conjectura de Jones

**Data:** 17/12/2026  
**Projeto:** Teoria dos Nós

Durante a busca por nós com Jones trivial, foi localizado o preprint de Avishy Carmi e Eliahu Cohen, “On trivial Jones--Vassiliev polynomials”, arXiv:2606.22410, submetido em 21/06/2026.

O resumo anuncia uma prova de que todo nó não trivial possui algum coeficiente Jones–Vassiliev não nulo em ordem limitada por três vezes o número de cruzamentos, o que implicaria que o polinômio de Jones detecta o nó trivial.

Este anúncio é potencialmente decisivo para o nosso roteiro. Porém, **não homologamos a prova**: o documento está tratado como preprint, e a leitura integral de 54 páginas de texto principal e 7 páginas de lemas auxiliares ainda precisa ser realizada. O resumo e páginas de indexação não bastam para certificar um teorema.

## Consequência para a agenda

Suspender a busca especulativa por nós não triviais com Jones igual a 1. A próxima etapa é auditoria matemática linha a linha da expansão Jones–Vassiliev, da *clasping twist machine*, dos lemas de propagação e do argumento topológico de suavizações.

## Distinções preservadas

- Nós clássicos em (S^3): questão de detecção do unknot.
- Links com múltiplas componentes: há exemplos de falha de detecção do unlink.
- Nós virtuais: há exemplos com Jones trivial; não são contraexemplos no problema clássico.
- Família de Landvoy: Alexander trivial, Jones não trivial; não é contraexemplo.

## Fontes consultadas

- Carmi–Cohen, arXiv:2606.22410 (2026).
- Dasbach–Hougardy (1997), limite inferior de 18 cruzamentos para eventual contraexemplo.
- Bigelow (2002), abordagem via tranças de quatro fios.
- Korzun–Lanina–Sleptsov (2025/2026), estudo de tranças fechadas de quatro fios.

Estado: descoberta bibliográfica registrada; prova ainda não auditada.


## 17/12/2026 — Segunda verificação independente: certificado de bracket de G2

Implementado um verificador exato dos três códigos PD de sete cruzamentos fornecidos pela auditoria externa. O código percorre os 128 estados de suavização, sem bibliotecas externas.

Resultados:
- PD inicial: span 20;
- endpoint alegado com clasps fixos: span 4;
- endpoint efetivamente desenhado na figura, segundo a transcrição auditada: span 20 e bracket igual a (A^6) vezes o inicial.

CI `50135355763`: sucesso, enumeração dos 128 estados e quatro testes unitários aprovados.

**Interpretação:** se os três códigos PD foram transcritos fielmente das figuras do preprint, o endpoint alegado em G2 não pode ser obtido por isotopia relativa à fronteira, pois o span do bracket difere. A figura final transcrita parece corresponder a outra transformação, que altera os quatro clasp crossings; seu bracket é compatível com fator monomial.

**Limite:** nossa reprodução independente começa nos códigos PD já transcritos. Ainda não fizemos leitura independente dos portos nas figuras do PDF. A conclusão geométrica fica condicional a essa entrada. Não é contraexemplo à conjectura de Jones nem prova de que o teorema principal seja falso.

Próximo passo: obter as figuras originais em resolução suficiente e conferir cada porto, ordem cíclica, cruzamento e orientação diretamente. Até isso ser feito, registrar G2 como falha condicional fortemente sustentada, não como refutação final.
