# Etapa 583-CZ.3-AH.7.378 — auditoria exaustiva de colapsabilidade em tamanho pequeno

**Data:** 18/12/2026  
**Branch:** `research/ah7-378-exhaustive-collapse-audit`.

## Pergunta

A triangulação de discos e bandas de AH.7.375 colapsa relativamente à espinha escolhida para todos os sistemas ribbon conexos de pequeno tamanho?

## Método

Enumerar todos os pareamentos \\(\\alpha\\) sem pontos fixos sobre (2E) dardos e todas as permutações \\(\\sigma\\) dos dardos, interpretar os ciclos de \\(\\sigma\\) como rotações nos vértices e reter apenas os sistemas cujo grafo subjacente é conexo.

Para cada sistema conexo com (1\le E\le3):
1. construir a triangulação de discos e bandas;
2. executar o algoritmo de colapso relativo AH.7.376;
3. reproduzir o certificado de cada par elementar;
4. conferir o posto de ciclo (E-V+1);
5. guardar qualquer contraexemplo reproduzível.

## Por que esta etapa importa

Os casos disco, anel, bouquet e theta eram exemplos escolhidos. A enumeração remove a escolha manual dentro do limite de três arestas e verifica todas as rotações rotuladas que satisfazem as hipóteses do modelo.

## Limites

Mesmo que todos os casos passem, a enumeração finita não prova a afirmação para (E>3). O resultado será evidência computacional e poderá orientar um lema indutivo; não substitui a demonstração geral.

**Estado:** implementação submetida; CI pendente.

## Atualização de auditoria e literatura — 18/12/2026

A etapa principal de enumeração foi executada com sucesso no job `50189843343`: o passo que roda o verificador terminou com conclusão `success`. O job completo ainda não foi homologado, pois a instalação externa de pytest ficou pendente. Para eliminar dependência de rede, os testes foram convertidos para a biblioteca padrão `unittest` e o workflow foi alterado para executar `python -m unittest`. A nova execução precisa ser confirmada antes de marcar a CI como aprovada.

A auditoria bibliográfica em `bibliografia/vizinancas-regulares-e-colapsos-simpliciais.md` localizou a teoria clássica de vizinhanças regulares e colapsos (Whitehead; Hudson; Stallings; Rourke–Sanderson). Ela sustenta que vizinhanças regulares derivadas admitem colapso ao subcomplexo, mas **não** autoriza transferir essa conclusão automaticamente para qualquer triangulação artesanal de discos e bandas. O elo que falta é provar que a triangulação AH.7.375 é uma vizinhança regular PL da espinha escolhida, ou exibir diretamente uma sequência universal de colapsos para esse modelo.

**Status:** passo principal da enumeração aprovado; testes unitários e CI integral aguardam nova execução; prova geral permanece aberta.
