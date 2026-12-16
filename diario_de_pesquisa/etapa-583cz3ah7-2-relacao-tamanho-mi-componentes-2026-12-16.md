# Etapa 583-CZ.3-AH.7.2 — relação entre tamanho dos componentes e MI local

**Data:** 16/12/2026  
**Estado:** análise exploratória reproduzida diretamente sobre o artefato AH.7.1 homologado; automação leve preparada, CI de saída ainda pendente.

## Pergunta

A heterogeneidade identificada em AH.7.1 está concentrada nos componentes maiores? A MI local cresce de modo monotônico com o total C8, e os componentes mais volumosos são também os que mais contribuem para a MI global?

## Fonte e integridade

- Fonte: artefato `17008002286`, produzido pela CI AH.7.1 `49803451685`.
- Digest SHA-256 do ZIP: `7705abdcc527449d5b06ad519b60eab23e5a7fefb349c08fb7059f0fcd842775`.
- SHA-256 do JSON de censo: `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`.
- As 35.294 matrizes locais foram reconstruídas; todos os totais locais/4 e a soma exata das 60 células foram conferidos antes dos cálculos.

## Resultados descritivos

- 20.909 componentes têm C8 positivo; 14.385 têm C8 nulo.
- Apenas 284 dos 20.909 componentes não vazios têm MI local positiva (1,3583%). Os outros 20.625 têm MI local zero na precisão do cálculo.
- Todos os 284 casos de MI positiva estão no quartil superior de C8. Os três quartis inferiores não contêm casos de MI local positiva.
- Pearson entre `log10(C8_total)` e MI local: `0.6219478332`. Spearman entre C8_total e MI local: `0.2024145711`. A diferença entre as duas correlações é coerente com a distribuição muito empatada em zero e com a influência dos valores extremos.
- O maior componente contém 19.156.096.300 ciclos (12,1676% do total), com MI local `0.0005048740` bits. A maior MI local é `0.0005224035` bits, em componente distinto, com 7.514.389.521 ciclos.
- Concentração C8: top-1 = 12,1676%; top-4 = 40,6047%; top-10 = 43,6481%; top-100 = 88,9307%.
- Sensibilidade da MI global: baseline `0.0001248228637` bits; após retirar top-1 `0.0001027013345`; top-4 `0.00007523857809`; top-10 `0.00007777275050` bits. Remover os dez maiores não reduz a MI mais do que remover os quatro maiores: a influência dos componentes não é aditiva nem monotônica.

## Interpretação provisória

A MI global quase nula esconde uma heterogeneidade espacial/por componente muito acentuada. A associação local positiva é rara e aparece apenas na faixa de componentes de maior C8; porém, o maior componente não é o que apresenta a maior MI local. A correlação de Pearson é sensível à cauda de tamanho e aos extremos, enquanto Spearman é mais moderada. Isso impede resumir o fenômeno por uma única relação linear tamanho–associação.

A queda da MI global ao remover os maiores componentes confirma sensibilidade à composição do censo, mas a diferença entre top-4 e top-10 sugere que componentes adicionais podem alterar a associação remanescente em sentidos distintos. Não chamar isso de cancelamento algébrico sem decompor explicitamente os termos da MI e demonstrar o mecanismo.

## Implementação reprodutível

- `scripts/analyze_stage583cz3ah7_2_component_size_dependence.py`: valida as matrizes locais, reconcilia os 60 totais globais, calcula MI local, correlações descritivas com ranks médios para empates, quartis de tamanho e concentração top-k.
- `scripts/tests/test_stage583cz3ah7_2_component_size_dependence.py`: controles sintéticos de empates, correlação, quartis e falha de reconciliação.
- `.github/workflows/verify-stage583cz3ah7-2.yml`: workflow leve que baixa o artefato AH.7.1 fixado pelo run `49803451685`, sem repetir o censo integral.
- Commits: script `c77406594e96e658c9ed39928b606bcf0da67f18`; testes `ad0e64184c22745e13e99f2bbbcc28a9cea8510c`; workflow `d44fd338b5e56cfb10aa64310797c27684bdafde`; correção da ordem de criação do diretório `4655c36321c1839b1db19c160ca345e952ef3717`; nota de escopo `fed544c1f1879dc77683581c252def085bb7355d`; pinagem explícita do artefato `98e4fefde6cedb7b9ff9998a8e6ec1cc7f2db012`.
- Primeira execução do workflow leve: [run 49901967980](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49901967980), testes sintéticos e download do artefato aprovados; a etapa analítica falhou apenas ao gravar o relatório porque o diretório `artifacts/` ainda não havia sido criado. O workflow foi corrigido para criar o diretório antes da execução. Não registrar AH.7.2 como CI homologada até uma execução posterior publicar e validar o artefato de saída.

## Próximas verificações

1. Confirmar execução bem-sucedida do workflow leve e comparar seu JSON com os valores desta análise independente.
2. Investigar a distribuição das 284 MI locais positivas, especialmente os quatro maiores componentes e os componentes com maior MI.
3. Separar contribuição de cada componente para as 60 células e decompor a variação da MI global sob remoção de grupos, sem supor aditividade da informação mútua.
4. Manter a interpretação limitada à matriz rotulada; componentes não são IID e não há reivindicação de invariância topológica.


## Homologação reprodutível AH.7.2

- A execução inicial `49901967980` falhou por ordem de criação do diretório de saída; a causa foi operacional e os quatro testes sintéticos e o download do insumo passaram.
- Após a correção, três execuções consecutivas concluíram com sucesso: [49901985578](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49901985578), [49902040959](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49902040959) e [49902075640](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49902075640).
- Artefato de referência: `17045589138`, digest SHA-256 do ZIP `6c5e86d947fe058d003458cfb9dddd866fe7ed1eb92ec3d9740f99dfd9c11268`.
- SHA-256 do JSON interno: `a9d16bc32328846fa2128ffc22e99a829e5199b019254aeb54402f3ba343cccc`; checksum interno conferido localmente e igual ao manifesto `.sha256`.
- O JSON homologado reproduz os 35.294 componentes, os 20.909 componentes com C8 positivo, os 284 com MI positiva, Pearson `0.6219478332323387`, Spearman `0.20241457105118296`, quartis de tamanho, quatro maiores componentes, quatro maiores MI locais e concentração top-k.
- Os resultados coincidem com a análise independente registrada acima. A AH.7.2 fica homologada como análise descritiva computacional; não há inferência IID, teste de hipótese ou alegação de invariância topológica.
