# Etapa 235 — Reconciliação das marcações meridianas algébricas e geométricas — 15/12/2026

## 1. Motivação: correção de escopo da Etapa 234

A Etapa 234 afirmou que faltava identificar as classes meridianas. Essa frase precisa ser refinada à luz de resultados anteriores do próprio diário: a identificação algébrica dos meridianos e as palavras das longitudes já haviam sido estabelecidas nas Etapas 185, 191 e 227.

O que ainda falta não é a existência abstrata das classes meridianas, mas construir uma comparação explícita entre:
- a apresentação de Wirtinger e sua base de cochains;
- os ciclos periféricos concretos nos três toros da triangulação ideal truncada;
- o modelo semissimplicial por flags das Etapas 232–233.

## 2. Dados periféricos algébricos já disponíveis

Na convenção diagramática fixada com base em Meilhan, as três longitudes preferidas são:
\[
\begin{aligned}
\lambda_1&=m_3^{-1}m_2m_3m_2^{-1},\\
\lambda_2&=m_1^{-1}m_3m_1m_3^{-1},\\
\lambda_3&=m_2^{-1}m_1m_2m_1^{-1}.
\end{aligned}
\]
As palavras são válidas no sistema diagramático e de basamento daquela fonte; não são representantes independentes de qualquer escolha de basamento.

A identificação da resolução de Fox é:
\[
(a,b,c)=(m_2,m_1,m_3).
\]
No complexo de cochains trivializado pela augmentação, os funcionais coordenados
\[
u_a=(1,0,0),\quad u_b=(0,1,0),\quad u_c=(0,0,1)
\]
são cociclos meridianos independentes. Na ordem geométrica \((m_1,m_2,m_3)\), a ordem correspondente é \((u_b,u_a,u_c)\).

As longitudes preferidas comutam com os respectivos meridianos:
\[
[m_i,\lambda_i]=1.
\]
No grau dois de Magnus, seus termos líderes são os comutadores cíclicos:
\[
\ell_1=[X_2,X_3],\quad
\ell_2=[X_3,X_1],\quad
\ell_3=[X_1,X_2].
\]
Esses dados são resultados anteriores documentados, não novos cálculos desta etapa.

## 3. O que os dados algébricos não resolvem

A triangulação ideal de oito tetraedros fornece três componentes de cúspide com 4, 4 e 24 triângulos. A Etapa 229 ressalva que a ordem computacional dessas componentes não foi identificada com os rótulos geométricos dos três componentes do enlace; apenas a interpretação geral de duas cúspides de crossing circles e uma cúspide da strand foi registrada.

As palavras \(m_i,\lambda_i\) na apresentação diagramática não especificam, por si sós, quais arestas e vértices da triangulação cuspídea percorre cada ciclo. Tampouco determinam uma cadeia edge-path na subdivisão por flags.

Portanto, não podemos ainda escrever honestamente uma cadeia concreta
\[
\gamma_{m_i}\in C_1(T_j;\mathbb Z)
\]
ou \(\gamma_{\lambda_i}\in C_1(T_j;\mathbb Z)\) em qualquer dos três toros e afirmar que ela representa a curva nomeada, sem uma aplicação de comparação entre as duas descrições.

## 4. Conclusão corrigida

A situação deve ser separada em três níveis:

| Nível | Estado |
|---|---|
| Classes meridianas em \(H^1\) da apresentação de Fox | Identificadas explicitamente; base livre de posto 3 |
| Longitudes preferidas como palavras no sistema diagramático | Identificadas explicitamente, com convenções e basamento registrados |
| Curvas meridianas/longitudinais como edge-paths nos toros da triangulação de oito tetraedros | Ainda não identificadas |
| Transporte desses ciclos para o conjunto semissimplicial de flags | Ainda não construído |
| Comparação cochain entre Fox e Alexander–Whitney semissimplicial | Ainda não construída |

Assim, a Etapa 234 permanece correta quanto à necessidade de uma marcação periférica geométrica para usar a triangulação, mas exagerou ao sugerir que as classes meridianas algébricas ainda não existiam. Esta etapa corrige esse ponto.

## 5. Próxima etapa

**Etapa 236:** recuperar, na fonte da triangulação de oito tetraedros, a correspondência precisa entre as três cúspides e os componentes rotulados do enlace; em seguida, escolher uma apresentação celular/triangulada periférica e construir edge-paths para os meridianos e longitudes. Se a fonte não fixar essa identificação, será necessário construir uma equivalência explícita entre a triangulação e a apresentação de Wirtinger, registrando as escolhas de caminhos-base.

Depois disso, podemos construir a aplicação de cadeias da fronteira, restringir os cociclos e comparar as coordenadas com \((u_b,u_a,u_c)\).

## 6. Referências internas e externas

- Etapa 185 — palavras explícitas das três longitudes e convenções diagramáticas.
- Etapa 191 — base de Lyndon para as classes \([m_j,\lambda_i]\) em \(G_3/G_4\).
- Etapa 227 — cociclos meridianos explícitos na resolução de Fox e correspondência \((a,b,c)=(m_2,m_1,m_3)\).
- Etapas 229 e 232 — toros de cúspide e núcleo compacto semissimplicial.
- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319, Exemplo 3.6.

Nenhuma alegação de novidade é feita. A etapa reconcilia resultados anteriores e delimita a ponte geométrica que falta.
