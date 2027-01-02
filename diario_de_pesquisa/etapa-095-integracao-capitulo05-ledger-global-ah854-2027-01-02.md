# Avanço 095 — integração de trabalho do Capítulo 5 e ledger global AH.854

Data: 02/01/2027  
Escopo: exclusivamente Teoria dos Nós, Volume I e auditoria AH.854.

## Estado de continuidade confirmado

- A CI `53243781345` concluiu com sucesso, incluindo compilação do mestre anterior, testes, provas contextuais e validação de fontes/PDF.
- AH.886 está homologada no escopo restrito do censo de cruzamentos projetados, após CI `53243850860`.
- A tabela do Capítulo 5 foi aprovada visualmente no teste contextual, mas essa aprovação não cobre o capítulo completo.

## Capítulo 5 — integração LaTeX provisória

Criado `latex/volume-I/chapters/ch05-unknot-hopf-link.tex` como conversão inglesa de trabalho do documento técnico. O arquivo inclui as duas tabelas separadas e está incluído em `latex/volume-I/main.tex`. O texto explicita as convenções:

- Jones: `δ=−A²−A⁻²`, `q=A⁻⁴`, `V_L(q)=(−A³)⁻ʷ⟨D⟩`.
- Hopf positivo: `⟨H⟩=−A⁴−A⁻⁴`, portanto `V_H(q)=−q^(1/2)−q^(5/2)`.
- Unlink de duas componentes: `V_U₂(q)=−(q^(1/2)+q^(−1/2))`.
- Alexander multivariável: `Δ_H(x,y)≃1` até unidades e `Δ_U₂=0` na convenção declarada para enlaces separáveis.

O cotejo é com o próprio texto-fonte técnico e com a normalização nele declarada; a revisão bibliográfica e matemática independente não está concluída. Os diagramas esquemáticos continuam excluídos do capítulo até sua própria auditoria.

**Estado:** incluído no mestre como capítulo de trabalho. A compilação do mestre atualizado ainda está pendente; após a CI, auditar visualmente todas as páginas do capítulo integrado e todos os objetos visuais. A aprovação da tabela contextual não é automaticamente transferível.

## AH.854 — ledger global por raiz algébrica

Criado `verificadores/tn_v_008_interstrand_global_event_ledger.py` e workflow diagnóstico isolado `.github/workflows/ah854-global-ledger.yml`.

O ledger agrupa registros locais de pares de segmentos por igualdade exata de raiz algébrica, usando gcd dos polinômios e interseção de intervalos isoladores. Para cada raiz global, imprime pares de segmentos, contatos de extremidade, sinais de orientação e estados de cruzamento nas células adjacentes.

**Não homologar AH.854.** O ledger é diagnóstico e não modifica as asserções de aceitação da auditoria original. A CI específica e a auditoria do log ainda precisam ser concluídas. Os totais 12 contatos e 16 transições permanecem grandezas distintas até a reconciliação evento a evento.

## Publicação

O índice público do Volume I foi atualizado com Avanços 093–095 e com a homologação final da AH.886. A execução Pages `53244274862` foi identificada, mas a publicação ainda não foi confirmada. A abertura direta do site retornou falha de resolução/acesso nesta sessão; a página do Volume I e o Capítulo 30 não podem ser declarados visualmente verificados.

## Limites preservados

- C15 e `Wh(C15)` permanecem em aberto.
- AH.854 permanece NÃO HOMOLOGADA.
- Capítulo 5 permanece sem liberação integral.
- Volume I não submetido a editora.
- PDF/UA e marcação semântica continuam pendentes.
