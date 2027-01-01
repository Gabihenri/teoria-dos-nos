# AH.7.865 — extensão das reparametrizações PL aos arcos completos

**Data:** 01/01/2027  
**Estado:** verificador e CI adicionados; resultado pendente.

A AH.863 identificou reparametrizações PL crescentes nos extremos marcados e nos dois cruzamentos de cada fio. A AH.865 estende cada aplicação a todos os vértices da poligonal transportada ao disco-modelo comum.

Em cada painel e para cada fio, a aplicação é definida por interpolação afim por partes entre os nós exatos já certificados na AH.863. Os vértices internos recebem imagens na reta correspondente da forma normal do Capítulo 33. A rotina exige estrita monotonicidade dos nós-fonte e alvo, preservação dos extremos e correspondência exata dos dois eventos rotulados.

Se aprovada, a etapa fornece uma homeomorfia PL individual de cada arco compacto para o arco normal-form correspondente, para cada estado Before/After. A continuidade, linearidade por partes e monotonicidade estrita garantem a bijeção individual.

**Limite:** são seis aplicações individuais, não a restrição de um único homeomorfismo do disco. A AH.861 continua a impedir uma equivalência planar que preserve simultaneamente a identidade dos fios e dos cruzamentos. Não se afirma uma conjugação ambiente nem uma isotopia nova.

Verificador: `verificadores/tn_v_008_full_arc_strandwise_extension.py`. Workflow: `.github/workflows/tn-v-008-full-arc-strandwise-extension.yml`.


## Resultado da CI — 01/01/2027

CI AH.865 `53198455288`: **success**. Foram estendidas as seis reparametrizações aos vértices de todas as poligonais transportadas: 76 vértices no total. Em cada fio/painel, a aplicação é PL, leva os extremos a (-1/2) e (1/2), é estritamente crescente e mantém exatamente os parâmetros dos dois cruzamentos rotulados.

O certificado estabelece seis homeomorfismos PL individuais de intervalos/arcos para os arcos correspondentes da forma normal. Não fornece um mapa comum do disco nem uma conjugação ambiente. Essa distinção é necessária diante da obstrução planar da AH.861.
