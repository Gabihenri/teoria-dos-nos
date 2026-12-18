# AH.7.626 — auditoria da fonte gráfica e dos arquivos-fonte de G2

**Data:** 17/12/2026  
**Artigo:** Avishy Carmi e Eliahu Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1.  
**Escopo:** verificar se há uma representação mais rica que os painéis rasterizados do HTML oficial para reconstruir independentemente o primeiro R3 de G2.

## 1. Fontes oficiais verificadas

- Página do artigo: https://arxiv.org/abs/2606.22410
- HTML oficial: https://arxiv.org/html/2606.22410v1
- Rota de formato/fonte tentada: https://arxiv.org/format/2606.22410v1
- Rota e-print tentada: https://arxiv.org/e-print/2606.22410v1
- Rota de fonte tentada: https://arxiv.org/src/2606.22410v1
- Rota ancillary tentada: https://arxiv.org/anc/2606.22410v1

A página HTML oficial foi aberta e consultada. As rotas de formato, e-print, src e ancillary não foram recuperadas pelo navegador de pesquisa; a tentativa de obter o e-print também falhou no ambiente de execução por indisponibilidade de resolução DNS. Portanto, não foi possível baixar ou inspecionar um arquivo TAR/TeX.

## 2. Evidência textual mais detalhada localizada

A seção 5.6, subseção G2, do HTML oficial contém a descrição da sequência:

1. define o estado excepcional para (s\in\{+,-\});
2. identifica (z_L,z_R) como crossings extremos distintos, adjacentes aos clasps esquerdo e direito;
3. afirma que, na extremidade esquerda, o R3 exibido desliza (z_L) através da seed strand;
4. um R1 remove o crossing resultante;
5. a mesma sequência é repetida na extremidade direita;
6. a equivalência resultante é declarada relativa a \(\partial\Delta_s\);
7. um par R2 cancelável de sinais \((s,-s)\) é inserido dentro do disco residual.

A prova geral da Proposição 5.12 declara ainda que todos os movimentos de Reidemeister e isotopias são suportados dentro do disco de plantio \(\Delta_s\) e tomados relativamente a \(\partial\Delta_s\). A sequência local é, assim, uma afirmação explícita dos autores, não uma inferência nossa a partir dos desenhos.

Referências de localização no HTML:
- G2: linhas 1313–1338 na versão textual recuperada;
- afirmação geral de suporte local e fronteira: linhas 1228–1234;
- definição de sombra e convenção de isotopia relativa à fronteira: linhas 150–166.

## 3. Evidência gráfica e metadados

O HTML apresenta os diagramas G2 como imagens incorporadas e sem legendas que forneçam uma transcrição combinatória. A versão acessível não expõe, junto aos painéis:
- fonte vetorial editável;
- tabela de crossings e incidências;
- lista dos seis portos do disco R3;
- rotação cíclica em cada crossing;
- dados over/under em notação formal;
- código TikZ/Asymptote ou outro código de construção.

Um registro bibliográfico secundário indexado descreve o depósito como texto principal de 54 páginas, lemas/provas auxiliares de 7 páginas e 17 painéis de figuras. Isso confirma a descrição geral do material, mas não prova que exista um arquivo vetorial separado nem que o pacote de submissão contenha fontes gráficas editáveis.

## 4. Resultado da busca por fonte TeX/vetorial

| Recurso | Resultado |
|---|---|
| HTML oficial | Acessível |
| Figuras incorporadas no HTML | Acessíveis como imagens |
| Página de formato/fonte | Não recuperada |
| Pacote e-print | Não baixado |
| Arquivo TeX | Não inspecionado |
| Arquivos vetoriais individuais | Não identificados |
| Material ancillary separado | Não verificado |
| Ausência de arquivos-fonte no depósito | **Não demonstrada** |

A distinção é essencial: falha de acesso não é evidência de inexistência. Não registramos que o artigo não tenha fontes vetoriais ou pacote TeX.

## 5. Consequência para a certificação do R3 esquerdo

A descrição textual dá a operação pretendida e sua localização topológica em termos gerais. Contudo, sem a fonte gráfica mais rica ou uma transcrição fornecida pelos autores, a auditoria independente continua sem dados suficientes para reconstruir:
- os três crossings do R3 e suas incidências;
- os seis portos e sua ordem cíclica;
- a correspondência dos portos antes/depois;
- o over/under e os sinais;
- a fronteira precisa do disco local e a ausência de arcos/crossings adicionais.

O certificado continua bloqueado por dados desconhecidos. Não se deve preencher os campos por uma fixture sintética ou por interpretação livre dos traços.

## 6. Decisão

Não foi localizada, nos recursos efetivamente recuperados, uma representação vetorial ou uma fonte TeX inspecionável que permita avançar na transcrição independente. A possibilidade de existência desses arquivos permanece em aberto.

O próximo passo adequado é solicitar aos autores uma especificação local, e não insistir em inferir topologia de imagens sem notação suficiente.

## 7. Próximo passo — pedido técnico aos autores

Preparar uma mensagem curta e neutra solicitando, para o R3 esquerdo de G2:
1. a identificação das três strands e dos três crossings;
2. a lista/ordem dos seis portos na fronteira do disco;
3. os dados over/under e orientações antes/depois;
4. a identificação do disco de suporte e a confirmação de que o exterior fica fixo;
5. se disponível, o arquivo-fonte vetorial ou o código que gerou os painéis.

O pedido deve esclarecer que o objetivo é reproduzir independentemente a isotopia relativa à fronteira, não contestar a conclusão por falta de acesso ao pacote-fonte.

**Veredito:** a afirmação geométrica de G2 está explícita no artigo; o HTML oficial fornece a descrição verbal da sequência e a condição de fronteira; a reconstrução independente do R3 continua não certificada. G2 permanece não homologada e não refutada.
