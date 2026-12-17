# Auditoria da máquina literal, orientação fixa e crescimento do estado bloqueado

**Data:** 17/12/2026  
**Alvo:** Carmi–Cohen, arXiv:2606.22410v1, Definition 5.4, Proposition 5.12 (G1/G2/G4) e Theorem 5.6.  
**Status:** nova auditoria estrutural baseada em transcrição externa dos desenhos e em dedução algébrica reproduzida neste repositório. A transcrição dos desenhos ainda não foi refeita independentemente por nós; as identificações G1/G4 permanecem hipóteses geométricas a certificar.

## 1. Uma distinção fundamental: filme geométrico versus estado do cubo orientado

A figura G2, p. 45–46, apresenta um filme R3/R1 nas duas pontas e inserção de um par R2. O texto identifica o endpoint com um estado não excepcional que mantém os quatro clasp coordinates e altera apenas um crossing residual.

A auditoria externa de Caleb Barnett (archive/work/research36/machine_geometry.txt, source_machine.py, source_machine.json) transcreve os portos de omega_1 e omega_5 diretamente das figuras e fixa a orientação das cordas. A tabela resultante para L=3 é:

| Estado, orientação mantida fixa | quatro clasps | residual Z |
|---|---|---|
| omega_1 | (-,-,-,-) | (-,-,-) |
| omega_5 desenhado, transportado à orientação fixa | (+,+,+,+) | (+,-,-) |
| endpoint alegado com clasps fixos | (-,-,-,-) | (+,-,-) |

Logo, na orientação fixa do cubo, o endpoint desenhado não é o estado que mantém os quatro clasp signs. O filme altera os quatro crossings dos clasps e o crossing residual z0. O desenho final também inverte as setas do componente fechado central. Reverter a orientação desse componente restaura os sinais orientados dos clasps, mas essa reversão não é uma mudança de coordenada no cubo de uma sombra orientada fixa.

**Conclusão delimitada:** a auditoria identifica uma possível falha na identificação do endpoint com o vértice de mesmas quatro coordenadas clasp. Não afirma que o filme R3/R1/R2 desenhado seja impossível ou que a isotopia não exista sem a condição de coordenadas fixas.

## 2. Portos importados e convenções

O fixture data/carmi_cohen_g2_external_port_transcription_L3.json preserva:
- quatro portos dos clasps a,b,c,d na ordem cíclica E,N,W,S;
- quatro portos dos crossings residuais z0,z1,z2 na ordem NE,NW,SW,SE;
- conexões internas e quatro portos de fronteira;
- pares over/under dos estados omega_1, omega_5 e endpoint alegado;
- rotações usadas na codificação Spherogram e orientações iniciais da reconstrução fixa;
- dois fechamentos exteriores (vertical e horizontal).

A transcrição externa especifica as conexões:
\[
a_2b_2,\ a_3b_1,\ c_0d_0,\ c_3d_1,\ a_0z_{0,1},\ b_0z_{0,2},
\]
\[
z_{i,0}z_{i+1,1},\quad z_{i,3}z_{i+1,2},\quad
z_{2,0}c_2,\ z_{2,3}d_2.
\]
Os portos de fronteira são a1,b3,c1,d3. O validador local confirma que os 28 semiarcos/portos do grafo transcrito aparecem exatamente uma vez em uma aresta interna ou na fronteira e que cada crossing tem uma partição over/under em pares opostos.

**Limite:** essa validação é estrutural. Ela não certifica que a transcrição externa corresponda corretamente aos pixels do PDF; isso exige uma segunda reconstrução independente das figuras.

## 3. Fator de orientação

A auditoria externa relata que o linking total do componente fechado com o restante muda de \(2s\) para \(-2s\) quando se compara a orientação fixa inicial com a orientação fixa final. A reversão do componente muda o writhe em \(8s\). Na normalização adotada, o fator correspondente é
\[
x^{12s}.
\]
Assim, a relação produzida pelo filme, mantendo a orientação fixa, é da forma
\[
V(\text{estado inicial})=x^{12s}
V(\text{endpoint desenhado com os quatro clasps invertidos}),
\]
e não a igualdade literal com o estado de mesmos clasp coordinates que aparece no argumento de camada JVP.

A checagem de fechamento vertical fornece:
\[
V_{\rm inicial}=x^{-2}+2x^{-6}+x^{-10},
\]
\[
V_{\rm final,fixed}=x^{10}+2x^6+x^2=x^{12}V_{\rm inicial}
\quad(s=-1).
\]
Esse fechamento confirma o fator monomial, mas não separa por si só o endpoint desenhado do estado alegado.

A checagem horizontal fornece:
\[
V_{\rm inicial}=-x^3+x-2x^{-1}+x^{-3}-2x^{-5}+x^{-7},
\]
\[
V_{\rm endpoint\ desenhado}=V_{\rm inicial},
\qquad
V_{\rm endpoint\ alegado}=-x-x^{-1}.
\]
Os dois últimos polinômios têm spans diferentes (10 e 2), portanto não podem ser relacionados por uma simples mudança de orientação de componentes ou fator monomial. Se os PDs da transcrição forem fiéis, isso refuta a isotopia relativa à fronteira entre o tangle inicial e o endpoint alegado com os quatro clasps fixos.

O script scripts/verify_carmi_cohen_g2_bracket.py enumera os 128 estados de suavização para cada PD e reproduz exatamente esses brackets. Ele certifica a soma de estados dos PDs inseridos, não a transcrição figura→PD.

## 4. Por que o fator importa para a inferência JVP

Na base livre \(\mathbb Z[p]\{1,x\}\), com \(x^2=px+1\), multiplicar por \(x^{12}\) ou \(x^{-12}\) mistura até treze níveis de coeficientes JVP (níveis \(r,r-1,\ldots,r-12\), conforme a direção). Portanto, a igualdade de um coeficiente \(f_r\) não pode ser transportada através desse fator usando apenas vanishing em \(r+1\) e \(r+2\). É necessária uma hipótese ou argumento adicional que controle os níveis inferiores envolvidos.

Essa é uma objeção à passagem geométrica para o mesmo estado orientado e à inferência de mesmo nível. Não é uma refutação da identidade algébrica condicional de skein, nem da existência do filme de Reidemeister.

## 5. Auditoria independente da resposta do operador em um estado bloqueado

Há uma segunda linha, distinta de G2, descrita na auditoria externa archive/work/research36/operator_audit.txt e confirmada algebricamente por second_referee_audit.txt. Ela usa o estado bloqueado \(M_{-+}\), não a redução excepcional G2.

Comece com o diagrama de três crossings do trevo e troque o crossing que o desata. O host obtido é um diagrama real do unknot, embora não minimal, com
\[
V_{\rm host}=1.
\]
Seu crossing suavizado tem \(H=-x-x^5\). Indexe o twist residual por \(m\), com \(R_0=1\), de modo que \(L=2m-1\) crossings residuais e \(R_1=x^2+x^6-x^8\). A relação de skein é
\[
R_{m+1}=x^4R_m+px^2H.
\]
Defina
\[
D=x^4-1+px^2H.
\]
A álgebra exata dá
\[
D=(x^2-1)(1-x^6)\ne0,
\]
e
\[
R_m=1+D\sum_{j=0}^{m-1}x^{4j}.
\]
Assim, o host Jones-one fixa apenas \(R_0\); não elimina o segundo canal de crescimento.

Com os dois clasp signs não primados fixados em (-,+), a aplicação da relação de skein nos dois clasps fornece
\[
V_{-+}+V_{+-}=x^{-4}V_{++}+x^4V_{--}-p^2V_{00}.
\]
No estado bloqueado, a identificação geométrica usada pela auditoria é
\[
T_m=C-p^2R_m,\qquad
C=x^{-4}V_{++}+x^4V_{--}-V_{+-}.
\]
A auditoria externa usa as reduções diretas dos três estados em \(C\) para dar teto conservador JVP 14 a cada estado; as multiplicações por \(x^{\pm4}\) elevam o teto em no máximo quatro, logo \(\deg_p C\le18\).

A parte crescente tem
\[
\deg_p(-p^2R_m)=2L+7,
\qquad b_{2L+7}( -p^2R_m)=+1.
\]
Para \(L=7\), o termo crescente tem grau 21 e coeficiente \(b_{21}=+1\), acima do threshold \(\widehat B=20\) do host com \(n=3,\ell=1\). Como \(\deg_p C\le18\), não pode cancelar esse termo. Para todos os \(L\ge7\) ímpares, a diferença cresce sem limite.

**O que foi reproduzido neste repositório:** a rotina locked_state_growth_audit verifica a álgebra exata de \(D\), o termo \(-p^2R_m\), o grau \(2L+7\) e o coeficiente líder \(+1\) em comprimentos ímpares de teste. Isso não calcula o polinômio completo \(C\), nem cria um novo PD da máquina literal.

**Hipóteses geométricas ainda abertas:** a identificação \(T_m=C-p^2R_m\) depende das reduções diretas de G1 e da identificação de double-smoothing C4/G4 com o twist ordinário. Não depende da G2 disputada. Até reconstruirmos independentemente G1/G4 a partir dos desenhos, a conclusão sobre a máquina literal permanece condicional a essas identificações. O exemplo do host unknot é não minimal e não refuta uma nova tese restrita simultaneamente a diagramas mínimos de knots não triviais Jones-one; tal classe não é demonstrada aqui.

## 6. O que não se conclui

1. Não se conclui que o filme R3/R1/R2 de G2 seja impossível.
2. Não se declara G2 refutada sem uma segunda transcrição independente dos portos.
3. Não se declara que as hipóteses C1–C3 ou as identificações G1/G4 foram verificadas geometricamente por este repositório.
4. Não se refuta o teorema principal de Carmi–Cohen nem a conjectura de detecção do unknot.
5. A conclusão correta é que existem duas objeções precisas ao pacote geométrico universal: (i) uma identificação de endpoint/orientação em G2 que aparenta misturar estados do cubo; (ii) um estado bloqueado com canal de crescimento, condicional às reduções G1/C4.

## 7. Verificação e proveniência

Arquivos locais:
- data/carmi_cohen_g2_external_port_transcription_L3.json
- scripts/verify_carmi_cohen_g2_source_ports.py
- scripts/tests/test_carmi_cohen_g2_source_ports.py
- scripts/verify_carmi_cohen_g2_bracket.py
- scripts/verify_residual_twist_degree_obstruction.py
- scripts/tests/test_residual_twist_degree_obstruction.py

A CI separa duas classes de testes:
- bracket: soma de estados exata dos PDs já fornecidos;
- portos: incidência interna do mapa importado e comparação das mudanças de crossing registradas;
- operador: aritmética JVP do termo de crescimento, sob a recorrência e o cap 18 como hipóteses.

Fontes externas de auditoria:
- Caleb Barnett, archive/work/research36/machine_geometry.txt, source_machine.py, source_machine.json, independent_source_bracket.json;
- Caleb Barnett, archive/work/research36/operator_audit.txt, second_referee_audit.txt, verify_operator_growth.py;
- Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, pp. 45–46 (G2), pp. 38–40 (G1), p. 47 (G4).

A revisão externa não é revisão por pares. Nenhum contato, submissão ou publicação externa foi feito.
