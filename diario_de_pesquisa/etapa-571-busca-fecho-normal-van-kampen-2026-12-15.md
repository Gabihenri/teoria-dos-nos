# Etapa 571 — busca de fecho normal por certificados limitados de van Kampen — 15/12/2026

## Objetivo

A Etapa 570 encontrou zero candidatos usando um critério demasiado estrito: cada relator teria de ser individualmente conjugado a um relator definidor ou ao seu inverso. Nesta etapa substituímos esse critério por um teste de pertencimento ao fecho normal com certificados explícitos de produtos de conjugados.

## Construção dos certificados

Para cada relator definidor R1, R2 e R3, incluímos suas duas orientações e todos os conjugadores livres reduzidos de comprimento no máximo 2. Cada célula de van Kampen corresponde, portanto, a um conjugado de R_i ou R_i^{-1}.

Enumeramos:
- produtos de uma célula;
- produtos ordenados de duas células;
- redução livre exata das palavras resultantes;
- armazenamento de uma testemunha por palavra reduzida.

A tabela resultante contém **49.279 palavras distintas**. Uma imagem de relator é aceita somente se coincidir, como palavra baseada e livremente reduzida, com um dos produtos armazenados. O mesmo teste é aplicado às imagens dos três relatores pela aplicação inversa.

## Busca de mapas

Mantivemos a forma
\[
\phi(m_i)=w_i m_{i+1}^{\varepsilon_i}w_i^{-1},
\]
as três correções de sinais da Etapa 412 e os 37 conjugadores reduzidos possíveis por gerador, com comprimento máximo 2.

Foram testados:
- 50.653 triplas de conjugadores por padrão de sinais;
- 3 padrões de sinais;
- **151.959 mapas candidatos**;
- as imagens de R1, R2 e R3;
- as imagens dos mesmos relatores pela aplicação inversa.

## Resultado

**Nenhum candidato** passou simultaneamente os testes limitados de fecho normal para o mapa e para sua inversa.

A ação induzida em H1 permaneceu independente dos conjugadores e igual à ação do ciclo assinado especificado pelos sinais. Isso é esperado: conjugação desaparece na abelianização.

CI aprovada: execução **49632216201**, job verify, success.

## Interpretação e limites

A Etapa 571 amplia de maneira real o teste da Etapa 570: agora cada imagem de relator pode ser produto de até dois conjugados de relatores, e não apenas um conjugado individual. O teste é suficiente para certificar um candidato se ele passar tanto no sentido direto quanto no inverso.

O resultado negativo ainda é limitado. Não enumeramos produtos com três ou mais células, conjugadores de célula maiores que 2, nem toda a bola de palavras para imagens dos meridianos. Portanto, não há prova de inexistência de automorfismo não-monomial e não se afirma obstrução geral.

## Conclusão

Dentro da classe de imagens conjugadas testada e do limite de duas células de van Kampen, a correção homológica da Etapa 412 continua sem levantamento certificado. A questão permanece aberta.

## Próxima etapa

Etapa 572: aumentar o orçamento de certificados de van Kampen (mais células e conjugadores) de forma controlada, e auditar separadamente a transformação simultânea dos três pares periféricos meridiano-longitude. A análise deverá usar as palavras baseadas das Etapas 438–450 e distinguir igualdade exata, conjugação e igualdade apenas em homologia.

## Homologação

- Verificador: scripts/borromean_van_kampen_conjugated_lift_stage571.py.
- Certificado: certificados/borromean_van_kampen_conjugated_lift_stage571.json.
- Workflow: .github/workflows/borromean-van-kampen-conjugated-lift-stage571.yml.
- CI: run 49632216201, job verify, success.

## Errata metodológica — auditoria posterior na Etapa 583-C

A revisão posterior identificou que a função histórica `inverse_map` usava `phi(w_i)` no lugar de `phi^{-1}(w_i)`; portanto, o teste das imagens pela aplicação inversa não é confiável e não deve ser citado como evidência.

A conclusão negativa no orçamento de duas células permanece válida pelo sentido direto: a Etapa 583-C reexecutou a busca para os 151.959 mapas e confirmou que nenhum tem as três imagens de relatores no dicionário exato de até duas células. A conclusão deve ser lida como obstrução limitada no sentido direto, não como prova de não-descida ao fecho normal completo.

Ver: [Etapa 583-C](etapa-583c-teste-van-kampen-tres-celulas-2026-12-15.md), CI 49643921397.
