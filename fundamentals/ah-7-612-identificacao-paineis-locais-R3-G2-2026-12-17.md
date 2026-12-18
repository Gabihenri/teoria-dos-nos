# AH.7.612 — identificação dos painéis locais da operação excepcional R3

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, HTML oficial, §5.2, prova da Proposição 5.12(G2), sequência de imagens imediatamente após a descrição de Xi_s.

## 1. Descoberta central: há uma sequência local separada

A inspeção do HTML completo revelou que a prova de (G2) contém uma sequência local própria, distinta dos quatro painéis globais omega_i:

\[
\texttt{exceptional\_1.png}
\xleftrightarrow{R3}
\texttt{exceptional\_2.png}
\xleftrightarrow{R1}
\texttt{exceptional\_3.png}.
\]

A fonte coloca explicitamente três imagens consecutivas sob a descrição: no extremo esquerdo, o crossing residual z_L desliza através da seed strand por R3 e, em seguida, é removido por R1; a versão com sinais invertidos vale para s=-. A mesma sequência é repetida no extremo direito. O HTML, portanto, separa uma ilustração local do argumento da sequência global L=3 (`omega_1`, `omega_3`, `omega_4`, `omega_5`).

**Correção metodológica importante:** os painéis `exceptional_1`, `exceptional_2`, `exceptional_3` são a fonte correta para estudar a operação local R3→R1. Os painéis `omega_i` continuam sendo estados globais da transformação L=3. Não se deve confundir os dois níveis de ilustração.

## 2. Observação visual dos três painéis locais

Os três objetos foram abertos diretamente na origem HTML oficial:
- `https://arxiv.org/html/2606.22410v1/exceptional_1.png`
- `https://arxiv.org/html/2606.22410v1/exceptional_2.png`
- `https://arxiv.org/html/2606.22410v1/exceptional_3.png`

### Painel exceptional_1 — estado antes do R3

Dentro do círculo verde aparecem quatro ramos numerados (1, 2, 3, 4) e uma strand aproximadamente vertical, com continuação acima e abaixo da região destacada. As setas indicam orientações locais. Há cruzamentos desenhados, mas a imagem manuscrita não fornece, por si só, uma codificação formal completa dos seis portos e do over/under.

### Painel exceptional_2 — estado depois do R3

A mesma configuração local é redesenhada com a strand vertical e os quatro ramos numerados em outra disposição. Visualmente, este é o estado que a seta R3 liga ao painel anterior. A correspondência exata de cada porto com o anterior é plausível pela numeração e continuidade dos ramos, mas não está formalizada por uma tabela de incidência no artigo.

### Painel exceptional_3 — depois do R1

O crossing extremo já foi removido, restando a configuração simplificada mostrada no terceiro painel. Este é o resultado após a etapa R1, não o estado posterior ao R3.

## 3. Transcrição candidata — sem homologação

É possível agora propor uma identificação preliminar dos seis ramos que chegam à região local:
- quatro ramos numerados 1, 2, 3 e 4 no desenho;
- dois ramos da strand vertical, um superior e outro inferior.

Isso fornece uma **candidatura visual a seis portos**, corrigindo a classificação anterior de “portos completamente ausentes”. Contudo, não há ainda uma definição matemática inequívoca de onde a fronteira do disco corta cada ramo. A circunferência verde é um destaque gráfico, não uma definição explícita de fronteira topológica.

Permanecem sem transcrição formal segura:
- coordenadas/ordem cíclica dos seis portos na fronteira do disco;
- pareamento dos portos entre exceptional_1 e exceptional_2;
- identidade completa dos três strands e dos crossings AB, AC, BC;
- qual ramo passa por cima em cada crossing;
- sinais orientados calculados a partir de tangentes e orientação;
- prova de que o disco não contém outros arcos/crossings além dos desenhados.

Não preencher o JSON de G2 com os números 1–4 como se fossem os seis portos: são rótulos de quatro ramos no desenho, e os dois extremos da strand vertical ainda precisariam de uma convenção de fronteira.

## 4. Relação com o argumento global L=3

A sequência global da figura omega continua sendo:

\[
\omega_1\xrightarrow{2R3}\omega_3\xrightarrow{2R1}\omega_4\xrightarrow{R2}\omega_5.
\]

A sequência local exceptional_1→exceptional_2→exceptional_3 ilustra uma aplicação R3 seguida de R1 em um extremo. O texto afirma que a sequência correspondente é repetida no outro extremo. Assim, a leitura combinada é coerente: duas aplicações locais R3, duas remoções R1 e, depois, um R2 no estado residual.

## 5. Atualização do estado da auditoria

| Questão | Estado atualizado |
|---|---|
| Existe figura local separada para R3→R1? | Confirmado |
| Quatro ramos numerados são visíveis? | Confirmado |
| Dois ramos adicionais da strand vertical são visíveis? | Confirmado visualmente |
| Seis portos definidos por fronteira formal? | Não |
| Correspondência porto a porto before/after? | Parcialmente sugerida, não formalizada |
| Over/under completo? | Não transcrito |
| Sinais recalculados? | Não |
| Ausência de arcos adicionais no disco? | Não certificada |

**Veredito:** a fonte primária contém um diagrama local mais informativo do que os painéis omega globais, e agora podemos iniciar uma transcrição candidata dos seis ramos. Isso melhora a evidência visual, mas ainda não constitui certificado independente de R3. G2 permanece não homologada e não refutada.

## 6. Próxima etapa — AH.7.613

1. Fazer uma análise de grafo do desenho exceptional_1 e exceptional_2, distinguindo cruzamentos visíveis de simples sobreposições de traço.
2. Definir um sistema de coordenadas normalizado apenas para localizar candidatos a portos, sem fixar fronteira não indicada pela fonte.
3. Construir uma tabela de correspondência candidata dos seis ramos, marcando explicitamente os pontos incertos.
4. Comparar a ordem dos ramos com a condição de R3: três strands que se cruzam par a par, preservando os seis portos.
5. Manter a transcrição como hipótese até que incidência e over/under possam ser verificados.
