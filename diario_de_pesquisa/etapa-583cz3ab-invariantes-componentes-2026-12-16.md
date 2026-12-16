# Etapa 583-CZ.3-AB — censo independente de invariantes dos componentes

**Data:** 16/12/2026  
**Estado:** CI aprovada e certificado auditado independentemente.  
**Escopo:** grafo bipartido de incidência rotulado pelos coeficientes em \(\mathbb F_5\), reconstruído do sistema esparso auditado 583-CC.

## Objetivo

Produzir um censo independente dos invariantes locais de todos os componentes não triviais, sem usar os representantes DSU como identificadores canônicos. O representante é mantido apenas como chave técnica para agregar os vértices durante a reconstrução.

## Método

O programa C++ reconstrói as componentes por união de incidências linha-coluna e agrega, em cada componente:
- quantidade de vértices-linha e vértices-coluna;
- número de arestas;
- histogramas de graus dos dois lados bipartidos;
- histograma dos rótulos de aresta \(1,2,3,4\in\mathbb F_5^*\).

A execução valida o número de linhas de entrada, o total de coeficientes não nulos e a soma de arestas agregadas antes de emitir JSON.

## Resultado do certificado

- Run CI: **49766437176**, conclusão `success`.
- Job: **153313951981**, conclusão `success`.
- Commit verificado: `41dc4aacbe46140b0058336a4c8349f6534fc21a`.
- Artefato: `16981704053`, `borromean-stage583czab-component-invariants`.
- SHA-256 do ZIP informado pelo GitHub: `70445d47a3f909c015da1c3443b0f217ecce103adca24a4701bebaa63ff9256b`.
- Componentes não triviais reconstruídos: **40.709**.
- Arestas totais: **2.984.225**.
- Soma das arestas por componente: **2.984.225**.
- Soma dos vértices-linha ativos: **1.026.774**.
- Soma dos vértices-coluna ativos: **787.326**.

A leitura independente do JSON extraído confirmou o estado `passed`, 40.709 registros, os totais de arestas e a consistência das somas.

## Classes de assinaturas

A assinatura composta por:
\[
(\#R,\#C,\#E, H_R,H_C,H_{F_5})
\]
produziu **26 assinaturas distintas** nos 40.709 componentes.

Contagens recalculadas independentemente:
- histogramas de grau do lado-coluna: **26** assinaturas distintas;
- histogramas de grau do lado-linha: **25** assinaturas distintas;
- histogramas simples de rótulos de aresta: **25** assinaturas distintas;
- assinatura composta completa: **26** assinaturas distintas.

As multiplicidades das 26 assinaturas coincidem com a distribuição registrada na Etapa 583-CV: quatro classes singleton, oito classes de multiplicidade 35 e as demais multiplicidades 45, 1.365, 1.505 (duas), 2.485 (três), 2.870 (duas), 3.010, 3.735, 5.235 e 5.415 (duas). A soma é exatamente **40.709**.

## Reconciliação com a Etapa AA e com as etapas CU/CV

O total 40.709 conta todos os componentes não triviais do grafo. A contagem de **35.294** usada na análise C8 (Etapas Z e AA) é o subconjunto de componentes que possuem caminhos de comprimento três relevantes para aquela contagem. A diferença é **5.415** componentes fora desse escopo; portanto, os denominadores não devem ser confundidos.

Esta etapa reproduz independentemente os 26 perfis e suas multiplicidades já estudados em 583-CV. A classificação por isomorfismo exato rotulado foi estabelecida anteriormente em 583-CU, por refinamento 1-WL e VF2 com preservação dos lados bipartidos e rótulos de aresta. O presente censo não substitui as testemunhas VF2; ele oferece uma verificação independente e mais compacta dos invariantes e multiplicidades.

## Limites

O campo `root` no JSON é um representante DSU dependente da ordem de união, não um identificador canônico nem um invariante. As assinaturas de graus e coeficientes são invariantes necessários sob isomorfismos rotulados que preservam os lados, mas não classificam grafos arbitrários em geral. A conclusão permanece restrita aos grafos bipartidos de incidência desta matriz sobre \(\mathbb F_5\). Não se deduz equivalência de matrizes sob mudanças gerais de base, equivalência geométrica, nem invariante topológico do enlace de Borromeu.

## Arquivos

- Código: `scripts/borromean_stage583czab_component_invariants.cpp`
- Workflow: `.github/workflows/verify-stage583czab.yml`
- Certificado: artefato CI `16981704053`.
