# AH.7.844 — síntese reproduzível dos certificados de eventos do TN-V-008

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; Volume I, Capítulo 34; candidata PL TN-V-008.  
**Estado inicial:** verificador e workflow criados; homologação condicionada à CI.

## 1. Motivação

As etapas AH.835–843 produziram certificados complementares: isolamento de raízes, classificação de amostras racionais em células, teste de interseção de segmentos finitos e busca de colinearidade persistente. A AH.844 não substitui esses algoritmos. Ela executa novamente três verificadores centrais e confere a consistência de seus invariantes publicados.

## 2. Testes reunidos

1. **AH.841 — eventos algébricos:** exige 214 registros de raízes e a classificação sem interseção finita.
2. **AH.836 — células racionais:** exige 217 amostras, todas com um cruzamento próprio por par e nenhuma célula reportada como falha.
3. **AH.843 — colinearidade persistente:** exige zero pares persistentes e zero pares submetidos à análise por projeção.

O script executa os verificadores componentes como processos independentes, falhando se algum deles retornar código diferente de zero ou se faltar um dos invariantes esperados.

## 3. Interpretação e limites

Um resultado positivo estabelece consistência reprodutível entre essas três rotinas na versão atual dos arquivos. Não cria uma prova independente de exaustividade da lista de eventos; não substitui a classificação exata nos instantes algébricos; não prova uma isotopia planar relativa à fronteira.

A ordem de alturas A>B>C continua sendo uma obrigação separada do levantamento espacial. A atribuição de níveis constantes aos fios só seria suficiente depois de demonstrada uma família planar sem interseções proibidas e compatível com a fronteira.

## 4. Verificação

Verificador: `verificadores/tn_v_008_event_synthesis_audit.py`.  
Workflow: `.github/workflows/tn-v-008-event-synthesis.yml`.

**Homologação:** somente após CI concluída com `success`. Até lá, AH.844 permanece pendente.


## Resultado homologado da CI — 01/01/2027

Workflow AH.844, run `53193746538`: **success**. A execução recompilou e reexecutou os três verificadores componentes. O log confirmou 214 registros de eventos sem interseção finita, 217 células racionais com um cruzamento próprio por par e zero pares persistentemente colineares. A síntese passou como auditoria de consistência. Não acrescenta prova independente de exaustividade, não classifica novamente os instantes algébricos e não certifica isotopia planar ou ambiente.
