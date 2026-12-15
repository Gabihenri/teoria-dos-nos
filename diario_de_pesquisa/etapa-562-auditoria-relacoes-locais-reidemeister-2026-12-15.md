# Etapa 562 — auditoria das relações locais de Reidemeister — 15/12/2026

## Objetivo

Auditar os certificados algébricos da Etapa 511 sem repetir o teorema de Reidemeister, já registrado em \`fundamentos/02\`, \`fundamentos/03\` e Etapas 171–173. O foco é verificar se cada bloco de código testa a relação matemática que afirma testar.

## 1. Achado: o teste anterior de RI era insuficiente

A versão anterior do verificador usava
\[
xx x^{-1}x^{-1}=1.
\]
Essa palavra realmente se reduz à identidade no grupo livre, mas é apenas a relação comutadora trivial de um gerador consigo mesmo. Ela não codifica, por si só, a relação de Wirtinger de um cruzamento do tipo I. Portanto, a saída anterior “RI PASS” era uma evidência fraca demais para sustentar a descrição do teste.

Isso não contradiz o movimento RI nem o teorema topológico. É uma correção no alcance do certificado computacional.

## 2. Relação correta de Wirtinger para o kink

Fixamos a convenção local
\[
c=a b a^{-1}
\]
(na convenção oposta, \(c=a^{-1}ba\)). Para o diagrama com um kink, os três trechos são identificados com o mesmo arco de Wirtinger:
\[
a=b=c=x.
\]
Substituindo:
\[
x=x x x^{-1}=x,
\qquad
x=x^{-1}x x=x.
\]
Logo os relatores em ambas as convenções reduzem à palavra vazia. O verificador constrói explicitamente o lado direito e compara com \(c\).

## 3. Auditoria de RII e RIII

Os testes anteriores de RII e RIII foram preservados e reexecutados:

- **RII:** os automorfismos de Artin associados a dois cruzamentos consecutivos inversos são inversos entre si. As duas composições, em ambas as ordens, dão a identidade em \(F_2\).
- **RIII:** as duas sequências locais induzem o mesmo automorfismo de \(F_3\), isto é, a relação de tranças
  \[
  \sigma_1\sigma_2\sigma_1=\sigma_2\sigma_1\sigma_2.
  \]

A composição usa a convenção explicitada no código; não se afirma que o script extraia automaticamente os automorfismos de uma imagem.

## 4. Escopo lógico

**Verificado nesta etapa:**
1. A relação local de Wirtinger do kink é satisfeita nas duas convenções de conjugação.
2. A composição dos cruzamentos inversos de RII é a identidade em \(F_2\).
3. A relação de Yang–Baxter/Artin de RIII vale na ação sobre \(F_3\).
4. O teste antigo de RI foi substituído por um teste que corresponde à relação declarada.

**Não estabelecido pelo código:**
- o teorema global de Reidemeister;
- a conversão automática de um diagrama arbitrário em apresentação de Wirtinger;
- a isotopia ambiente de quaisquer dois diagramas;
- a genericidade ou normalização global de filmes de diagramas.

A equivalência de diagramas regulares por uma sequência finita de movimentos RI, RII e RIII continua dependendo do teorema matemático estudado nas provas suave e PL do repositório.

## 5. Arquivos e reprodutibilidade

- Verificador original corrigido: \`scripts/reidemeister_stage511.py\`.
- Auditoria independente: \`scripts/reidemeister_local_audit_stage562.py\`.
- Workflow: \`.github/workflows/reidemeister-local-audit-stage562.yml\`.

O workflow executa a auditoria independente e, em seguida, o verificador original corrigido. Só será considerada homologada após job \`verify\` concluído com \`success\`.

## 6. Conclusão

A trilha diagramática ganha uma distinção mais rigorosa entre a verdade matemática do movimento RI e a qualidade de seu certificado computacional. O erro identificado estava no teste, não no teorema. RII e RIII mantiveram seus certificados algébricos, agora reexecutados junto com a relação correta de RI.

Nenhuma alegação de originalidade ou prioridade é feita. O conteúdo é uma auditoria de consistência de ferramentas e convenções clássicas.

## Próxima etapa

Etapa 563: construir um sistema combinatório de diagramas baseado em meias-arestas, emparelhamento de arestas, rotação cíclica e emparelhamento de ramos em cada cruzamento. O objetivo será distinguir dados de incidência, estrutura planar e informação over/under, antes de tentar qualquer parser de diagramas.

## Homologação

CI aprovada: execução `49627533998`, job `verify` concluído com `success`. A auditoria independente confirmou as duas convenções de conjugação do kink, o controle negativo com arcos distintos, as duas ordens de composição de RII e a relação de Artin de RIII. O verificador corrigido da Etapa 511 também concluiu com sucesso na mesma execução.
