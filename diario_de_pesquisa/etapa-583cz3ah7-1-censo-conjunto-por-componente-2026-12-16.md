# Etapa 583-CZ.3-AH.7.1 — censo conjunto estratificado por componente

**Data:** 16/12/2026  
**Estado:** homologada; censo integral, reconciliação e análise por componente aprovados em duas execuções independentes.

## Motivação

A análise AH.7 encontrou informação mútua global muito pequena, mas o censo AH.6 mostrou concentração extrema de C8 em poucos componentes. O artefato AH.6 contém a distribuição de C8 total por componente e as dez maiores contribuições, porém não contém as matrizes conjuntas palavra D8 × holonomia 30×2 por componente. Sem essa resolução, não se pode distinguir associação uniformemente fraca de heterogeneidade ou cancelamento entre componentes.

## Objetivo

Reexecutar o mesmo censo AH.6, sem alterar a definição de ciclo, as palavras D8, a classificação quadrática ou os totais, preservando também a tabela conjunta 30×2 separadamente em cada um dos 35.294 componentes.

## Representação proposta

- Uma entrada por componente, identificada pela raiz canônica já usada no censo AG.
- Matriz densa 30×2 de inteiros não negativos por componente, serializada em strings decimais para preservar exatidão em qualquer leitor JSON.
- Componentes sem ciclos C8 devem permanecer presentes com matriz nula; não omitir zeros estruturais.
- Campo de versão e descrição da ordem das 30 classes D8; as duas colunas permanecem na ordem {1,4}, {2,3}.
- Manter também a matriz global 30×2 e os totais por componente já existentes.
- A soma, célula a célula, das 35.294 matrizes por componente deve reproduzir exatamente a matriz global AH.6.
- Se o tamanho do artefato for excessivo, pode-se adotar codificação esparsa de pares (índice da classe D8, contagem {1,4}, contagem {2,3}), desde que zeros sejam interpretados sem ambiguidade e a reconstrução seja exata.

## Verificações obrigatórias

1. Reproduzir os 35.294 componentes e os 747.421.394 joins candidatos.
2. Preservar os totais AG: 629.743.355.272 decomposições e 157.435.838.818 ciclos C8.
3. Verificar divisibilidade por quatro célula a célula em cada componente antes da normalização, se a implementação acumular decomposições brutas por componente.
4. Reconciliar todas as 60 células globais pela soma das matrizes locais.
5. Reconciliar, em cada componente, a soma das 60 células com o total C8 daquele componente já certificado em AH.6.
6. Reconciliar as duas marginais globais de holonomia e as 30 marginais D8.
7. Reexecutar os oráculos diretos em até 64 joins pequenos elegíveis, comparando as 60 células.
8. Confirmar hashes da entrada CC, da proveniência pré-soma, das equações esparsas e do JSON final.
9. Testar a análise AH.7 no artefato novo e exigir que as matrizes locais somem exatamente à matriz global.

## Análise autorizada após homologação

- Distribuição da informação mútua entre componentes não vazios, com mínimo, mediana, média, máximo e quantis.
- Leave-one-component-out da informação mútua global para cada componente não vazio.
- Leave-top-k-out para os maiores componentes, com k explicitamente declarado.
- Comparação entre informação mútua agregada e distribuição das informações mútuas locais.
- Decomposição por componente das contribuições para cada uma das 60 células e para a diferença global entre as classes de holonomia.
- Análise de sensibilidade removendo os maiores componentes, sem tratar componentes como amostra IID.

## Critério de homologação

Nenhuma conclusão por componente será aceita se a soma das matrizes locais não reproduzir, bit a bit, a matriz global AH.6, se algum total local divergir do C8 previamente certificado, ou se qualquer controle direto falhar. Falha de memória/tempo deve gerar resultado inconclusivo e diagnóstico operacional, não redução silenciosa do escopo.

## Limites interpretativos

As matrizes locais pertencem à matriz rotulada e à apresentação fixada. A análise poderá descrever heterogeneidade da associação palavra–holonomia dentro deste censo finito; não demonstrará invariância topológica, causalidade ou propriedade intrínseca do enlace de Borromeu. Não usar testes IID sobre ciclos ou componentes sem um modelo probabilístico justificado.

**Autoria:** Leandro Sabino dos Santos.

## Implementação computacional preparada

- O produtor AH.6 foi estendido para acumular, durante a passagem de cada componente, a matriz local 30×2 de decomposições conjuntas palavra–holonomia.
- A serialização é esparsa: cada componente registra a raiz canônica, o total C8 local e apenas as células não nulas como pares `[índice_linear, contagem_decimal]`, com índice (2w+h).
- As contagens por célula são **decomposições brutas**, não ciclos normalizados por célula. Isso é deliberado: a divisibilidade por quatro é exigida para o total bruto do componente, enquanto a divisibilidade de cada célula só foi certificada globalmente. Não se presume divisibilidade local célula a célula.
- O total bruto de cada componente é conferido contra seu C8 já calculado no mesmo laço; a soma das matrizes locais é re-agregada e comparada célula a célula com a matriz global bruta 30×2.
- O pós-processador reconstrói matrizes densas locais, verifica raízes únicas, índices esparsos sem duplicação, contagens positivas, divisibilidade do total local por quatro, C8 local e reconciliação exata das 60 células.
- A análise usa as contagens brutas tanto nas matrizes locais quanto na matriz global (quatro vezes a matriz global de ciclos). A informação mútua é invariante a essa escala comum.
- Métricas implementadas: distribuição de MI entre componentes não vazios (mínimo, quantis 10/25/50/75/90, média e máximo), leave-one-component-out global e leave-top-1/4/10-out.
- Testes sintéticos acrescentados para matriz esparsa, componente nulo, divergência de total e sensibilidade top-k.

## Execução e estado de validação

- Commit do acumulador C++: `510b85553259f56d7f07f0117d88571df89bab18`.
- Commit do analisador: `352d363fb6c90951add902d9b14fc368cdb0fd4f`.
- Commit dos testes: `3cf37e101d95ecb3691c2e5a28f1de01628e1548`.
- Workflow de censo disparado: [49802996949](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49802996949). Compilação C++ concluída com sucesso; execução integral ainda em andamento no momento deste registro.
- A homologação AH.7.1 depende da execução completa, reconciliação dos 35.294 registros e análise reproduzível. Nenhuma métrica por componente é antecipada neste ponto.

## Reexecução dedicada da AH.7.1

- Workflow dedicado: [execução 49803159604](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49803159604), commit de código `a621b7e62ec62ac0d1323b125bc8524b9547bfcf`.
- Controles sintéticos: aprovados.
- Restauração do arquivo CC e conferência SHA-256: aprovadas.
- Reconstrução da proveniência pré-soma: aprovada.
- Download e verificação do arquivo de equações esparsas canônicas: aprovados.
- Compilação do executável AH.7.1: aprovada.
- No último estado consultado, a etapa de execução integral do censo estava em andamento; análise e upload dos artefatos ainda pendentes.
- A execução 49802996949 é uma execução separada do workflow global AH.6, ainda em andamento na última consulta. Não confundir com a execução dedicada AH.7.1.
- A atualização posterior do workflow para incluir disparo por push em alterações do próprio arquivo está no commit `523dcb14735fc2f50b579388cb44a783cddb295d`; a execução dedicada já iniciada permanece rastreada pelo SHA de código acima.

**Status científico:** preparação e controles aprovados; censo por componente ainda não homologado. Não há valores de MI por componente autorizados até a conclusão do censo, reconciliação integral e análise.


## Resultado homologado — censo AH.7.1

- Execução principal: [CI 49803451685](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49803451685), conclusão `success`, commit `523dcb14735fc2f50b579388cb44a783cddb295d`.
- Reprodução independente: [CI 49803159604](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49803159604), conclusão `success`, commit `a621b7e62ec62ac0d1323b125bc8524b9547bfcf`.
- Artefato principal: ID `17008002286`, `borromean-stage583cz3ah7-1-component-joint-census`; digest SHA-256 do ZIP `7705abdcc527449d5b06ad519b60eab23e5a7fefb349c08fb7059f0fcd842775`.
- SHA-256 do JSON do censo: `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`; SHA-256 do JSON de análise: `22d71aef6e105b75d13848d341c7a57ea244fd922b7f76a8f30e83d9583c2157`.
- As duas execuções reproduziram exatamente as 35.294 matrizes locais esparsas, a matriz global e o relatório analítico. O tempo de execução variou, como esperado, mas os dados matemáticos e as métricas coincidiram.
- Os 35.294 componentes foram serializados; 20.909 têm C8 positivo e 14.385 têm matriz conjunta nula.
- A soma das matrizes locais reproduz exatamente as 60 células da matriz global bruta. Em todos os componentes, a soma bruta dividida por quatro coincide com o C8_total registrado. As marginais globais e os controles AH.6 também permanecem reconciliados.
- Informação mútua global reproduzida: `0.00012482286371589464` bits; normalizada pela menor entropia: `0.00033132959901837527`.
- MI local nos 20.909 componentes não vazios: mediana 0; média `1.4888980244562696e-6` bits; máximo `0.0005224034528936988` bits. A MI local é estritamente positiva em apenas 284 componentes (1,3583%); os outros 20.625 têm MI numericamente zero.

## Leitura descritiva adicional da heterogeneidade

Uma leitura independente das matrizes do artefato principal, sem inferência probabilística, encontrou:

- Todos os 284 componentes com MI local positiva estão no quartil superior de tamanho C8; os três quartis inferiores não têm MI local positiva.
- Correlação de Pearson entre `log10(C8_total)` e MI local: `0.6219478332`; correlação de Spearman entre C8_total e MI local: `0.2024145711`. São estatísticas descritivas sobre componentes dependentes, com muitos empates em MI zero; não se reportam p-valores nem se interpreta correlação como causalidade.
- O maior componente tem 19.156.096.300 ciclos (12,1676% do total) e MI local `0.0005048740` bits. O maior valor de MI local, `0.0005224035` bits, ocorre em outro componente, com 7.514.389.521 ciclos. Portanto, maior volume e maior associação local não são a mesma ordenação.
- Os quatro maiores componentes concentram 40,6047% dos ciclos; os dez maiores, 43,6481%; os cem maiores, 88,9307%.
- Retirar o maior componente reduz a MI global para `0.0001027013345` bits (queda de 17,72%). Retirar os quatro maiores reduz para `0.00007523857809` (queda de 39,72%); retirar os dez maiores resulta em `0.00007777275050` (queda de 37,69%). A não monotonicidade entre top-4 e top-10 confirma que a influência não se resume a uma simples concentração aditiva.

## Interpretação e limites

O resultado mais forte é a heterogeneidade: a MI global pequena não representa uma MI local uniformemente pequena. A maior parte dos componentes não vazios tem MI local exatamente zero na precisão calculada; uma minoria de componentes grandes concentra os desvios locais. Ainda assim, a agregação de todas as matrizes produz MI global muito pequena. Isso é compatível com compensação e diluição na mistura, mas não prova um mecanismo de cancelamento específico.

As correlações e os quartis são descrições da matriz rotulada fixada. Componentes não são tratados como amostra IID; não se atribuem significâncias estatísticas. Nada aqui estabelece invariância topológica, causalidade ou propriedade intrínseca do enlace de Borromeu.
