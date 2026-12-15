# Etapa 377 — Busca ampliada por identidades de fecho normal — 15/12/2026

## Pergunta

Aumentar a busca da Etapa 376 para verificar se os relatores das duas apresentações pertencem mutuamente aos fechos normais gerados pela outra apresentação, sob a identificação direta m_i=x_i.

## Método

O script `scripts/borromean_stage377_expanded_normal_closure_search.py` implementa busca exata no grupo livre por meet-in-the-middle. Para cada lado, forma todos os conjugados dos relatores e de seus inversos por palavras livremente reduzidas de comprimento até 2. Depois enumera produtos de até dois fatores e procura uma decomposição do alvo como (produto de até dois fatores) vezes (um fator adicional).

Parâmetros:
- 3 geradores;
- 37 conjugadores reduzidos possíveis (comprimento 0, 1 ou 2);
- 3 relatores e seus inversos;
- 222 conjugados elementares distintos potenciais;
- até 3 conjugados por identidade;
- igualdade exata após redução livre;
- rotações cíclicas do alvo permitidas, pois equivalem a conjugação global.

O algoritmo é finito e reprodutível. A decomposição meet-in-the-middle evita a enumeração ingênua de todos os triplos em cada comparação.

## Relação com a Etapa 376

A Etapa 376 encontrou uma identidade positiva para R3, mas não fechou as inclusões. Esta etapa amplia simultaneamente o comprimento dos conjugadores e o número de fatores, sem usar transformações de Nielsen/Andrews–Curtis ainda.

## Interpretação

- Se todos os relatores de ambos os lados forem certificados, as duas inclusões e a igualdade dos fechos normais seguem sob a identificação direta.
- Se algum alvo não tiver testemunho, o resultado é apenas ausência de testemunho dentro dos limites pesquisados; não prova não pertinência nem desigualdade.
- Mesmo a igualdade de fechos normais não encerra a comparação periférica: ainda será necessário transportar a ação C3 e comparar meridianos e longitudes com a marcação geométrica original.

## Verificação

A CI própria executa o script e verifica o tamanho exato do espaço de conjugadores e dos conjugados elementares. O resultado integral e os testemunhos serão registrados no certificado da etapa após a execução.

## Próximo passo

Se as inclusões permanecerem abertas, passar a buscas de transformações de Nielsen/Andrews–Curtis com certificados de palavras, e depois às classes externas da ação C3 e aos dados periféricos. Não se alegará originalidade ou prioridade.
