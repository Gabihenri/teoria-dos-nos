# Auditoria editorial do Capítulo 30 — Volume I

**Data:** 01/01/2027  
**Base examinada:** `docs/pesquisa/30-colagem-integral-fronteira-c15.md`, branch `main`, antes da atualização editorial desta auditoria.  
**Estado:** diagnóstico estrutural; não é revisão matemática independente nem validação de \\(\\mathrm{Wh}(C15)\\).

## 1. Inventário verificável

- O arquivo contém aproximadamente 4.500 linhas e 295 kB.
- A numeração editorial vai de 30.1 a 30.335, com duas subdivisões alfabéticas (30.301.a/b e 30.302.a/b). A seção 30.336 é uma nota de reconciliação de estado, não uma etapa AH nem um novo resultado matemático.
- O conteúdo incorpora registros de muitas etapas AH, referências de CI e links para diários. Esses elementos são úteis para rastreabilidade científica, mas sua densidade é incompatível com um capítulo de livro sem edição.
- Há pelo menos cinco ocorrências explicitamente relacionadas a erratas/correções no bloco final; a correção de 30.334 retira conclusões anteriores sobre o produto de reflexão e invalida evidências de CIs que usaram a fórmula incorreta.
- A seção 30.335 limita a distribuição das 1024 seções aos modelos M2/M3, k=1, e à janela \\(|U_{ij}|\\leq2\\). Não é classificação global de todas as seções.

## 2. Diagnóstico por blocos de conteúdo

| Bloco atual | Conteúdo dominante | Tratamento editorial recomendado |
|---|---|---|
| 30.1–30.26 | Contexto, mapa celular, imagem externa, unidades residuais e reticulados de levantamentos | Preservar como núcleo matemático inicial; explicitar definições, anéis, bases e mapas antes dos cálculos. |
| 30.27–30.104 | Sequência de Cartan–Leray, diferenciais, produtos de cohomologia, Bockstein/UCT e pareamentos | Reorganizar em subseções temáticas; cada diferencial deve ter origem/alvo, convenção, cálculo e justificativa de naturalidade. |
| 30.105–30.176 | Ações, estabilizadores, transporte de parâmetros, modelos e invariantes | Distinguir teoremas gerais de verificações de modelos finitos; reduzir repetição de tabelas e resultados intermediários. |
| 30.177–30.250 | Scaffolds, grafos de adjacência, incidência, árvores e estruturas de quocientes | Tratar como investigação combinatória auxiliar; declarar a relação (ou ausência dela) com a colagem topológica original. |
| 30.250-A–30.335 | Automorfismos, extensões, quocientes, seções D8, fibras de twists, classes de reflexão e erratas | Consolidar em narrativa única; manter as correções e retirar resultados superados do corpo principal, preservando-os em histórico de erratas. |
| 30.336 | Nota de estado científico e questão topológica aberta | Manter como ressalva de fechamento provisório, sem apresentá-la como conclusão matemática. |

Esta divisão é uma proposta de edição baseada nos títulos e na sequência atual; não afirma que os blocos já constituam provas encadeadas.

## 3. Correções e riscos de leitura identificados

1. **Resumo inicial defasado:** o cabeçalho destacava essencialmente AH.446–453 e não refletia o desenvolvimento até AH.829. Foi atualizado para informar o escopo real das seções 30.301–30.335 e reiterar que os modelos auxiliares não resolvem a colagem original.
2. **Notação da seção 30.336:** havia comandos LaTeX escritos como texto literal (por exemplo, `(mathrm{Wh}(C15))` e `(|U_{ij}|leq2)`). A notação foi corrigida para \\(\\mathrm{Wh}(C15)\\) e \\(|U_{ij}|\\leq2\\).
3. **Errata D8:** as seções 30.331–30.333 contêm conclusões anteriores que foram explicitamente retiradas pela 30.334, pois o produto correto é \\(X=U_sU_r\\), não \\(U_sU_r^{-1}\\). O texto de livro deve apresentar apenas a versão corrigida e deslocar a versão retirada para um quadro de histórico/errata.
4. **Exaustividade indevida:** buscas em janelas finitas, como \\(|U_{ij}|\\leq2\\), devem ser descritas como enumerações restritas. Não extrapolar suas contagens para todas as soluções integrais.
5. **Salto de modelo para topologia:** resultados em M2/M3, quocientes finitos, matrizes e seções D8 não identificam automaticamente os complexos celulares e mapas da colagem original C15. O manuscrito deve explicitar a ponte geométrica necessária antes de qualquer conclusão sobre torção.
6. **Rastreabilidade excessiva:** referências a CI e diários devem permanecer em um apêndice técnico ou repositório suplementar, enquanto o texto principal apresenta hipóteses, demonstrações, interpretação e limites.

## 4. Arquitetura editorial proposta

A edição do capítulo deve preservar a numeração histórica nos arquivos de pesquisa, mas pode organizar o texto de leitura em cinco partes internas, sem renumerar os capítulos do Volume I:

1. **Problema geométrico e construção celular:** objeto C15, colagem original, complexos, mapas e convenções.
2. **Cálculo algébrico e imagem externa:** anéis, unidades, reticulados, sequência exata e fronteira.
3. **Cohomologia e invariantes:** Cartan–Leray, diferenciais, cup products, Bockstein e UCT.
4. **Modelos auxiliares e classificação de seções:** M2/M3, ações, quocientes, D8 e resultados de enumeração, sempre com escopo.
5. **Síntese crítica e problema aberto:** o que foi provado para os modelos, o que foi apenas computado e o que ainda falta para a colagem original e \\(\\mathrm{Wh}(C15)\\).

## 5. Condições para liberar o capítulo

Antes de submissão, são necessárias:

- definição inequívoca da colagem original C15, com diagramas, complexos celulares, bases e mapas;
- revisão independente dos cálculos de (K)-teoria, cohomologia, diferenciais e convenções de torção;
- uma tabela de dependências que indique quais lemas são usados por cada resultado principal;
- auditoria de todas as erratas, retirando do texto principal as conclusões superadas;
- referências bibliográficas completas e verificadas para cada teorema externo;
- separação visual entre teoremas provados, cálculos exatos computacionais, buscas finitas e conjecturas/perguntas abertas;
- demonstração explícita da ponte entre qualquer modelo auxiliar e a colagem original antes de inferir uma conclusão topológica.

## 6. Estado científico que não pode ser alterado pela edição

A identificação topológica da colagem original C15 com os modelos algébricos auxiliares continua não demonstrada. A torção de Whitehead \\(\\mathrm{Wh}(C15)\\) da colagem original permanece **em aberto**. A correção editorial não acrescenta prova, não resolve a questão e não converte enumerações finitas em classificação global.

**Decisão editorial:** manter o Capítulo 30 como material de pesquisa em desenvolvimento. Não o declarar pronto para Springer Nature ou AMS. A prioridade imediata é produzir uma versão de leitura concisa a partir dos resultados corrigidos, mantendo o arquivo técnico completo como trilha de auditoria.
