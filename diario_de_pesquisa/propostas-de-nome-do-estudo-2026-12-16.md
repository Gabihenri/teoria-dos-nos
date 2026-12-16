# Propostas de nome para o estudo — 16/12/2026

**Autor do estudo:** Leandro Sabino dos Santos  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Estado:** propostas para decisão do autor. Nenhum nome foi adotado como título definitivo.  
**Regra expressa:** não renomear o repositório nem o chat antes da escolha de Leandro.

## 1. Diagnóstico: o que o estudo se tornou

O trabalho começou como um percurso amplo de fundamentos de teoria dos nós e evoluiu para uma investigação combinatório-algébrica e computacional associada ao estudo do enlace de Borromeu. Sua trilha mais desenvolvida atualmente audita as equações matriciais CC sobre \(\mathbb F_5\), a matriz esparsa e seu grafo bipartido rotulado: classificação exata de componentes, perfis estruturais, ciclos simples C8 com holonomia multiplicativa, caráter quadrático que separa \(\{1,4\}\) de \(\{2,3\}\), e déficit entre posto estrutural e posto algébrico.

Os números centrais já certificados incluem 40.709 componentes não triviais, 26 classes exatas de isomorfismo bipartido rotulado, 35.294 componentes no subconjunto com caminhos relevantes para o censo C8, 157.435.838.818 ciclos C8 e déficit algébrico total 56.514. A dominância observada de \(\{1,4\}\) ocorre em 20.909 componentes, contra zero componentes com dominância de \(\{2,3\}\), com 14.385 empates em \((0,0)\).

**Precisão terminológica essencial:** a investigação dialoga com a literatura de multicurvas de Khovanov de Kotelskiy–Watson–Zibrowius (KWZ), mas os objetos efetivamente computados nesta trilha são a matriz CC e seu grafo bipartido de incidência rotulado. Até aqui não foi demonstrado que esses grafos sejam as multicurvas de Khovanov de KWZ, nem que a classificação, os ciclos C8 ou o déficit sejam invariantes topológicos do enlace. Por isso, um título que diga simplesmente “auditoria computacional exata de multicurvas de Khovanov” seria excessivo e potencialmente enganoso.

## 2. Critérios para um bom título

Um título adequado deve:
1. nomear o objeto efetivamente auditado — sistema/matriz CC sobre \(\mathbb F_5\) e grafo bipartido rotulado;
2. mencionar os resultados distintivos — perfis de componentes, holonomia C8 e déficit de posto;
3. indicar a motivação no estudo do enlace de Borromeu sem afirmar uma ponte topológica ainda não provada;
4. não confundir os resultados computacionais com os invariantes de multicurvas KWZ;
5. ser suficientemente amplo para acomodar as etapas finais de fundamentos, diagramas, Alexander, Jones e publicação didática;
6. preservar a autoria de Leandro Sabino dos Santos e a ausência de alegações de prioridade/originalidade.

## 3. Opções de título

### Opção A — recomendada: título técnico e equilibrado

**Estrutura combinatório-algébrica das equações CC sobre \(\mathbb F_5\): perfis de incidência, holonomias C8 e déficits de posto**

**Justificativa.** É a formulação mais fiel ao objeto e aos resultados efetivamente demonstrados. “Estrutura combinatório-algébrica” abrange a matriz, o grafo bipartido, a classificação de componentes e os cálculos de posto. “Equações CC sobre \(\mathbb F_5\)” fixa o universo algébrico. Os três subtópicos identificam as contribuições quantitativas sem prometer interpretação topológica ainda não estabelecida.

**Limite.** Não menciona Borromeu no título; a motivação pode ser explicada no subtítulo ou resumo.

### Opção B — explicita a motivação topológica, com ressalva

**Estruturas combinatório-algébricas associadas ao estudo do enlace de Borromeu: auditoria das equações CC sobre \(\mathbb F_5\)**

**Justificativa.** Comunica a motivação topológica e mantém a expressão “associadas ao estudo”, que não afirma equivalência com um invariante do enlace. É apropriada se a intenção for apresentar a pesquisa como parte de um projeto mais amplo sobre Borromeu.

**Limite.** Os resultados centrais — C8, 26 perfis e déficit — ficam menos visíveis no título; podem aparecer em subtítulo.

### Opção C — título orientado aos resultados computacionais

**Componentes, ciclos C8 e déficit de posto em uma matriz esparsa sobre \(\mathbb F_5\)**

**Justificativa.** Curto, direto e verificável. Adequado para um artigo técnico ou relatório de auditoria computacional, com foco em dados, algoritmos e certificados.

**Limite.** Não comunica a origem nas equações CC nem a motivação no estudo do enlace de Borromeu.

### Opção D — título que enfatiza a holonomia quadrática

**Holonomia quadrática em ciclos de comprimento oito de grafos bipartidos rotulados sobre \(\mathbb F_5\): classificação e auditoria de uma construção CC**

**Justificativa.** Coloca em primeiro plano a característica mais distintiva da trilha C8: a partição do grupo multiplicativo em quadrados \(\{1,4\}\) e não quadrados \(\{2,3\}\), bem como a dominância empírica encontrada na construção CC.

**Limite.** Pode sugerir um estudo geral de grafos rotulados, embora a dominância não valha para grafos arbitrários. O complemento “de uma construção CC” é indispensável.

### Opção E — título abrangente para o projeto de teoria dos nós

**Nós, enlaces e estruturas combinatório-algébricas: fundamentos topológicos e auditoria computacional de uma construção associada aos Borromeanos**

**Justificativa.** Acomoda o percurso didático amplo — diagramas, Reidemeister, nó trivial, Hopf, Borromeu, Alexander e Jones — e a trilha computacional.

**Limite.** É amplo e menos preciso sobre a contribuição técnica específica. Funciona melhor como título de monografia/projeto geral do que como título de artigo sobre a matriz CC.

### Opção F — título de diálogo com a literatura de multicurvas, sem equivalência indevida

**Da teoria de tangles às estruturas matriciais: uma investigação computacional motivada pelas multicurvas de Khovanov**

**Justificativa.** Torna explícito o diálogo intelectual com KWZ e a literatura de tangles e multicurvas, sem chamar a matriz CC de multicurva de Khovanov.

**Limite.** “Motivada pelas” só deve ser mantido se a genealogia conceitual for descrita no texto com precisão; não sugere que os resultados CC sejam consequências dos teoremas KWZ.

## 4. Recomendação editorial

Recomenda-se a **Opção A** como título da trilha técnica atual. Se Leandro quiser manter a motivação do enlace de Borromeu visível, recomenda-se combinar A com um subtítulo:

**Estrutura combinatório-algébrica das equações CC sobre \(\mathbb F_5\): perfis de incidência, holonomias C8 e déficits de posto**  
*Uma auditoria computacional associada ao estudo do enlace de Borromeu.*

Para o projeto amplo do repositório, a Opção E pode servir como título de monografia futura, mas não substitui o título específico da trilha CC. A Opção D é mais apropriada para um artigo posterior, caso a análise da holonomia quadrática alcance uma formulação teórica independente.

## 5. Nomes que devem ser evitados por enquanto

- **“Auditoria computacional exata de multicurvas de Khovanov”** — não foi demonstrado que os objetos CC auditados sejam as multicurvas de Khovanov definidas por KWZ.
- **“Invariante do enlace de Borromeu por ciclos C8”** — falta demonstrar invariância sob isotopia ou uma construção topológica independente de escolhas de apresentação/base.
- **“Classificação topológica dos Borromeanos por 26 perfis”** — as 26 classes são classes de isomorfismo de componentes do grafo bipartido rotulado da matriz, não classes de enlaces.
- **“Teorema da dominância quadrática”** — a dominância é certificada nesta construção finita; foi fornecido contraexemplo em grafos bipartidos rotulados arbitrários e a hipótese CC ainda é conjectural.
- **“Classificação completa”** sem qualificador — a classificação é exata no universo finito de componentes desta matriz, não uma classificação universal de grafos, tangles ou enlaces.

## 6. Autoria, atribuição e ressalvas

A autoria do estudo e a decisão sobre seu nome pertencem a **Leandro Sabino dos Santos**. A documentação deve reconhecer explicitamente os resultados publicados de Kotelskiy–Watson–Zibrowius e de Lewark–Zibrowius quando utilizar suas construções ou ideias, distinguindo sempre o que esses autores provaram do que foi calculado nesta pesquisa. O uso de ferramentas de programação e assistência por IA não altera a atribuição de autoria nem dispensa a verificação humana de demonstrações, referências e certificados.

Não se reivindica originalidade, prioridade ou ineditismo bibliográfico para as propostas de nome ou para os padrões numéricos. “Não localizado na literatura consultada” não significa “inédito”.

## 7. Decisão pendente

**Nenhuma alteração de nome foi aplicada.** O repositório permanece \`Gabihenri/teoria-dos-nos\`; o chat permanece com seu nome atual. As seis opções e a recomendação ficam registradas para escolha explícita de Leandro. Até essa escolha, os documentos existentes devem continuar usando os nomes atuais e descritivos.
