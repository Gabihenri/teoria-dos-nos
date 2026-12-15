# Etapa 354 — Busca ampliada de Van Kampen para a norma do levantamento de A5 — 15/12/2026

## Objetivo

A Etapa 353 produziu o levantamento por comutador `k1=[s5,s3]`, cuja norma torcida tem comprimento reduzido 26 e vetor de expoentes nulo. A busca anterior considerava conjugadores de comprimento até 1. Nesta etapa ampliamos o raio para 2 e esgotamos produtos de até três conjugados de relatores de Schreier.

## Universo enumerado

- 8 relatores de Schreier;
- ambos os sinais de cada relator;
- todos os conjugadores reduzidos de comprimento 0, 1 ou 2 nos nove geradores e inversos;
- 325 conjugadores;
- 5.200 conjugados assinados de relatores;
- 27.040.000 pares ordenados de fatores testados para decomposições em três fatores.

A busca não encontrou expressão da norma como produto de um, dois ou três conjugados dentro desses limites. A enumeração é exaustiva para o universo declarado; não é uma prova de não trivialidade no grupo.

## Consequência

A norma pertence ao núcleo da representação para A5 e tem abelianização nula. A busca ampliada também não a decide no grupo K. O levantamento do cociclo não trivial de A5 permanece aberto. Não inferimos que H1(C3,K) seja trivial nem não trivial.

## Certificação

- Script: `scripts/borromean_stage354_extended_van_kampen_search.py`
- Certificado: `certificados/borromean_stage354_extended_van_kampen_search.json`
- Entradas: apresentações certificadas das Etapas 342 e 353.
- O script executa a enumeração no CI e registra o número exato de fatores e pares testados.

**Classificação:** busca negativa ampliada e finita; problema de palavras não resolvido.
